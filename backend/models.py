from sqlalchemy import Column, Integer, Text, String, DateTime
from sqlalchemy.orm import declarative_base
from datetime import  datetime

Base = declarative_base()

class Orcamento(Base):

    __tablename__ = "orcamentos"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(200), nullable=False ) 
    whatsapp = Column(String(20), nullable=False)
    servicos = Column(String(100), nullable=False)
    mensagem = Column(Text, nullable=True)
    criado_em = Column(DateTime, default=datetime.utcnow) 