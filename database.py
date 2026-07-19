"""
Configuration de la connexion à PostgreSQL avec SQLAlchemy.
Adaptez DATABASE_URL à votre installation (utilisateur, mot de passe, port, nom de la base).
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Exemple : postgresql://<utilisateur>:<mot_de_passe>@<hote>:<port>/<nom_base>
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:passer@localhost:5432/gestion_etudiants",
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """Dépendance FastAPI : fournit une session et la ferme automatiquement."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
