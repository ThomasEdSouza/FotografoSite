from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# CONFIGURAÇÃO DO BANCO
DB_USER = "postgres"
DB_PASSWORD = "FotografoDB%40123"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "fotografo_db"

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# ENGINE (conexão principal)
engine = create_engine(
    DATABASE_URL,
    echo=True  
)

# Session (vai usar depois com FastAPI)
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)