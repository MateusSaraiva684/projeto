from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Usuario
from app.auth import criar_token

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def teste():
    return {"msg": "auth funcionando"}        

@router.post("/login")
def login(email: str, senha: str, db: Session = Depends(get_db)):
    user = db.query(Usuario).filter_by(email=email, senha=senha).first()

    if not user:
        return {"erro": "Credenciais inválidas"}

    token = criar_token({"user_id": user.id})
    return {"token": token}