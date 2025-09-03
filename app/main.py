from fastapi import FastAPI
import app.models as models
import app.database as database
from app.routes import messages

# Crear tablas
models.Base.metadata.create_all(bind=database.engine)

# Crear aplicación
app = FastAPI()

# Incluir rutas
app.include_router(messages.router)

@app.get("/")
def root():
    return {"message": "🚀 API de Mensajes funcionando"}
