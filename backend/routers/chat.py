"""Chat router with SSE streaming."""
import json, asyncio
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from backend.database import get_db
from backend.models import Chat, Message, User
from backend.routers.auth import get_current_user

router = APIRouter(prefix="/api/v1/chats", tags=["chat"])


class ChatCreate(BaseModel):
    model: str = "llama3.2:3b"


class MessageSend(BaseModel):
    content: str


@router.get("")
async def list_chats(user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Chat).where(Chat.user_id == user.id).order_by(Chat.updated_at.desc()).limit(20)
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


async def stream_response(chat_id: str, content: str, user: User, db: AsyncSession):
    """Simulate SSE streaming. Nanti diganti real LLM call."""
    # Simpan pesan user
    msg_user = Message(chat_id=chat_id, role="user", content=content)
    db.add(msg_user)
    await db.commit()

    response_text = f"👋 Hai {user.name}! AmaninAI siap membantu. Kamu bilang: \"{content}\"\n\n⚠️ Mode demo — LLM belum terhubung. Setup Ollama dulu ya!"

    words = response_text.split(" ")
    for i, word in enumerate(words):
        yield f"data: {json.dumps({'token': word + (' ' if i < len(words)-1 else '')})}\n\n"
        await asyncio.sleep(0.05)

    # Simpan pesan assistant
    msg_ai = Message(chat_id=chat_id, role="assistant", content=response_text)
    db.add(msg_ai)
    await db.commit()

    yield f"data: {json.dumps({'done': True, 'message_id': msg_ai.id})}\n\n"


@router.post("/{chat_id}/messages")
async def send_message(chat_id: str, req: MessageSend, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    chat = (await db.execute(select(Chat).where(Chat.id == chat_id, Chat.user_id == user.id))).scalar_one_or_none()
    if not chat:
        raise HTTPException(status_code=404, detail="Chat tidak ditemukan")

    return StreamingResponse(stream_response(chat_id, req.content, user, db), media_type="text/event-stream")


@router.get("/{chat_id}")
async def get_chat(chat_id: str, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    chat = (await db.execute(select(Chat).where(Chat.id == chat_id, Chat.user_id == user.id))).scalar_one_or_none()
    if not chat:
        raise HTTPException(status_code=404, detail="Chat tidak ditemukan")

    msgs = (await db.execute(select(Message).where(Message.chat_id == chat_id).order_by(Message.created_at))).scalars().all()
    return {
        "id": chat.id,
        "model": chat.model,
        "messages": [{"id": m.id, "role": m.role, "content": m.content, "created_at": str(m.created_at)} for m in msgs],
    }
