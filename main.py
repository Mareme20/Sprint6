"""
API de gestion des étudiants — connectée à PostgreSQL via SQLAlchemy.
La structure de la table est désormais gérée par Alembic (voir alembic/versions/) :
Base.metadata.create_all() n'est donc plus utilisé pour créer la table etudiants.
"""
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware  # <-- AJOUTER CETTE LIGNE
from sqlalchemy.orm import Session

import models
import schemas
from database import get_db

app = FastAPI(title="Gestion des étudiants — PostgreSQL + Alembic")

# <-- AJOUTER CE BLOC JUSTE ICI POUR CONFIGURER LE CORS -->
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Autorise Swagger et les applications externes
    allow_credentials=True,
    allow_methods=["*"],  # Autorise POST, GET, PUT, DELETE, etc.
    allow_headers=["*"],  # Autorise tous les en-têtes (headers)
)


@app.get("/")
def accueil():
    return {"message": "API connectée à PostgreSQL (migrations gérées par Alembic)"}

 
@app.get("/etudiants", response_model=list[schemas.Etudiant])
def lister_etudiants(db: Session = Depends(get_db)):
    return db.query(models.Etudiant).all()


@app.get("/etudiants/{id}", response_model=schemas.Etudiant)
def obtenir_etudiant(id: int, db: Session = Depends(get_db)):
    etudiant = db.query(models.Etudiant).filter(models.Etudiant.id == id).first()
    if not etudiant:
        raise HTTPException(status_code=404, detail="Étudiant introuvable")
    return etudiant


@app.post("/etudiants", response_model=schemas.Etudiant, status_code=201)
def creer_etudiant(etudiant: schemas.EtudiantCreate, db: Session = Depends(get_db)):
    nouvel_etudiant = models.Etudiant(**etudiant.model_dump())
    db.add(nouvel_etudiant)
    db.commit()
    db.refresh(nouvel_etudiant)
    return nouvel_etudiant


@app.put("/etudiants/{id}", response_model=schemas.Etudiant)
def modifier_etudiant(id: int, donnees: schemas.EtudiantUpdate, db: Session = Depends(get_db)):
    etudiant = db.query(models.Etudiant).filter(models.Etudiant.id == id).first()
    if not etudiant:
        raise HTTPException(status_code=404, detail="Étudiant introuvable")
    for champ, valeur in donnees.model_dump().items():
        setattr(etudiant, champ, valeur)
    db.commit()
    db.refresh(etudiant)
    return etudiant


@app.delete("/etudiants/{id}")
def supprimer_etudiant(id: int, db: Session = Depends(get_db)):
    etudiant = db.query(models.Etudiant).filter(models.Etudiant.id == id).first()
    if not etudiant:
        raise HTTPException(status_code=404, detail="Étudiant introuvable")
    db.delete(etudiant)
    db.commit()
    return {"message": "Étudiant supprimé avec succès"}
