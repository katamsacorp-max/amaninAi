"""AmaninAI environment configuration."""
import os
from pathlib import Path

# ---- Paths ----
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = Path(os.getenv("AMANINAI_DATA_DIR", BASE_DIR / "data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)

# ---- Server ----
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8000"))
ENV = os.getenv("ENV", "development")
VERSION = "0.1.0"

# ---- Security ----
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-in-production-" + os.urandom(16).hex())
JWT_ALGORITHM = "HS256"
JWT_EXPIRES_IN = int(os.getenv("JWT_EXPIRES_IN", "86400"))  # 24 jam

# ---- Database ----
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite+aiosqlite:///{DATA_DIR}/amaninai.db")

# ---- AI Provider ----
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "llama3.2:3b")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")

# ---- Security flags ----
OFFLINE_MODE = os.getenv("OFFLINE_MODE", "true").lower() == "true"
AUTO_VERSION_CHECK = os.getenv("AUTO_VERSION_CHECK", "false").lower() == "true"
ERROR_REPORT_ENABLED = os.getenv("ERROR_REPORT_ENABLED", "true").lower() == "true"
