# PEY Consultants — Plateforme Web

Site corporatif, portail client et plateforme de formation (PEY aCADemie).

## Architecture

```
nginx (reverse proxy)
├── frontend (React → build statique via Nginx)
├── backend  (FastAPI + Gunicorn)
└── mongodb  (base de donnees)
```

- **Frontend** : React, Tailwind CSS, Shadcn UI, Recharts
- **Backend** : FastAPI, Motor (MongoDB async), Pydantic, JWT, ReportLab (PDF)
- **Base de donnees** : MongoDB 7
- **Emails** : Resend
- **Paiements** : Stripe

---

## Premier deploiement (VPS)

### Prerequis

- VPS Ubuntu 22.04+ avec minimum 2 Go RAM
- Docker et Docker Compose installes
- Nom de domaine pointe vers l'IP du VPS

### Etapes

```bash
# 1. Cloner le repo
git clone https://github.com/votre-org/pey-consultants.git
cd pey-consultants

# 2. Configurer les variables d'environnement
cp .env.example .env
nano .env   # Modifier toutes les valeurs

# 3. Lancer les services
docker compose -f docker-compose.prod.yml up -d

# 4. Verifier que tout tourne
docker compose -f docker-compose.prod.yml ps

# 5. Creer le compte administrateur (premiere fois seulement)
docker compose -f docker-compose.prod.yml exec backend python3 -c "
from server import hash_password
print(hash_password('VotreMotDePasse'))
"
# Puis inserer dans MongoDB via mongosh
```

### Configurer SSL (Let's Encrypt)

```bash
# Installer certbot
apt install certbot python3-certbot-nginx

# Obtenir le certificat
certbot --nginx -d peyconsultants.ca -d www.peyconsultants.ca
```

---

## Mise a jour (deploiement continu)

### La commande magique

```bash
./deploy.sh
```

C'est tout. Ce script :
1. Pull le dernier code depuis Git
2. Reconstruit **seulement** le backend et le frontend
3. Recharge Nginx
4. Verifie la sante des services

**La base de donnees et les fichiers uploades ne sont JAMAIS touches.**

### Mise a jour manuelle (si necessaire)

```bash
# Pull le code
git pull origin main

# Rebuild seulement backend + frontend (PAS MongoDB)
docker compose -f docker-compose.prod.yml up -d --build --no-deps backend frontend

# Recharger nginx (si config modifiee)
docker compose -f docker-compose.prod.yml exec nginx nginx -s reload
```

### Quand faut-il toucher aux fichiers de config ?

| Situation | Action |
|---|---|
| Mise a jour du code | `./deploy.sh` — rien d'autre |
| Nouvelle variable d'environnement | Ajouter dans `.env` puis `docker compose restart backend` |
| Nouveau service (ex: Redis) | Modifier `docker-compose.prod.yml` puis `docker compose up -d` |
| Changement config Nginx | Modifier `nginx/default.conf` puis `docker compose exec nginx nginx -s reload` |

---

## Sauvegarde

### Automatique (recommande)

```bash
# Ajouter au crontab (sauvegarde quotidienne a 2h du matin)
crontab -e
# Ajouter cette ligne :
0 2 * * * cd /chemin/vers/pey-consultants && ./scripts/backup.sh >> /var/log/pey-backup.log 2>&1
```

### Manuelle

```bash
./scripts/backup.sh
```

Les sauvegardes incluent : MongoDB, fichiers uploades, configuration. Retention : 30 jours.

### Restauration

```bash
# Restaurer MongoDB depuis un backup
tar -xzf /backups/pey-consultants/pey_backup_XXXXXXXX.tar.gz
docker exec -i pey-mongodb mongorestore --drop \
  --username $MONGO_ROOT_USER --password $MONGO_ROOT_PASSWORD \
  --authenticationDatabase admin \
  /backup/mongodb/
```

---

## Structure du projet

```
pey-consultants/
├── backend/
│   ├── models/              # Modeles Pydantic
│   ├── routers/             # Routes API (academy, cms, auth)
│   ├── utils/               # Utilitaires (notifications, etc.)
│   ├── scripts/             # Scripts (seed academy, etc.)
│   ├── server.py            # Point d'entree FastAPI
│   ├── requirements.prod.txt
│   ├── Dockerfile.prod
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/      # Composants reutilisables (UI, CMS, shared)
│   │   ├── pages/           # Pages (academy, admin, auth, portal, public)
│   │   ├── context/         # AuthContext
│   │   └── lib/             # API clients, utils
│   ├── public/              # Assets statiques (logo, favicon)
│   ├── Dockerfile.prod
│   ├── nginx.conf
│   └── .env.example
├── nginx/
│   └── default.conf         # Config reverse proxy
├── scripts/
│   ├── init-mongo.js        # Initialisation MongoDB
│   └── backup.sh            # Script de sauvegarde
├── uploads/                  # Fichiers uploades (volume Docker)
├── docker-compose.prod.yml   # Production
├── deploy.sh                 # Script de mise a jour
├── .env.example              # Template variables
├── .gitignore
└── README.md
```

---

## Variables d'environnement

| Variable | Description | Ou la trouver |
|---|---|---|
| `MONGO_ROOT_USER` | Utilisateur admin MongoDB | Vous choisissez |
| `MONGO_ROOT_PASSWORD` | Mot de passe admin MongoDB | Vous choisissez (fort!) |
| `MONGO_DB_NAME` | Nom de la base de donnees | `pey_consultants` |
| `JWT_SECRET` | Cle secrete pour les tokens | `openssl rand -hex 32` |
| `CORS_ORIGINS` | Domaines autorises | `https://peyconsultants.ca` |
| `PUBLIC_URL` | URL publique du site | `https://peyconsultants.ca` |
| `RESEND_API_KEY` | Cle API Resend (emails) | https://resend.com/api-keys |
| `SENDER_EMAIL` | Email d'envoi | Domaine verifie dans Resend |
| `STRIPE_API_KEY` | Cle API Stripe (paiements) | https://dashboard.stripe.com/apikeys |

---

## Commandes utiles

```bash
# Voir les logs en temps reel
docker compose -f docker-compose.prod.yml logs -f backend

# Acceder au shell MongoDB
docker exec -it pey-mongodb mongosh -u $MONGO_ROOT_USER -p $MONGO_ROOT_PASSWORD

# Redemarrer un service specifique
docker compose -f docker-compose.prod.yml restart backend

# Voir l'utilisation des ressources
docker stats

# Nettoyer les anciennes images Docker (liberer de l'espace)
docker system prune -f
```

---

## Support

Developpe et maintenu par **DG Solutions**.
