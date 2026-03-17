from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Evento

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def registrar_evento(aluno_id: int, db: Session = Depends(get_db)):
    evento = Evento(aluno_id=aluno_id)
    db.add(evento)
    db.commit()
    return {"msg": "Entrada registrada"}