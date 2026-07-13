"""Configuration de la base de données et gestion des sessions."""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.pool import StaticPool

DATABASE_URL = "sqlite:///:memory:"

# SQLite en mémoire : check_same_thread=False car FastAPI sert les requêtes
# depuis plusieurs threads ; StaticPool pour partager une unique connexion,
# sinon la base ":memory:" est recréée vide à chaque nouvelle connexion.
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()


def get_db():
    """Dépendance FastAPI : une session par requête, fermée à la fin."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
