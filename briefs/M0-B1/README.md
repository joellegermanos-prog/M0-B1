# FASTIA — API DE CLASSIFICATION DE CRITICITE (MAINTENANCE PREDICTIVE)

> Repo de départ à cloner pour le brief M0-B1 (FastIA — intégration d'un modèle
> scikit-learn pré-entraîné dans une API REST).

## 🎯 Ce que tu trouves dans ce repo

```
squelette/
├── app/
│   ├── __init__.py
│   ├── main.py             ← FastAPI : /health (✅ fonctionnel) + /predict 
│   └── schemas.py          ← Pydantic : MachineInput, PredictionResponse
├── data/
│   ├── generate_dataset.py ← script de régénération du dataset (déjà exécuté)
│   └── maintenance_data.csv ← dataset synthétique 6 500 lignes
├── logs/
│   ├── api.log             ← Logs créés par Loguru
├── model/
│   ├── train_baseline.py   ← script d'entraînement (déjà exécuté)
│   └── model.joblib        ← modèle pré-entraîné, ~6.6 Mo (à charger au démarrage)
├── tests/
│   ├── __init__.py
│   └── test_health.py      ← test pytest fonctionnel au clone (health ✅)
│   └── test_predict.py     ← test pytest fonctionnel au clone (predict ✅)
├── Dockerfile              ← 
├── requirements.txt        ← dépendances figées
├── .gitignore
└README.md                  ← (ce fichier)


# 1. PROCÉDURE D'INSTALLATION
# L'installation utilise l'outil ultra-rapide uv pour garantir un environnement Python isolé et #reproductible.

# Clonage du code source
git clone https://github.com/Formation-SIMPLON-IA/ia-atos-parcours.git

# Positionnement dans le dossier du projet
cd ia-atos-parcours/briefs/M0-B1/squelette

# Création et activation de l'environnement virtuel avec uv
uv venv

# Installation des dépendances requises
uv pip install -r requirements.txt

#2. LANCEMENT LOCAL

#Entraîner et générer l'artefact du modèle :
.venv/Scripts/python.exe model/train_baseline.py

#Démarrer le serveur web (Uvicorn)
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload

#L'API est désormais opérationnelle. Vous pouvez interagir avec elle via :

# Statut de santé (Healthcheck) : http://127.0.0.1:8000/health
 
# Documentation interactive Swagger UI : http://127.0.0.1:8000/docs
 
 
# 3. LANCEMENT AVEC DOCKER

# Construire l'image Docker
docker build -t fastia-maintenance:latest .

# Lancer le conteneur
docker run -d -p 8000:8000 --name api-maintenance fastia-maintenance:latest

# 4. EXECUTION DES TESTS

# Une suite de tests unitaires automatisés permet de valider la non-régression du code et la #conformité des réponses JSON fournies par les routes /health et /predict.

# Exécutez la commande suivante pour lancer la validation en local:
.\.venv\Scripts\python.exe -m pytest
 
# Depuis le conteneur Docker actif :
docker exec -it api-maintenance pytest
