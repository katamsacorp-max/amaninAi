"""AmaninAI — Lokal AI Asisten Kamu. FastAPI application."""
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, Form, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from backend.database import init_db, get_db
from backend.models import User, Chat, Message, Organization
from backend.routers.auth import get_current_user
from backend.routers import auth, chat, setup, system

templates = Jinja2Templates(directory="frontend/templates")


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(title="AmaninAI", version="0.1.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.mount("/static", StaticFiles(directory="frontend/static"), name="static")

app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(setup.router)
app.include_router(system.router)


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
        ctx = {"error": "Email atau password salah"}
        return templates.TemplateResponse(request, "login.html", ctx)
    if not user.is_active:
        ctx = {"error": "Akun belum di-approve"}
        return templates.TemplateResponse(request, "login.html", ctx)

    token = create_access_token(user.id, user.email, user.role)
    response = RedirectResponse("/chat", status_code=303)
    response.set_cookie("token", token, httponly=True, max_age=86400)
    return response


@app.post("/register", response_class=HTMLResponse)
async def register_action(request: Request, name: str = Form(...), email: str = Form(...), password: str = Form(...), organization_name: str = Form("Organisasi Saya"), db: AsyncSession = Depends(get_db)):
    existing = (await db.execute(select(User).where(User.email == email))).scalar_one_or_none()
    if existing:
        return templates.TemplateResponse(request, "register.html", {"error": "Email sudah terdaftar"})

    from backend.utils.auth import hash_password, create_access_token
    org = Organization(name=organization_name)
    db.add(org)
    await db.flush()

    user = User(organization_id=org.id, name=name, email=email, password_hash=hash_password(password), role="admin", is_active=True)
    db.add(user)
    await db.commit()

    token = create_access_token(user.id, user.email, user.role)
    response = RedirectResponse("/chat", status_code=303)
    response.set_cookie("token", token, httponly=True, max_age=86400)
    return response


@app.get("/chat", response_class=HTMLResponse)
@app.get("/chat/{chat_id}", response_class=HTMLResponse)
async def chat_page(request: Request, chat_id: str = None, q: str = None, db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("token")
    if not token:
        return RedirectResponse("/login")
    try:
        user = await _get_user_from_token(token, db)
    except Exception:
        return RedirectResponse("/login")

    org = (await db.execute(select(Organization).where(Organization.id == user.organization_id))).scalar_one_or_none()

    chats_result = (await db.execute(select(Chat).where(Chat.user_id == user.id).order_by(Chat.updated_at.desc()).limit(20))).scalars().all()

    active_chat = None
    messages = []
    if chat_id:
        active_chat = (await db.execute(select(Chat).where(Chat.id == chat_id, Chat.user_id == user.id))).scalar_one_or_none()
    elif chats_result:
        active_chat = chats_result[0]
    else:
        active_chat = Chat(user_id=user.id, model="llama3.2:3b")
        db.add(active_chat)
        await db.commit()

    if active_chat:
        msgs = (await db.execute(select(Message).where(Message.chat_id == active_chat.id).order_by(Message.created_at))).scalars().all()
        messages = [{"id": m.id, "role": m.role, "content": m.content, "tool_result": m.tool_result} for m in msgs]

    ctx = {
        "user": {"name": user.name, "organization_name": org.name if org else ""},
        "chats": [{"id": c.id, "title": c.title or "Chat Baru", "model": c.model} for c in chats_result],
        "active_chat": {"id": active_chat.id, "title": active_chat.title, "model": active_chat.model} if active_chat else None,
        "messages": messages,
        "query": q or "",
    }
    return templates.TemplateResponse(request, "chat.html", ctx)


@app.post("/chat")
@app.post("/chat/{chat_id}")
async def chat_send(request: Request, chat_id: str = None, message: str = Form(...), search: str = Form(""), action: str = Form(""), db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("token")
    if not token:
        return RedirectResponse("/login")
    try:
        user = await _get_user_from_token(token, db)
    except Exception:
        return RedirectResponse("/login")

    if chat_id:
        active_chat = (await db.execute(select(Chat).where(Chat.id == chat_id, Chat.user_id == user.id))).scalar_one_or_none()
        if not active_chat:
            return RedirectResponse("/chat")
    else:
        active_chat = Chat(user_id=user.id, title=message[:50] if len(message) > 50 else message, model="llama3.2:3b")
        db.add(active_chat)
        await db.commit()

    msg_user = Message(chat_id=active_chat.id, role="user", content=message)
    db.add(msg_user)
    await db.commit()

    # Web search jika tombol 🌐 ditekan
    if action == "search" and message.strip():
        from backend.tools.search import web_search
        search_result = await web_search(message)
        ai_response = f"🌐 **Pencarian Web**\n\n{search_result}\n\n⚠️ Mode demo — LLM belum terhubung untuk summarization."
    else:
        ai_response = f"👋 Hai {user.name}! AmaninAI siap membantu.\n\nKamu bilang: \"{message}\"\n\n⚠️ Ini mode demo — LLM belum terhubung. Setup Ollama dulu ya!"

    msg_ai = Message(chat_id=active_chat.id, role="assistant", content=ai_response)
    db.add(msg_ai)
    await db.commit()

    return RedirectResponse(f"/chat/{active_chat.id}", status_code=303)


@app.get("/chat/new")
async def chat_new(request: Request, q: str = "", db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("token")
    if not token:
        return RedirectResponse("/login")
    try:
        user = await _get_user_from_token(token, db)
    except Exception:
        return RedirectResponse("/login")

    new_chat = Chat(user_id=user.id, title=q[:50] if q else None, model="llama3.2:3b")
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


@app.get("/logout")
async def logout():
    response = RedirectResponse("/login")
    response.delete_cookie("token")
    return response


@app.get("/")
async def root():
    return RedirectResponse("/login")


async def _get_user_from_token(token: str, db: AsyncSession):
    from backend.utils.auth import decode_token
    payload = decode_token(token)
    user = (await db.execute(select(User).where(User.id == payload["sub"]))).scalar_one_or_none()
    if not user:
        raise Exception("User not found")
    return user
