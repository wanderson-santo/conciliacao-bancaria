import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# String de conexão apontando para o Docker que acabamos de subir
#SQLALCHEMY_DATABASE_URL = "postgresql://admin:adminpassword@localhost:5432/conciliacao"
SQLALCHEMY_DATABASE_URL = os.environ.get("DATABASE_URL")

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()