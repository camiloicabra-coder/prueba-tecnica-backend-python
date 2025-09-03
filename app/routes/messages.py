from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import app.crud as crud
import app.schemas as schemas
import app.database as database

# Crear router
router = APIRouter(
    prefix="/api/messages",
    tags=["messages"]
)

# Dependencia: obtener sesión de BD
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ✅ POST /api/messages → crear un mensaje
@router.post("/", response_model=schemas.MessageResponse)
def create_message(message: schemas.MessageCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_message(db, message)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al guardar mensaje: {str(e)}")

# ✅ GET /api/messages/{session_id} → listar mensajes de una sesión
@router.get("/{session_id}", response_model=List[schemas.MessageResponse])
def get_messages(session_id: str, skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    messages = crud.get_messages_by_session(db, session_id, skip=skip, limit=limit)
    if not messages:
        raise HTTPException(status_code=404, detail="No se encontraron mensajes para esta sesión")
    return messages
