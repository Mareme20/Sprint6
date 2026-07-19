"""
Modèles SQLAlchemy (ORM) : correspondance entre les classes Python et les tables PostgreSQL.
"""
from sqlalchemy import Column, Integer, String

from database import Base


class Etudiant(Base):
    __tablename__ = "etudiants"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, nullable=False)
    prenom = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    # Ajouté au sprint 6, via une migration Alembic (voir alembic/versions/)
    telephone = Column(String, nullable=True)
