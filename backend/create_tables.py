from database import engine     
from models import Base

print("Criando Tabelas no banco...")

Base.metadata.create_all(bind=engine)

print("Tabelas criadas com sucesso!")
