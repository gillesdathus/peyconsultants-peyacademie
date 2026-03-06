# Guide de Déploiement - PEY Consultants (Plesk)

Ce guide détaille le déploiement de l'application PEY Consultants sur un serveur avec Plesk.

## Table des matières

1. [Prérequis](#prérequis)
2. [Installation Docker](#installation-docker)
3. [Configuration](#configuration)
4. [Déploiement](#déploiement)
5. [Configuration Plesk](#configuration-plesk)
6. [Sauvegardes](#sauvegardes)
7. [Maintenance](#maintenance)

---

## Prérequis

### Serveur
- Ubuntu 22.04 LTS avec Plesk
- Minimum 2 Go RAM
- 20 Go espace disque
- Docker et Docker Compose installés

### Domaine
- Domaine configuré dans Plesk (peyconsultants.ca)
- Certificat SSL géré par Plesk

---

## Installation Docker

Si Docker n'est pas installé:

```bash
# Connexion SSH
ssh root@IP_DU_VPS

# Installer Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# Vérifier
docker --version
docker compose version
```

---

## Configuration

### 1. Créer le dossier du projet

```bash
cd /var/www/vhosts/peyconsultants.ca
mkdir app && cd app
```

### 2. Transférer les fichiers

Uploadez tous les fichiers du projet dans ce dossier.

### 3. Configurer l'environnement

```bash
cp .env.example .env
nano .env
```

### 4. Variables d'environnement

```env
# MongoDB (pré-configuré)
MONGO_ROOT_USER=peyadmin
MONGO_ROOT_PASSWORD=Pey2025!_!
MONGO_APP_USER=peyuser
MONGO_APP_PASSWORD=Pey202!_!
MONGO_DB_NAME=pey_consultants

# Backend
JWT_SECRET=<GÉNÉRER AVEC: openssl rand -hex 32>
CORS_ORIGINS=https://peyconsultants.ca,https://www.peyconsultants.ca
LOG_LEVEL=info

# Email (Resend)
RESEND_API_KEY=re_Sdw1eLDm_F8Ufw3nB6PHsZZSbdZTuQeC2
SENDER_EMAIL=onboarding@resend.dev

# URL publique
PUBLIC_URL=https://peyconsultants.ca
```

---

## Déploiement

### 1. Build et démarrage

```bash
cd /var/www/vhosts/peyconsultants.ca/app

# Build des images
docker compose build

# Démarrer les services
docker compose up -d

# Vérifier les logs
docker compose logs -f
```

### 2. Vérifier l'état

```bash
# État des conteneurs
docker compose ps

# Test de l'API (port 8080)
curl http://localhost:8080/api/health
```

Réponse attendue:
```json
{"status": "ok", "timestamp": "2026-02-15T..."}
```

---

## Configuration Plesk

### 1. Accéder à Plesk

Connectez-vous au panneau Plesk pour le domaine peyconsultants.ca.

### 2. Configurer le Proxy

Dans Plesk, allez dans:
**Websites & Domains → peyconsultants.ca → Apache & nginx Settings**

Ou utilisez **Docker Proxy** si disponible.

### 3. Configuration Nginx (Additional directives)

Ajoutez dans la section "Additional nginx directives":

```nginx
location / {
    proxy_pass http://127.0.0.1:8080;
    proxy_http_version 1.1;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_connect_timeout 60s;
    proxy_send_timeout 60s;
    proxy_read_timeout 60s;
    client_max_body_size 100M;
}
```

### 4. SSL (Plesk)

- Dans Plesk: **SSL/TLS Certificates**
- Utilisez **Let's Encrypt** pour obtenir un certificat gratuit
- Activez **Redirect HTTP to HTTPS**

---

## Architecture avec Plesk

```
┌─────────────────────────────────────────────────────────────┐
│                        Internet                             │
│                    (HTTPS - Port 443)                       │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Plesk / Nginx                            │
│              (SSL Termination + Domain)                     │
│                    peyconsultants.ca                        │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼ (Port 8080)
┌─────────────────────────────────────────────────────────────┐
│                 Docker Compose Stack                        │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │
│  │   Nginx     │  │   Backend   │  │  Frontend   │        │
│  │  (Router)   │──│  (FastAPI)  │  │   (React)   │        │
│  └─────────────┘  └──────┬──────┘  └─────────────┘        │
│                          │                                  │
│                   ┌──────▼──────┐                          │
│                   │   MongoDB   │                          │
│                   └─────────────┘                          │
└─────────────────────────────────────────────────────────────┘
```

---

## Sauvegardes

### Configuration automatique

```bash
# Créer le dossier de sauvegardes
mkdir -p /backups/pey-consultants

# Rendre le script exécutable
chmod +x scripts/backup.sh

# Ajouter au cron (quotidien à 2h)
crontab -e
# Ajouter:
0 2 * * * cd /var/www/vhosts/peyconsultants.ca/app && ./scripts/backup.sh
```

### Sauvegarde manuelle

```bash
cd /var/www/vhosts/peyconsultants.ca/app
./scripts/backup.sh
```

---

## Maintenance

### Commandes utiles

```bash
# Voir les logs
docker compose logs -f backend

# Redémarrer un service
docker compose restart backend

# Arrêter l'application
docker compose down

# Redémarrer l'application
docker compose up -d
```

### Mise à jour

```bash
cd /var/www/vhosts/peyconsultants.ca/app

# Sauvegarder
./scripts/backup.sh

# Mettre à jour
git pull  # ou transférer les nouveaux fichiers

# Rebuild
docker compose build
docker compose up -d
```

---

## Dépannage

### L'application ne répond pas

```bash
# Vérifier Docker
docker compose ps
docker compose logs

# Vérifier le port 8080
curl http://localhost:8080/api/health
```

### Erreur 502 dans Plesk

1. Vérifier que Docker est démarré: `docker compose ps`
2. Vérifier les logs: `docker compose logs nginx`
3. Vérifier le proxy Plesk

### Problème de certificat SSL

- Géré par Plesk
- Aller dans SSL/TLS Certificates dans Plesk
- Renouveler avec Let's Encrypt si expiré

---

## Identifiants

### Application
- **Admin:** admin@peyconsultants.ca / Admin123!

### MongoDB
- **Root:** peyadmin / Pey2025!_!
- **App:** peyuser / Pey202!_!

---

*Développé par [DG Solutions](https://www.dgsolutionscanada.com)*
