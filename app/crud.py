from sqlalchemy.orm import Session
from . import models, schemas
from datetime import datetime

# ✅ Guardar un mensaje en la BD
def create_message(db: Session, message: schemas.MessageCreate):
    # Procesar metadatos
    word_count = len(message.content.split())
    char_count = len(message.content)

    db_message = models.Message(
        message_id=message.message_id,
        session_id=message.session_id,
        content=message.content,
        sender=message.sender,
        word_count=word_count,
        char_count=char_count,
        processed_at=datetime.utcnow()
    )

    db.add(db_message)
    db.commit()
    db.refresh(db_message)

    return db_message


# ✅ Consultar mensajes por session_id (con paginación opcional)
def get_messages_by_session(db: Session, session_id: str, skip: int = 0, limit: int = 10):
    return (
        db.query(models.Message)
        .filter(models.Message.session_id == session_id)
        .offset(skip)
        .limit(limit)
        .all()
    )
