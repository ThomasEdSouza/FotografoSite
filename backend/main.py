from fastapi import FastAPI, Depends, Body
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Orcamento
from schemas import OrcamentoCreate, OrcamentoResponse

app = FastAPI(title="API Fotografo")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # depois você pode restringir
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try: 
        yield db
    finally:
        db.close()


@app.get("/")
def read_root():
    return {"Status": "A rota da API esta funcionando corretamente!"}
                  

@app.post("/orcamento", response_model=OrcamentoResponse)
def criar_orcamento(
    orcamento: OrcamentoCreate = Body(...),
    db: Session = Depends(get_db)
):
    novo_orcamento = Orcamento(
        nome = orcamento.nome,
        whatsapp = orcamento.whatsapp,
        servico=orcamento.servico,
        mensagem = orcamento.mensagem
    )
            
    db.add(novo_orcamento)
    db.commit()
    db.refresh(novo_orcamento)
        
    return novo_orcamento
