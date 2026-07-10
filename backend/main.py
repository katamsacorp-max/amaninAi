"""AmaninAI — Lokal AI Asisten Kamu. FastAPI application."""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from backend.database import init_db
from backend.routers import auth, chat, setup, system


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(
    title="AmaninAI",
    version="0.1.0",
    description="Lokal AI Asisten Kamu",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(setup.router)
app.include_router(system.router)


@app.get("/")
async def root():
    return {"name": "AmaninAI", "version": "0.1.0", "tagline": "Lokal AI Asisten Kamu"}
