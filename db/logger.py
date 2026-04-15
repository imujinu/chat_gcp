from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

DATABASE_URL = "postgresql+asyncpg://postgres:1234@localhost:5432/chatbot_db"

engine = create_async_engine(DATABASE_URL, echo=True)

AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

Base = declarative_base()

class TimestampMixin:
    created_at = Column(DateTime, default=datetime.utcnow)

class ChatLog(Base, TimestampMixin):
    __tablename__= "chat_logs"

    id = Column(Integer, primary_key=True, index=True)
    channel = Column(String(50), nullable=False)
    user_id = Column(String(100), nullable=False)
    message = Column(Text, nullable=False)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
        await session.commit()