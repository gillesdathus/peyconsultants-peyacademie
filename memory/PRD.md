# PEY Consultants - Product Requirements Document

## 📋 Aperçu du Projet

**Nom:** PEY Consultants - Portail Client  
**Langue:** Français canadien (fr-CA)  
**Stack technique:** React + FastAPI + MongoDB  
**Statut:** ✅ Production Ready  
**Dernière mise à jour:** 13 février 2026

---

## 🎯 Description

Application web complète pour PEY Consultants, consortium d'ingénieurs spécialisé en hydrologie et hydraulique urbaine :
1. **Site public** - Vitrine professionnelle avec contenu réel de peyconsultants.ca
2. **Portail client sécurisé** - Gestion complète de projets, fichiers et communication

---

## ✅ Fonctionnalités Complètes

### Site Public
- [x] Page Accueil - "Construisons un avenir durable"
- [x] Page À propos - Mission, valeurs, histoire depuis 2020
- [x] Page Services - 6 domaines d'expertise
- [x] Page Projets - Réalisations (Rosemont, Dollard-des-Ormeaux)
- [x] Page Contact - Formulaire fonctionnel avec sauvegarde DB
- [x] Navigation responsive avec header sombre
- [x] Footer avec liens et contacts

### Portail Client - Phase 1
- [x] Authentification JWT avec 3 rôles (Admin, Employé, Client)
- [x] Tableau de bord avec statistiques
- [x] Gestion des clients (CRUD complet)
- [x] Gestion des projets (CRUD complet)
- [x] Upload de fichiers (drag & drop)
- [x] Documents requis par projet
- [x] Notifications in-app
- [x] Recherche globale
- [x] Journal d'audit

### Portail Client - Phase 2/3
- [x] **Page Profil Client** - Vue complète avec onglets
- [x] **Messagerie interne** - Communication Client ↔ Staff
- [x] **Workflow d'approbation** - Approuver/Refuser/Corrections
- [x] **Commentaires fichiers** - Discussion par fichier
- [x] **Archivage** - Projets et fichiers avec restauration
- [x] **Export ZIP** - Téléchargement des projets complets
- [x] **Gestion utilisateurs** - Admin uniquement

### UI/UX - Identité Visuelle PEY
- [x] Couleurs officielles (#FFD537, #F9B438, #1D1D1B)
- [x] Sidebar sombre avec états actifs dorés
- [x] Boutons gradient doré
- [x] Cards élevées avec ombres douces
- [x] Logo et favicon PEY officiels

---

## 🏗️ Architecture

```
/app/
├── backend/
│   └── server.py          # FastAPI (2200+ lignes)
├── frontend/
│   ├── public/
│   │   ├── favicon.png    # Icône PEY
│   │   └── logo-pey.png   # Logo PEY complet
│   └── src/
│       ├── components/    # UI components
│       ├── pages/
│       │   ├── public/    # Site public (5 pages)
│       │   ├── portal/    # Portail (12+ pages)
│       │   └── auth/      # Login/Register
│       └── lib/
│           └── api.js     # Appels API centralisés
└── memory/
    └── PRD.md
```

---

## 📊 Base de Données (MongoDB)

### Collections
| Collection | Description |
|------------|-------------|
| users | Utilisateurs avec rôles |
| clients | Entreprises clientes |
| projets | Projets avec statuts |
| fichiers | Métadonnées fichiers |
| documents_requis | Documents demandés |
| messages | Messagerie interne |
| file_comments | Commentaires fichiers |
| file_approvals | Décisions d'approbation |
| notifications | Notifications in-app |
| evenements_fichier | Journal d'audit |
| contacts | Demandes du formulaire public |

---

## 🔐 Rôles et Permissions

| Rôle | Accès |
|------|-------|
| **Administrateur** | Accès complet + gestion utilisateurs |
| **Employé** | Gestion clients/projets, approbations |
| **Client** | Ses projets uniquement, messagerie |

---

## 🧪 Identifiants de Test

```
Admin:
  Email: admin@peyconsultants.ca
  Mot de passe: Admin123!
```

---

## ⚠️ Limitations Connues

1. **Stockage fichiers** - Local (pas S3) - Nécessite config pour production
2. **Email Resend** - ✅ Configuré et fonctionnel (utilise onboarding@resend.dev en dev)

---

## 🚀 Déploiement Production (VPS GoDaddy)

### ✅ Fichiers de déploiement créés
- `docker-compose.yml` - Stack complète (MongoDB, Backend, Frontend, Nginx)
- `backend/Dockerfile.prod` - Image Docker optimisée pour FastAPI/Gunicorn
- `frontend/Dockerfile.prod` - Multi-stage build React
- `nginx/default.conf` - Reverse proxy avec SSL, rate limiting, headers sécurité
- `scripts/init-mongo.js` - Initialisation MongoDB avec utilisateur app
- `scripts/backup.sh` - Sauvegarde automatisée MongoDB + fichiers
- `.env.example` - Template des variables d'environnement
- `DEPLOYMENT.md` - Guide complet étape par étape

### Commandes de déploiement
```bash
# 1. Configurer
cp .env.example .env && nano .env

# 2. Déployer
docker compose build && docker compose up -d

# 3. Vérifier
docker compose ps && curl http://localhost/api/health
```

### Checklist pré-production
- [x] Docker Compose configuré
- [x] Nginx reverse proxy avec SSL
- [x] Rate limiting API (10 req/s, login 5/min)
- [x] Script de sauvegarde automatisé
- [x] Guide de déploiement complet
- [ ] Ajouter clé Resend pour emails (optionnel)
- [ ] Obtenir certificat SSL Let's Encrypt

---

## 📝 Contenu du Site (Source: peyconsultants.ca)

### Services
1. Gestion des eaux
2. Gestion des actifs
3. Conception d'infrastructures
4. Aménagement paysager
5. Normes et règlements
6. Gestion de projet

### Valeurs
- Durabilité
- Expertise technique
- Collaboration

### Partenaires
- Ville de Dollard-des-Ormeaux
- Espace pour la vie
- Polytechnique Montréal
- Arrondissement Rosemont-La-Petite-Patrie

---

## 📅 Historique

**15 février 2026**
- Configuration déploiement production complète
- Docker Compose (MongoDB, Backend, Frontend, Nginx)
- Nginx reverse proxy avec SSL et rate limiting
- Scripts backup et initialisation MongoDB
- Guide DEPLOYMENT.md complet

**13 février 2026**
- Validation complète du portail admin
- Tous les tests passent
- Application prête pour production

**6 février 2026**
- Intégration contenu réel peyconsultants.ca
- Mise à jour UI avec branding officiel
- Logo et favicon intégrés

**5 février 2026**
- Implémentation Phase 2/3 complète
- Messagerie, approbations, archivage
