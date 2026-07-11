"""AmaninAI — Lokal AI Asisten Kamu. FastAPI application v0.2."""
import json, os
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, Form, Depends, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from backend.database import init_db, get_db
from backend.models import User, Chat, Message, Organization
from backend.routers.auth import get_current_user
from backend.routers import auth, chat, setup, system
from backend.env import DATA_DIR

# LLM config
DEFAULT_MODEL_LLM = os.getenv("DEFAULT_MODEL", "openai/gpt-5.5")

templates = Jinja2Templates(directory="frontend/templates")


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(title="AmaninAI", version="0.2.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.mount("/static", StaticFiles(directory="frontend/static"), name="static")

app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(setup.router)
app.include_router(system.router)


# ── Helper ──────────────────────────────────────
async def _get_user(token: str, db: AsyncSession):
    from backend.utils.auth import decode_token
    payload = decode_token(token)
    user = (await db.execute(select(User).where(User.id == payload["sub"]))).scalar_one_or_none()
    if not user:
        raise Exception("User not found")
    return user


async def _build_workspace_ctx(request: Request, db: AsyncSession, chat_id: str = None, active_tab: str = "chat"):
    """Build context for the workspace template."""
    token = request.cookies.get("token")
    if not token:
        return None, None
    try:
        user = await _get_user(token, db)
    except Exception:
        return None, None

    org = (await db.execute(select(Organization).where(Organization.id == user.organization_id))).scalar_one_or_none()

    # Sessions (chat list)
    chats_result = (await db.execute(
        select(Chat).where(Chat.user_id == user.id).order_by(Chat.updated_at.desc()).limit(30)
    )).scalars().all()
    sessions = [{"id": c.id, "title": c.title or "Chat Baru", "model": c.model, "icon": "💬"} for c in chats_result]

    # Active session
    active_session = None
    messages = []
    if chat_id:
        active_session = (await db.execute(
            select(Chat).where(Chat.id == chat_id, Chat.user_id == user.id)
        )).scalar_one_or_none()
    elif chats_result:
        active_session = chats_result[0]
    else:
        active_session = Chat(user_id=user.id, model=DEFAULT_MODEL_LLM)
        db.add(active_session)
        await db.commit()

    msgs = []
    if active_session:
        msgs_result = (await db.execute(
            select(Message).where(Message.chat_id == active_session.id).order_by(Message.created_at)
        )).scalars().all()
        msgs = [{"id": m.id, "role": m.role, "content": m.content, "tool_result": m.tool_result} for m in msgs_result]

    ctx = {
        "active_session": {"id": active_session.id, "title": active_session.title, "model": active_session.model} if active_session else None,
        "sessions_json": json.dumps(sessions),
        "org_name": org.name if org else "",
        "user_name": user.name,
        "user_initials": user.name[:2].upper() if user.name else "??",
        "is_admin": user.role == "admin",
        "active_tab": active_tab,
        "messages": msgs,
        "query": request.query_params.get("q", ""),
        "search_enabled": False,
    }
    return ctx, user


async def _chat_with_llm(db, chat_id: str, user, message: str, model: str = DEFAULT_MODEL_LLM):
    """Kirim chat ke LLM (Atlas Cloud) dengan tool calling support."""
    from backend.utils.llm import chat_completion, get_available_tools, build_system_prompt
    from backend.tools import execute_tool

    org = (await db.execute(select(Organization).where(Organization.id == user.organization_id))).scalar_one_or_none()
    tools = get_available_tools()
    system_prompt = build_system_prompt(org.name if org else "Organisasi", tools)

    # Ambil history chat (maks 20 pesan terakhir)
    history = (await db.execute(
        select(Message).where(Message.chat_id == chat_id).order_by(Message.created_at.desc()).limit(20)
    )).scalars().all()
    history = list(reversed(history))

    messages = [{"role": "system", "content": system_prompt}]
    for m in history:
        if m.role == "tool":
            continue  # tool results handled inline below
        msg_dict = {"role": m.role, "content": m.content or ""}
        if m.tool_calls:
            msg_dict["tool_calls"] = json.loads(m.tool_calls)
        messages.append(msg_dict)

    # Call LLM
    response = await chat_completion(messages=messages, model=model, tools=tools, max_tokens=4096)
    choice = response["choices"][0]
    ai_message = choice["message"]
    finish_reason = choice.get("finish_reason", "stop")

    # Handle tool calls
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

        tool_results_json = json.dumps([tr["content"] for tr in tool_results], ensure_ascii=False)

        # Panggil LLM lagi dengan tool results
        messages.append({"role": "assistant", "content": ai_message.get("content") or "", "tool_calls": tool_calls})
        for tr in tool_results:
            messages.append(tr)

        try:
            response2 = await chat_completion(messages=messages, model=model, max_tokens=4096)
            final_content = response2["choices"][0]["message"]["content"]
        except Exception as e:
            final_content = f"⚠️ Gagal dapat respons AI setelah tools: {e}"

        return final_content, tool_results_json

    return ai_message.get("content", ""), None


# ── Auth Pages ──────────────────────────────────
@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse(request, "login.html", {})


@app.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    return templates.TemplateResponse(request, "register.html", {})


@app.post("/login", response_class=HTMLResponse)
async def login_action(request: Request, email: str = Form(...), password: str = Form(...), db: AsyncSession = Depends(get_db)):
    from backend.utils.auth import verify_password, create_access_token
    user = (await db.execute(select(User).where(User.email == email))).scalar_one_or_none()
    if not user or not verify_password(password, user.password_hash):
        return templates.TemplateResponse(request, "login.html", {"request": request, "error": "Email atau password salah"})
    if not user.is_active:
        return templates.TemplateResponse(request, "login.html", {"request": request, "error": "Akun belum di-approve"})

    token = create_access_token(user.id, user.email, user.role)
    response = RedirectResponse("/chat", status_code=303)
    response.set_cookie("token", token, httponly=True, max_age=86400, path="/")
    return response


@app.post("/register", response_class=HTMLResponse)
async def register_action(request: Request, name: str = Form(...), email: str = Form(...), password: str = Form(...), organization_name: str = Form("Organisasi Saya"), db: AsyncSession = Depends(get_db)):
    existing = (await db.execute(select(User).where(User.email == email))).scalar_one_or_none()
    if existing:
        return templates.TemplateResponse(request, "register.html", {"request": request, "error": "Email sudah terdaftar"})

    from backend.utils.auth import hash_password, create_access_token
    org = Organization(name=organization_name)
    db.add(org)
    await db.flush()

    user = User(organization_id=org.id, name=name, email=email, password_hash=hash_password(password), role="admin", is_active=True)
    db.add(user)
    await db.commit()

    token = create_access_token(user.id, user.email, user.role)
    response = RedirectResponse("/chat", status_code=303)
    response.set_cookie("token", token, httponly=True, max_age=86400, path="/")
    return response


# ── Workspace (Authenticated) ───────────────────
@app.get("/chat", response_class=HTMLResponse)
@app.get("/chat/{chat_id}", response_class=HTMLResponse)
async def chat_page(request: Request, chat_id: str = None, db: AsyncSession = Depends(get_db)):
    ctx, user = await _build_workspace_ctx(request, db, chat_id, "chat")
    if ctx is None:
        return RedirectResponse("/login")
    return templates.TemplateResponse(request, "workspace.html", {**ctx, "request": request})


# ── Tab Content (HTMX) ─────────────────────────
@app.get("/workspace/tab/chat", response_class=HTMLResponse)
async def tab_chat(request: Request, session_id: str = None, db: AsyncSession = Depends(get_db)):
    ctx, user = await _build_workspace_ctx(request, db, session_id, "chat")
    if ctx is None:
        return HTMLResponse("<div class='chat-empty'>Session expired. Silakan login ulang.</div>")
    return templates.TemplateResponse(request, "tabs/chat.html", {**ctx, "request": request})


@app.get("/workspace/tab/files", response_class=HTMLResponse)
async def tab_files(request: Request, session_id: str = None, db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("token")
    if not token:
        return HTMLResponse("<div>Unauthorized</div>", status_code=401)
    return templates.TemplateResponse(request, "tabs/files.html", {"request": request})


@app.get("/workspace/tab/terminal", response_class=HTMLResponse)
async def tab_terminal(request: Request, db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("token")
    if not token:
        return HTMLResponse("<div>Unauthorized</div>", status_code=401)
    try:
        user = await _get_user(token, db)
        if user.role != "admin":
            return HTMLResponse("<div class='terminal-error'>Terminal hanya untuk admin</div>")
    except Exception:
        return HTMLResponse("<div>Unauthorized</div>", status_code=401)
    return templates.TemplateResponse(request, "tabs/terminal.html", {"request": request, "show_terminal": True})


@app.get("/workspace/tab/tools", response_class=HTMLResponse)
async def tab_tools(request: Request, session_id: str = None, db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("token")
    if not token:
        return HTMLResponse("<div>Unauthorized</div>", status_code=401)
    return templates.TemplateResponse(request, "tabs/tools.html", {"request": request})


# ── Chat Send (with LLM + Tools) ───────────────
@app.post("/chat")
@app.post("/chat/{chat_id}")
async def chat_send(request: Request, chat_id: str = None, message: str = Form(...), search: str = Form(""), action: str = Form(""), db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("token")
    if not token:
        return RedirectResponse("/login")
    try:
        user = await _get_user(token, db)
    except Exception:
        return RedirectResponse("/login")

    if chat_id:
        active_chat = (await db.execute(select(Chat).where(Chat.id == chat_id, Chat.user_id == user.id))).scalar_one_or_none()
        if not active_chat:
            return RedirectResponse("/chat")
    else:
        active_chat = Chat(user_id=user.id, title=message[:50] if len(message) > 50 else message, model=DEFAULT_MODEL_LLM)
        db.add(active_chat)
        await db.commit()

    # Simpan pesan user
    msg_user = Message(chat_id=active_chat.id, role="user", content=message)
    db.add(msg_user)
    await db.commit()

    # Web search via SearXNG
    if action == "search" and message.strip():
        from backend.tools.search import web_search
        search_result = await web_search(message)
        ai_response = f"🌐 **Pencarian Web**\n\n{search_result}"
        msg_ai = Message(chat_id=active_chat.id, role="assistant", content=ai_response)
        db.add(msg_ai)
        await db.commit()
    else:
        # === Real LLM Chat via Atlas Cloud ===
        try:
            ai_response, tool_result_str = await _chat_with_llm(
                db=db, chat_id=active_chat.id, user=user, message=message,
                model=active_chat.model or DEFAULT_MODEL_LLM,
            )
        except Exception as e:
            ai_response = f"⚠️ Gagal terhubung ke AI: {e}"

        msg_ai = Message(
            chat_id=active_chat.id, role="assistant",
            content=ai_response,
            tool_result=tool_result_str if tool_result_str else None,
        )
        db.add(msg_ai)
        await db.commit()

    # Update title jika chat baru
    if not active_chat.title:
        active_chat.title = message[:60]
        await db.commit()

    # HTMX: return partial chat HTML
    if request.headers.get("HX-Request"):
        msgs_result = (await db.execute(select(Message).where(Message.chat_id == active_chat.id).order_by(Message.created_at))).scalars().all()
        msgs = [{"id": m.id, "role": m.role, "content": m.content, "tool_result": m.tool_result} for m in msgs_result]
        ctx = {
            "messages": msgs,
            "user_name": user.name,
            "active_session": {"id": active_chat.id, "title": active_chat.title, "model": active_chat.model},
            "query": "",
            "search_enabled": False,
        }
        return templates.TemplateResponse(request, "tabs/chat.html", {**ctx, "request": request})

    return RedirectResponse(f"/chat/{active_chat.id}", status_code=303)


@app.get("/chat/new")
async def chat_new(request: Request, q: str = "", db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("token")
    if not token:
        return RedirectResponse("/login")
    try:
        user = await _get_user(token, db)
    except Exception:
        return RedirectResponse("/login")

    new_chat = Chat(user_id=user.id, title=q[:50] if q else None, model=DEFAULT_MODEL_LLM)
    db.add(new_chat)
    await db.commit()

    if q:
        msg_user = Message(chat_id=new_chat.id, role="user", content=q)
        db.add(msg_user)
        ai_response = f"👋 Hai {user.name}! Mode demo.\n\nKamu tanya: \"{q}\"\n\n⚠️ LLM belum terhubung."
        msg_ai = Message(chat_id=new_chat.id, role="assistant", content=ai_response)
        db.add(msg_ai)
        await db.commit()

    return RedirectResponse(f"/chat/{new_chat.id}", status_code=303)


# ── API: File Browser ──────────────────────────
@app.get("/api/v1/files")
async def list_files(request: Request):
    token = request.cookies.get("token")
    if not token:
        return JSONResponse({"error": "Unauthorized"}, status_code=401)

    import os, time
    export_dir = DATA_DIR / "exports"
    export_dir.mkdir(parents=True, exist_ok=True)

    files = []
    for f in sorted(export_dir.iterdir(), key=lambda x: x.stat().st_mtime, reverse=True):
        stat = f.stat()
        size_kb = stat.st_size / 1024
        size_display = f"{size_kb:.1f} KB" if size_kb < 1024 else f"{size_kb/1024:.1f} MB"
        files.append({
            "name": f.name,
            "is_dir": f.is_dir(),
            "size": stat.st_size,
            "size_display": size_display,
            "modified": time.strftime("%d %b %Y %H:%M", time.localtime(stat.st_mtime)),
        })
    return {"files": files}


@app.get("/api/v1/files/download")
async def download_file(request: Request, path: str):
    token = request.cookies.get("token")
    if not token:
        return JSONResponse({"error": "Unauthorized"}, status_code=401)

    import os
    from fastapi.responses import FileResponse
    file_path = (DATA_DIR / "exports" / path).resolve()
    if not file_path.exists() or not str(file_path).startswith(str((DATA_DIR / "exports").resolve())):
        return JSONResponse({"error": "File not found"}, status_code=404)

    return FileResponse(file_path, filename=file_path.name)


@app.delete("/api/v1/files/{filename:path}")
async def delete_file(request: Request, filename: str):
    token = request.cookies.get("token")
    if not token:
        return JSONResponse({"error": "Unauthorized"}, status_code=401)

    file_path = (DATA_DIR / "exports" / filename).resolve()
    if not file_path.exists() or not str(file_path).startswith(str((DATA_DIR / "exports").resolve())):
        return JSONResponse({"error": "File not found"}, status_code=404)

    file_path.unlink()
    return {"status": "ok"}


# ── WebSocket: Terminal ────────────────────────
@app.websocket("/ws/terminal")
async def ws_terminal(websocket: WebSocket):
    await websocket.accept()
    import asyncio, subprocess, os

    try:
        proc = await asyncio.create_subprocess_shell(
            "/bin/bash",
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            env={**os.environ, "TERM": "xterm-256color", "HOME": os.path.expanduser("~")},
        )

        async def read_stdout():
            while True:
                line = await proc.stdout.read(1024)
                if not line:
                    break
                await websocket.send_bytes(line)

        async def read_ws():
            while True:
                data = await websocket.receive_text()
                proc.stdin.write(data.encode())
                await proc.stdin.drain()

        # Run both concurrently
        loop = asyncio.get_event_loop()
        task_out = loop.create_task(read_stdout())
        task_in = loop.create_task(read_ws())

        done, pending = await asyncio.wait(
            [task_out, task_in],
            return_when=asyncio.FIRST_COMPLETED,
        )
        for task in pending:
            task.cancel()

    except WebSocketDisconnect:
        pass
    except Exception:
        pass
    finally:
        try:
            proc.terminate()
            await asyncio.wait_for(proc.wait(), timeout=3)
        except Exception:
            proc.kill()


# ── Misc ───────────────────────────────────────
@app.get("/logout")
async def logout():
    response = RedirectResponse("/login")
    response.delete_cookie("token", path="/")
    return response


@app.get("/")
async def root(request: Request, db: AsyncSession = Depends(get_db)):
    """Redirect to chat if logged in, otherwise login."""
    token = request.cookies.get("token")
    if token:
        try:
            await _get_user(token, db)
            return RedirectResponse("/chat")
        except Exception:
            pass
    return RedirectResponse("/login")
