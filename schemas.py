"""
Schémas Pydantic : validation et sérialisation des données échangées par l'API.
"""
from typing import Optional
from pydantic import BaseModel, EmailStr, ConfigDict


class EtudiantBase(BaseModel):
    nom: str
    prenom: str
    age: int
    email: EmailStr
    telephone: Optional[str] = None


class EtudiantCreate(EtudiantBase):
    """Données attendues à la création (POST)."""
    pass


class EtudiantUpdate(EtudiantBase):
    """Données attendues à la modification (PUT)."""
    pass


class Etudiant(EtudiantBase):
    """Schéma de sortie, incluant l'identifiant généré par la base."""
    id: int

    model_config = ConfigDict(from_attributes=True)
