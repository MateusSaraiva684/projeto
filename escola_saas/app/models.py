from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from app.database import Base
from datetime import datetime

class Escola(Base):
    __tablename__ = "escolas"
    id = Column(Integer, primary_key=True)
    nome = Column(String)

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
    senha = Column(String)
    escola_id = Column(Integer, ForeignKey("escolas.id"))

class Aluno(Base):
    __tablename__ = "alunos"
    id = Column(Integer, primary_key=True)
    nome = Column(String)
    foto = Column(String)
    telefone = Column(String)
    escola_id = Column(Integer, ForeignKey("escolas.id"))

class Evento(Base):
    __tablename__ = "eventos"
    id = Column(Integer, primary_key=True)
    aluno_id = Column(Integer, ForeignKey("alunos.id"))
    data = Column(DateTime, default=datetime.utcnow)