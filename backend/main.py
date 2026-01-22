from fastapi import FastAPI, Depends, Body
from sqlalchemy.orm import Session
from pydantic import BaseModel



from database import SessionLocal
from models import Orcamento
from schemas import OrcamentoCreate, OrcamentoResponse

app = FastAPI(title="API Fotografo")

def get_db():
    db = SessionLocal()
    try: 
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"Status": "A rota da API esta funcionando corretamente!"}
                  

@app.post("\orcamento", response_model=OrcamentoResponse)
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
