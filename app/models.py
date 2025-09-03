from sqlalchemy import Column, String, Integer, DateTime, Text
from .database import Base
import datetime

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    message_id = Column(String, unique=True, index=True, nullable=False)
    session_id = Column(String, index=True, nullable=False)
    content = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    sender = Column(String, nullable=False)

    # Metadatos procesados
    word_count = Column(Integer, default=0)
    char_count = Column(Integer, default=0)
    processed_at = Column(DateTime, default=datetime.datetime.utcnow)
