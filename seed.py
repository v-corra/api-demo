"""
Popola il database con utenti fittizi.
Eseguilo UNA VOLTA dopo aver configurato la DATABASE_URL nel .env:

    python seed.py

Attenzione: cancella gli utenti esistenti prima di reinserire.
"""

from faker import Faker

from database import Base, SessionLocal, Utente, engine

fake = Faker("it_IT")

# Crea la tabella se non esiste.
Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Pulisce la tabella per non accumulare duplicati a ogni esecuzione.
db.query(Utente).delete()

for _ in range(50):
    db.add(
        Utente(
            nome=fake.name(),
            email=fake.unique.email(),
            citta=fake.city(),
            saldo=round(fake.pyfloat(min_value=0, max_value=10000), 2),
        )
    )

db.commit()
db.close()

print("Inseriti 50 utenti fittizi su Supabase.")
