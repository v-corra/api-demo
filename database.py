import os

from dotenv import load_dotenv
from sqlalchemy import Column, Float, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Carica le variabili dal file .env quando esegui in locale.
# In produzione (Render) le variabili arrivano dall'ambiente, quindi
# load_dotenv() semplicemente non trova il .env e non fa nulla: nessun problema.
load_dotenv()

DATABASE_URL = os.environ["DATABASE_URL"]

# pool_pre_ping verifica che la connessione sia ancora viva prima di usarla:
# utile con il pooler di Supabase, che può chiudere connessioni inattive.
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={"sslmode": "require"},
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()


class Utente(Base):
    __tablename__ = "utenti"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    citta = Column(String)
    saldo = Column(Float, default=0.0)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
