# Libreria API Demo

## Requisiti

* Python 3.10+
* Poetry installato

## Installazione

Clona il progetto e entra nella cartella:

```bash
git clone <url-repository>
cd <libreria_api>
```

Installa le dipendenze:

```bash
poetry install
```

## Avvio del server

```bash
poetry run uvicorn libreria_api.main:app --reload
```

## Documentazione API

Una volta avviato il server:

* Swagger UI: http://127.0.0.1:8000/docs
* ReDoc: http://127.0.0.1:8000/redoc

## Endpoint principali

* `GET /` → stato API
* `GET /libri/` → lista libri
* `GET /libri/{id}` → dettaglio libro
* `POST /aggiungi-libro/` → aggiungi libro
