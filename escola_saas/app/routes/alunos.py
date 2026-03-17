from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Aluno

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def criar_aluno(nome: str, telefone: str, escola_id: int, db: Session = Depends(get_db)):
    aluno = Aluno(nome=nome, telefone=telefone, escola_id=escola_id)
    db.add(aluno)
    db.commit()
    return aluno

@router.get("/")
def listar_alunos(db: Session = Depends(get_db)):
    return db.query(Aluno).all()