"""SQLAlchemy models for AmaninAI."""
import uuid
from datetime import datetime
from sqlalchemy import Column, String, Boolean, Integer, Text, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from backend.database import Base


def _uuid():
    return uuid.uuid4().hex


class Organization(Base):
    __tablename__ = "organization"
    id = Column(String, primary_key=True, default=_uuid)
    name = Column(String, nullable=False)
    sector = Column(String, default="custom")
    created_at = Column(DateTime, default=datetime.utcnow)

    users = relationship("User", back_populates="organization")


class User(Base):
    __tablename__ = "user"
    id = Column(String, primary_key=True, default=_uuid)
    organization_id = Column(String, ForeignKey("organization.id"), nullable=False)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    password_hash = Column(String, nullable=False)
    role = Column(String, default="member")  # admin, member
    is_active = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    organization = relationship("Organization", back_populates="users")
    chats = relationship("Chat", back_populates="user")


class Chat(Base):
    __tablename__ = "chat"
    id = Column(String, primary_key=True, default=_uuid)
    user_id = Column(String, ForeignKey("user.id"), nullable=False)
    title = Column(String, nullable=True)
    model = Column(String, default="llama3.2:3b")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="chats")
    messages = relationship("Message", back_populates="chat", order_by="Message.created_at")


class Message(Base):
    __tablename__ = "message"
    id = Column(String, primary_key=True, default=_uuid)
    chat_id = Column(String, ForeignKey("chat.id"), nullable=False)
    role = Column(String, nullable=False)  # user, assistant, system, tool
    content = Column(Text, nullable=False)
    tool_calls = Column(Text, nullable=True)  # JSON
    tool_result = Column(Text, nullable=True)  # JSON
    created_at = Column(DateTime, default=datetime.utcnow)

    chat = relationship("Chat", back_populates="messages")


class AIProvider(Base):
    __tablename__ = "ai_provider"
    id = Column(String, primary_key=True, default=_uuid)
    org_id = Column(String, ForeignKey("organization.id"), nullable=False)
    provider = Column(String, nullable=False)  # ollama, openai
    base_url = Column(String, nullable=False)
    api_key = Column(String, nullable=True)
    is_default = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class DataConnector(Base):
    __tablename__ = "data_connector"
    id = Column(String, primary_key=True, default=_uuid)
    org_id = Column(String, ForeignKey("organization.id"), nullable=False)
    type = Column(String, nullable=False)  # katamsacore, mysql, csv
    name = Column(String, nullable=False)
    config = Column(Text, nullable=False)  # JSON
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class SetupProgress(Base):
    __tablename__ = "setup_progress"
    org_id = Column(String, ForeignKey("organization.id"), primary_key=True)
    step = Column(Integer, default=0)
    completed = Column(Boolean, default=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# Indexes
Index("idx_chat_user", Chat.user_id)
Index("idx_message_chat", Message.chat_id)
