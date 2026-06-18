from typing import List, Optional

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session

from database import Base, Utente, engine, get_db

# Crea le tabelle all'avvio se non esistono ancora.
# Comodo per una demo; in progetti seri si usano le migrazioni (Alembic).
Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Demo", version="1.0.0")


# ---- Schemi Pydantic (validazione input/output) ----

class UtenteIn(BaseModel):
    nome: str
    email: EmailStr
    citta: Optional[str] = None
    saldo: float = 0.0


class UtenteOut(UtenteIn):
    id: int

    class Config:
        from_attributes = True


# ---- Endpoint ----

@app.get("/")
def home():
    return {"messaggio": "API attiva. Vai su /docs per la documentazione."}


@app.get("/utenti", response_model=List[UtenteOut])
def lista_utenti(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return db.query(Utente).offset(skip).limit(limit).all()


@app.get("/utenti/{utente_id}", response_model=UtenteOut)
def get_utente(utente_id: int, db: Session = Depends(get_db)):
    u = db.get(Utente, utente_id)
    if not u:
        raise HTTPException(404, "Utente non trovato")
    return u


@app.post("/utenti", response_model=UtenteOut, status_code=201)
def crea_utente(dati: UtenteIn, db: Session = Depends(get_db)):
    u = Utente(**dati.model_dump())
    db.add(u)
    db.commit()
    db.refresh(u)
    return u


@app.delete("/utenti/{utente_id}", status_code=204)
def elimina_utente(utente_id: int, db: Session = Depends(get_db)):
    u = db.get(Utente, utente_id)
    if not u:
        raise HTTPException(404, "Utente non trovato")
    db.delete(u)
    db.commit()
