# ---------------------------------------------------------
# 1) Base image légère
# ---------------------------------------------------------
FROM python:3.11-slim

# ---------------------------------------------------------
# 2) Working directory
# ---------------------------------------------------------
WORKDIR /app

# ---------------------------------------------------------
# 3) System dependencies
# ---------------------------------------------------------
# Installer uniquement ce qui est nécessaire et nettoyer après
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    poppler-utils \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/* /tmp/* /var/tmp/*

# ---------------------------------------------------------
# 4) Copy requirements and install dependencies
# ---------------------------------------------------------
COPY requirements.txt .

# Installer les packages Python sans mettre à jour pip
RUN pip install --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt


# ---------------------------------------------------------
# 5) Copier le reste du projet
# ---------------------------------------------------------
COPY . .

# Copier et rendre exécutable l'entrypoint
COPY docker-entrypoint.sh /app/docker-entrypoint.sh
RUN chmod +x /app/docker-entrypoint.sh

# ---------------------------------------------------------
# 6) Variables d'environnement
# ---------------------------------------------------------
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app:$PYTHONPATH
ENV NGROK_AUTH_TOKEN="35gpR6MZ03JyYk3SlgGxM7oU46b_6zYZXCRqtnVk8p8UTZMtT"

# ---------------------------------------------------------
# 7) Run indexation
# ---------------------------------------------------------
RUN python run_indexation.py

# ---------------------------------------------------------
# 8) Exposer le port Streamlit
# ---------------------------------------------------------
EXPOSE 8501

# ---------------------------------------------------------
# 9) Entrypoint
# ---------------------------------------------------------
ENTRYPOINT ["/app/docker-entrypoint.sh"]
