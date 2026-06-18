# API Demo — FastAPI + Supabase

API REST CRUD su utenti fittizi, con database PostgreSQL ospitato su Supabase
e deploy su Render.

## File del progetto

| File              | A cosa serve                                            |
|-------------------|---------------------------------------------------------|
| `main.py`         | L'API FastAPI con gli endpoint CRUD                     |
| `database.py`     | Connessione al DB e modello `Utente`                    |
| `seed.py`         | Popola il DB con 50 utenti fittizi (da eseguire una volta) |
| `requirements.txt`| Dipendenze Python                                       |
| `.env.example`    | Modello per le variabili d'ambiente (copialo in `.env`) |
| `.gitignore`      | Esclude `.env` e file temporanei da GitHub              |
| `render.yaml`     | Configurazione per il deploy su Render                  |

## Avvio in locale

1. Crea l'ambiente virtuale e installa le dipendenze:
   ```bash
   python -m venv venv
   source venv/bin/activate    # su Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Copia `.env.example` in `.env` e inserisci la tua `DATABASE_URL` di Supabase.

3. Popola il database:
   ```bash
   python seed.py
   ```

4. Avvia il server:
   ```bash
   uvicorn main:app --reload
   ```

5. Apri http://localhost:8000/docs

## Endpoint

- `GET    /utenti`          — lista (con `?skip=` e `?limit=`)
- `GET    /utenti/{id}`     — singolo utente
- `POST   /utenti`          — crea utente
- `DELETE /utenti/{id}`     — elimina utente
