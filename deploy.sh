#!/bin/bash
# ===========================================
# PEY Consultants - Script de deploiement
# ===========================================
# Usage: ./deploy.sh
#
# Met a jour le backend et le frontend
# SANS toucher a MongoDB ni aux fichiers uploades
# ===========================================

set -e

COMPOSE_FILE="docker-compose.prod.yml"
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

log() { echo -e "${GREEN}[DEPLOY]${NC} $(date '+%H:%M:%S') $1"; }
warn() { echo -e "${YELLOW}[WARN]${NC} $(date '+%H:%M:%S') $1"; }
err() { echo -e "${RED}[ERREUR]${NC} $(date '+%H:%M:%S') $1"; }

# Verifications
if [ ! -f "$COMPOSE_FILE" ]; then
    err "Lancez ce script depuis la racine du projet"
    exit 1
fi

if [ ! -f ".env" ]; then
    err "Fichier .env manquant. cp .env.example .env"
    exit 1
fi

echo ""
echo "========================================="
echo "  PEY Consultants — Mise a jour"
echo "========================================="
echo ""

# 1. Pull le code
log "Telechargement des derniers changements..."
git pull origin main 2>&1 | tail -3

# 2. Rebuild backend + frontend (PAS MongoDB)
log "Reconstruction du backend et frontend..."
docker compose -f $COMPOSE_FILE up -d --build --no-deps backend frontend 2>&1 | tail -5

# 3. Recharger nginx
log "Rechargement de nginx..."
docker compose -f $COMPOSE_FILE exec -T nginx nginx -s reload 2>/dev/null || \
  docker compose -f $COMPOSE_FILE restart nginx 2>&1 | tail -1

# 4. Attendre le demarrage
log "Attente du demarrage..."
sleep 5

# 5. Verification
echo ""
echo "========================================="
log "Statut des services :"
docker compose -f $COMPOSE_FILE ps --format "table {{.Name}}\t{{.Status}}\t{{.Ports}}" 2>/dev/null || \
  docker compose -f $COMPOSE_FILE ps
echo "========================================="
echo ""
log "Mise a jour terminee!"
log "Verifiez le site : $(grep PUBLIC_URL .env | cut -d= -f2)"
echo ""
