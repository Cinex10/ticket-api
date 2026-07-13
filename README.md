# Ticket API

Mini API REST de gestion de tickets, construite avec **FastAPI**, **Pydantic**
et **SQLAlchemy**.

La base de données est **SQLite en mémoire** : aucune donnée n'est persistée
après l'arrêt du serveur (conforme à l'énoncé).

## Fonctionnalités

| Méthode | URL | Description | Codes |
|---------|-----|-------------|-------|
| POST | `/tickets/` | Créer un ticket | 201, 422 |
| GET | `/tickets/` | Lister tous les tickets | 200 |
| GET | `/tickets/{id}` | Récupérer un ticket | 200, 404 |
| PUT | `/tickets/{id}` | Modifier un ticket | 200, 404, 422 |
| PATCH | `/tickets/{id}/close` | Fermer un ticket (idempotent) | 200, 404 |

Un ticket contient : `id`, `title`, `description`, `status`
(`open` / `stalled` / `closed`) et `created_at`.

## Structure du projet

```
app/
├── main.py            # crée l'app FastAPI, les tables, branche le router
├── database.py        # engine SQLite en mémoire + session + dépendance get_db
├── models.py          # modèle SQLAlchemy (table 'tickets')
├── schemas.py         # schémas Pydantic (entrée / sortie)
├── crud.py            # logique base de données (aucun HTTP)
└── routers/
    └── tickets.py     # routes HTTP (gestion des codes 404 / 201 / ...)
tests/
├── conftest.py        # fixtures : base de test isolée + client
└── test_tickets.py    # tests des endpoints
```

Séparation des responsabilités : le **router** gère le HTTP et appelle le
**crud**, qui est le seul à parler à la base. Le crud ne lève jamais d'erreur
HTTP : il renvoie `None` si un ticket est absent, et c'est le router qui
traduit en 404.

## Prérequis

- Python 3.10+

## Installation

```bash
python -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate
pip install -r requirements.txt
```

## Lancer l'API

```bash
uvicorn app.main:app --reload
```

L'API est disponible sur http://127.0.0.1:8000

- Documentation Swagger : http://127.0.0.1:8000/docs
- Documentation ReDoc : http://127.0.0.1:8000/redoc

### Exemple d'utilisation

```bash
# Créer un ticket
curl -X POST http://127.0.0.1:8000/tickets/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Bug login", "description": "Le login plante"}'

# Lister les tickets
curl http://127.0.0.1:8000/tickets/

# Fermer un ticket
curl -X PATCH http://127.0.0.1:8000/tickets/1/close
```

## Lancer les tests

```bash
pytest --cov=app --cov-report=term-missing
```

Couverture actuelle : **96 %** (minimum requis : 80 %).

## Linting

```bash
ruff check .
```

## Raccourcis Makefile

```bash
make install   # installe les dépendances
make run       # lance l'API
make test      # lance les tests + coverage
make lint      # lance ruff
```
