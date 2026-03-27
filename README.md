# To-Do API (FastAPI)

## Hva er dette?

Et REST API for å håndtere en To-Do liste.

## Endepunkter

* GET /tasks – Hent alle oppgaver
* POST /tasks – Legg til oppgave
* PUT /tasks/{id} – Oppdater oppgave
* DELETE /tasks/{id} – Slett oppgave

## Hvordan kjøre

```bash
docker compose up --build
```

Åpne:
http://localhost:8000/docs

## Lagring

Data lagres i `data.json`.

## Teknologi

* FastAPI
* Docker
