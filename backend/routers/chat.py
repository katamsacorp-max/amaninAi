"""Chat router — LLM + Tools integration via Atlas Cloud."""
import json
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from backend.database import get_db
from backend.models import Chat, Message, User, Organization
from backend.routers.auth import get_current_user
from backend.utils.llm import (
    chat_completion, get_available_tools, build_system_prompt, DEFAULT_MODEL,
)
from backend.tools import execute_tool

router = APIRouter(prefix="/api/v1/chats", tags=["chat"])


class ChatCreate(BaseModel):
    model: str = DEFAULT_MODEL


class MessageSend(BaseModel):
    content: str


@router.get("")
async def list_chats(user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Chat).where(Chat.user_id == user.id).order_by(Chat.updated_at.desc()).limit(30)
    )
    chats = result.scalars().all()
    return [{"id": c.id, "title": c.title or "Chat Baru", "model": c.model, "created_at": str(c.created_at)} for c in chats]


@router.post("")
async def create_chat(req: ChatCreate, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    chat = Chat(user_id=user.id, model=req.model)
    db.add(chat)
    await db.commit()
    await db.refresh(chat)
    return {"id": chat.id, "title": chat.title, "model": chat.model}


@router.get("/{chat_id}")
async def get_chat(chat_id: str, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    chat = (await db.execute(select(Chat).where(Chat.id == chat_id, Chat.user_id == user.id))).scalar_one_or_none()
    if not chat:
        raise HTTPException(status_code=404, detail="Chat tidak ditemukan")

    msgs = (await db.execute(select(Message).where(Message.chat_id == chat_id).order_by(Message.created_at))).scalars().all()
    return {
        "id": chat.id, "model": chat.model,
        "messages": [{"id": m.id, "role": m.role, "content": m.content, "tool_calls": m.tool_calls, "tool_result": m.tool_result, "created_at": str(m.created_at)} for m in msgs],
    }


@router.post("/{chat_id}/messages")
async def send_message(chat_id: str, req: MessageSend, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    """Send message + get AI response with tool calling."""
    chat = (await db.execute(select(Chat).where(Chat.id == chat_id, Chat.user_id == user.id))).scalar_one_or_none()
    if not chat:
        raise HTTPException(status_code=404, detail="Chat tidak ditemukan")

    org = (await db.execute(select(Organization).where(Organization.id == user.organization_id))).scalar_one_or_none()

    # 1. Simpan pesan user
    msg_user = Message(chat_id=chat_id, role="user", content=req.content)
    db.add(msg_user)
    await db.commit()

    # 2. Build message history untuk LLM
    history = (await db.execute(
        select(Message).where(Message.chat_id == chat_id).order_by(Message.created_at)
    )).scalars().all()

    tools = get_available_tools()
    system_prompt = build_system_prompt(org.name if org else "Organisasi", tools)

    messages = [{"role": "system", "content": system_prompt}]
    for m in history:
        msg_dict = {"role": m.role, "content": m.content}
        if m.tool_calls:
            msg_dict["tool_calls"] = json.loads(m.tool_calls)
        if m.tool_result:
            # Inject tool result as a separate message
            messages.append(msg_dict)
            messages.append({"role": "tool", "tool_call_id": json.loads(m.tool_calls)[0]["id"] if m.tool_calls else "unknown", "content": m.tool_result})
            continue
        messages.append(msg_dict)

    # 3. Call LLM
    try:
        response = await chat_completion(
            messages=messages,
            model=chat.model or DEFAULT_MODEL,
            tools=tools,
            max_tokens=4096,
        )
    except Exception as e:
        msg_ai = Message(chat_id=chat_id, role="assistant", content=f"⚠️ Gagal terhubung ke AI: {e}")
        db.add(msg_ai)
        await db.commit()
        return {"error": str(e), "message_id": msg_ai.id}

    choice = response["choices"][0]
    finish_reason = choice.get("finish_reason", "stop")
    ai_message = choice["message"]

    # 4. Handle tool calls
    if finish_reason == "tool_calls" or ai_message.get("tool_calls"):
        tool_calls = ai_message["tool_calls"]
        tool_results = []

        for tc in tool_calls:
            func_name = tc["function"]["name"]
            func_args = json.loads(tc["function"]["arguments"])
            try:
                result_str = await execute_tool(func_name, func_args)
                tool_results.append({
                    "tool_call_id": tc["id"],
                    "role": "tool",
                    "content": result_str,
                })
            except Exception as e:
                tool_results.append({
                    "tool_call_id": tc["id"],
                    "role": "tool",
                    "content": json.dumps({"error": str(e)}),
                })

        # Simpan tool calls + results ke DB
        tool_calls_json = json.dumps(tool_calls)
        tool_results_json = json.dumps([tr["content"] for tr in tool_results])

        msg_tool_call = Message(
            chat_id=chat_id, role="assistant",
            content=ai_message.get("content") or "",
            tool_calls=tool_calls_json,
        )
        db.add(msg_tool_call)
        await db.commit()

        # Panggil LLM lagi dengan tool results
        messages.append({"role": "assistant", "content": ai_message.get("content") or "", "tool_calls": tool_calls})
        for tr in tool_results:
            messages.append(tr)

        try:
            response2 = await chat_completion(
                messages=messages,
                model=chat.model or DEFAULT_MODEL,
                max_tokens=4096,
            )
            final_content = response2["choices"][0]["message"]["content"]
        except Exception as e:
            final_content = f"⚠️ Gagal dapat respons AI setelah tools: {e}"

        # Simpan final response dengan tool results
        msg_ai = Message(
            chat_id=chat_id, role="assistant",
            content=final_content,
            tool_result=tool_results_json,
        )
        db.add(msg_ai)
        await db.commit()

        # Update chat title jika belum ada
        if not chat.title:
            chat.title = req.content[:60]
            await db.commit()

        return {
            "message_id": msg_ai.id,
            "content": final_content,
            "tool_calls": tool_calls_json,
            "tool_result": tool_results_json,
        }

    # 5. No tool calls — simpan response langsung
    final_content = ai_message.get("content", "")

    msg_ai = Message(chat_id=chat_id, role="assistant", content=final_content)
    db.add(msg_ai)
    await db.commit()

    if not chat.title:
        chat.title = req.content[:60]
        await db.commit()

    return {
        "message_id": msg_ai.id,
        "content": final_content,
    }
