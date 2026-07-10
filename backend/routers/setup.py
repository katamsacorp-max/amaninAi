"""Setup wizard router."""
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from backend.database import get_db
from backend.models import Organization, User, AIProvider, DataConnector, SetupProgress
from backend.routers.auth import get_current_user

router = APIRouter(prefix="/api/v1/setup", tags=["setup"])


class OrgSetup(BaseModel):
    name: str
    sector: str = "custom"  # business, healthcare, education, government, custom


class AdminSetup(BaseModel):
    name: str
    email: str
    password: str


class AIProviderSetup(BaseModel):
    provider: str  # ollama, openai
    base_url: str
    api_key: str = ""


class ConnectorSetup(BaseModel):
    type: str
    name: str
    config: dict  # JSON config


@router.get("/status")
async def setup_status(db: AsyncSession = Depends(get_db)):
    """Cek apakah setup sudah pernah dilakukan."""
    orgs = (await db.execute(select(Organization).limit(1))).scalar_one_or_none()
    if not orgs:
        return {"step": 0, "completed": False, "message": "Belum ada setup"}
    progress = (await db.execute(select(SetupProgress).where(SetupProgress.org_id == orgs.id))).scalar_one_or_none()
    if progress and progress.completed:
        return {"step": 5, "completed": True, "message": "Setup sudah selesai", "org": orgs.name}
    return {"step": progress.step if progress else 1, "completed": False, "org": orgs.name}


@router.post("/organization")
async def setup_organization(req: OrgSetup, db: AsyncSession = Depends(get_db)):
    existing = (await db.execute(select(Organization).limit(1))).scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=400, detail="Organisasi sudah ada. Reset data dulu.")

    org = Organization(name=req.name, sector=req.sector)
    db.add(org)
    await db.flush()

    progress = SetupProgress(org_id=org.id, step=1)
    db.add(progress)
    await db.commit()
    return {"org_id": org.id, "name": org.name, "next_step": 2}


@router.post("/admin")
async def setup_admin(req: AdminSetup, db: AsyncSession = Depends(get_db)):
    org = (await db.execute(select(Organization).limit(1))).scalar_one_or_none()
    if not org:
        raise HTTPException(status_code=400, detail="Setup organisasi dulu.")

    from backend.utils.auth import hash_password
    existing = (await db.execute(select(User).where(User.email == req.email))).scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=400, detail="Email sudah terdaftar")

    user = User(
        organization_id=org.id, name=req.name, email=req.email,
        password_hash=hash_password(req.password), role="admin", is_active=True,
    )
    db.add(user)

    progress = (await db.execute(select(SetupProgress).where(SetupProgress.org_id == org.id))).scalar_one()
    progress.step = 2
    await db.commit()

    from backend.utils.auth import create_access_token
    token = create_access_token(user.id, user.email, user.role)
    return {"token": token, "next_step": 3}


@router.post("/ai-provider")
async def setup_ai(req: AIProviderSetup, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    provider = AIProvider(org_id=user.organization_id, provider=req.provider, base_url=req.base_url, api_key=req.api_key, is_default=True)
    db.add(provider)

    progress = (await db.execute(select(SetupProgress).where(SetupProgress.org_id == user.organization_id))).scalar_one()
    progress.step = 3
    await db.commit()
    return {"status": "ok", "next_step": 4}


@router.post("/complete")
async def complete_setup(user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    progress = (await db.execute(select(SetupProgress).where(SetupProgress.org_id == user.organization_id))).scalar_one()
    progress.step = 5
    progress.completed = True
    await db.commit()
    return {"status": "ok", "message": "Setup selesai! Selamat datang di AmaninAI."}
