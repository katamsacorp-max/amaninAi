"""System router — health, version."""
from fastapi import APIRouter
from backend.env import VERSION

router = APIRouter(prefix="/api/v1", tags=["system"])


@router.get("/health")
async def health():
    return {"status": "ok", "version": VERSION}


@router.get("/version")
async def version():
    return {"version": VERSION, "name": "AmaninAI", "tagline": "Lokal AI Asisten Kamu"}
