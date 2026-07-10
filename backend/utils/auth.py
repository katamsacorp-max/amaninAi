"""JWT authentication helpers."""
from datetime import datetime, timedelta
import bcrypt
import jwt
from backend.env import SECRET_KEY, JWT_ALGORITHM, JWT_EXPIRES_IN


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode(), hashed.encode())


def create_access_token(user_id: str, email: str, role: str) -> str:
    payload = {
        "sub": user_id,
        "email": email,
        "role": role,
        "exp": datetime.utcnow() + timedelta(seconds=JWT_EXPIRES_IN),
        "iat": datetime.utcnow(),
        "jti": f"{user_id}-{datetime.utcnow().timestamp()}",
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=JWT_ALGORITHM)


def decode_token(token: str) -> dict:
    return jwt.decode(token, SECRET_KEY, algorithms=[JWT_ALGORITHM])
