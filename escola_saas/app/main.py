#from fastapi import FastAPI
#from app.routes import auth, alunos, eventos
#from app.database import Base, engine

#Base.metadata.create_all(bind=engine)

#app = FastAPI()

#app.include_router(auth.router, prefix="/auth")
#app.include_router(alunos.router, prefix="/alunos")
#app.include_router(eventos.router, prefix="/eventos")
from fastapi import FastAPI, Request, Form, UploadFile, File
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from app.database import Base, engine, SessionLocal
from app.models import Aluno
from app.routes import auth, alunos as alunos_api, eventos as eventos_api

# --- Cria tabelas automaticamente ---
Base.metadata.create_all(bind=engine)

# --- Instancia FastAPI ---
app = FastAPI(title="Painel Escola AI")

# --- Templates e arquivos estáticos ---
templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# --- Inclui rotas da API ---
app.include_router(auth.router, prefix="/auth")                 # Login JWT
app.include_router(alunos_api.router, prefix="/alunos_api")     # Rotas JSON para alunos
app.include_router(eventos_api.router, prefix="/eventos")       # Rotas JSON para eventos

# --- Função helper para DB ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Dashboard web: lista de alunos ---
@app.get("/dashboard")
def dashboard(request: Request, db: Session = next(get_db())):
    alunos = db.query(Aluno).all()
    return templates.TemplateResponse("dashboard.html", {"request": request, "alunos": alunos})

# --- Formulário para criar aluno via web ---
@app.get("/alunos/novo")
def novo_aluno_form(request: Request):
    return templates.TemplateResponse("alunos.html", {"request": request})

# --- Criar aluno via web ---
@app.post("/alunos/novo")
def criar_aluno_form(
    request: Request,
    nome: str = Form(...),
    telefone: str = Form(...),
    foto: UploadFile = File(None),
    db: Session = next(get_db())
):
    aluno = Aluno(nome=nome, telefone=telefone)
    
    # Salva foto, se enviada
    if foto:
        path = f"app/static/{foto.filename}"
        with open(path, "wb") as f:
            f.write(foto.file.read())
        aluno.foto = path
    
    db.add(aluno)
    db.commit()
    
    # Atualiza lista de alunos no dashboard
    alunos = db.query(Aluno).all()
    return templates.TemplateResponse("dashboard.html", {"request": request, "alunos": alunos})