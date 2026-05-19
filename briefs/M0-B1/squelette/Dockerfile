.venv/
__pycache__/
*.pyc
logs/
.pytest_cache/
.git/


# 1. Image de base officielle Python légère
FROM python:3.11-slim

# 2. Définir le dossier de travail dans le conteneur
WORKDIR /code

# 3. Empêcher Python d'écrire des fichiers .pycache et forcer le log en temps réel
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 4. Copier d'abord uniquement le fichier des dépendances (optimise le cache Docker)
COPY requirements.txt /code/requirements.txt

# 5. Installer les dépendances
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# 6. Copier le reste du code de l'application et le modèle
COPY ./app /code/app
COPY ./model /code/model

# 7. Créer le dossier pour les logs à l'intérieur du conteneur
RUN mkdir -p /code/logs

# 8. Exposer le port 8000
EXPOSE 8000

# 9. Commande de démarrage (Attention : sur 0.0.0.0 pour être accessible de l'extérieur)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

# Dockerfile — service de criticité maintenance prédictive (M0-B1)
#
# 🎯 À COMPLÉTER PAR L'APPRENANT.
#
# Indices d'implémentation (cf. mini-cours `02_Docker_essentiel.md`) :
#
#   1. Image de base : python:3.11-slim (légère, suffisante pour scikit-learn)
#
#   2. WORKDIR : choisir un répertoire de travail (/app par exemple)
#
#   3. Installer les dépendances système si nécessaire (rare pour ce projet)
#
#   4. COPIER `requirements.txt` puis lancer `pip install --no-cache-dir -r requirements.txt`
#      → astuce : copier le requirements AVANT le code source pour profiter du
#      cache Docker (les couches de l'image ne sont reconstruites que si le fichier change).
#
#   5. COPIER le code applicatif : `app/`, `model/`, et la donnée si nécessaire.
#
#   6. EXPOSE 8000 (port que uvicorn écoutera).
#
#   7. CMD ou ENTRYPOINT : démarrer uvicorn en production
#      → uvicorn app.main:app --host 0.0.0.0 --port 8000
#      → ne PAS utiliser --reload en image de production.
#
# Bonus (Critères de performance § 6) :
#   - Utilisateur non-root (USER non-root après mkdir + chown)
#   - HEALTHCHECK qui interroge /health
#   - Multi-stage build pour réduire la taille finale
#
# Commande type pour build et lancer une fois ce fichier complété :
#   docker build -t fastia-maintenance:dev .
#   docker run --rm -p 8000:8000 fastia-maintenance:dev
#   curl http://localhost:8000/health