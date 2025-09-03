from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# ✅ Schema de entrada (cuando el cliente envía un mensaje)
class MessageCreate(BaseModel):
    message_id: str = Field(..., example="msg_123")
    session_id: str = Field(..., example="session_001")
    content: str = Field(..., example="Hola compañero, ¿cómo estás?")
    sender: str = Field(..., example="user")

# ✅ Schema de salida (respuesta de la API con metadatos)
class MessageResponse(BaseModel):
    message_id: str
    session_id: str
    content: str
    timestamp: datetime
    sender: str
    word_count: int
    char_count: int
    processed_at: datetime

    class Config:
       # orm_mode = True
       from_attributes = True
