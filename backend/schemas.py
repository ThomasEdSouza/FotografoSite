from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class OrcamentoBase(BaseModel):
  nome: str = Field(..., min_length=1)
  whatsapp: str = Field(..., min_length=1)
  servico: str = Field(..., min_length=1)
  mensagem: Optional[str] = None

class OrcamentoCreate(OrcamentoBase):
    pass 


class OrcamentoResponse(OrcamentoBase):
    id: int
    criado_em: datetime

    class Config:
      orm_mode = True