# Gestion des étudiants — FastAPI + PostgreSQL + SQLAlchemy + Alembic

Projet du sprint "Gestion des migrations avec Alembic".

## Structure

```
gestion_etudiants/
├── alembic/
│   ├── versions/
│   │   ├── 0c2257f70815_creation_table_etudiants.py   # 1ère migration : création de la table etudiants
│   │   └── 289ecade9612_ajout_colonne_telephone.py    # 2e migration : ajout de la colonne telephone
│   ├── env.py            # configuration Alembic (connexion + modèles du projet)
│   └── script.py.mako
├── alembic.ini            # configuration générale d'Alembic
├── main.py                 # point d'entrée FastAPI, déclaration des routes
├── database.py              # connexion PostgreSQL (Engine, SessionLocal, Base)
├── models.py                 # modèle SQLAlchemy (table etudiants, avec telephone)
├── schemas.py                 # schémas Pydantic (validation entrées/sorties API)
├── requirements.txt
└── .env.example
```

## Installation

1. Créer un environnement virtuel et installer les dépendances :

   ```bash
   python -m venv venv
   source venv/bin/activate   # sous Windows : venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Créer la base de données dans PostgreSQL (via pgAdmin ou psql) :

   ```sql
   CREATE DATABASE gestion_etudiants;
   ```

3. Configurer la connexion : copier `.env.example` en `.env` et adapter
   l'utilisateur, le mot de passe, l'hôte, le port et le nom de la base
   à votre installation (variable `DATABASE_URL`).

4. Appliquer les migrations Alembic pour créer/mettre à jour la structure
   de la base (table `etudiants` avec toutes ses colonnes, y compris
   `telephone`) :

   ```bash
   alembic upgrade head
   ```

   Alembic crée automatiquement, en plus de `etudiants`, une table
   technique `alembic_version` qui mémorise la dernière migration
   appliquée.

5. Lancer l'API :

   ```bash
   uvicorn main:app --reload
   ```

6. Ouvrir Swagger pour tester les routes : http://127.0.0.1:8000/docs

## Cycle des migrations (rappel)

```
Modification du modèle SQLAlchemy (models.py)
            │
            ▼
alembic revision --autogenerate -m "message"
            │
            ▼
alembic upgrade head
            │
            ▼
Mise à jour de PostgreSQL (sans perte des données existantes)
```

Pour créer une nouvelle migration après une future modification du
modèle :

```bash
alembic revision --autogenerate -m "description du changement"
alembic upgrade head
```

## Routes disponibles

| Méthode | Route             | Description                       |
|---------|-------------------|------------------------------------|
| GET     | /                 | Message d'accueil                 |
| GET     | /etudiants        | Liste tous les étudiants          |
| GET     | /etudiants/{id}   | Récupère un étudiant par son id   |
| POST    | /etudiants        | Crée un nouvel étudiant           |
| PUT     | /etudiants/{id}   | Modifie un étudiant existant      |
| DELETE  | /etudiants/{id}   | Supprime un étudiant              |
