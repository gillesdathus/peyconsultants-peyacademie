# PEY Consultants - Application Web

## Contenu de l'Exportation

Cette archive contient l'application web complète pour **PEY Consultants Inc.**

### Structure des Dossiers

```
pey-consultants/
├── backend/           # API FastAPI (Python)
├── frontend/          # Application React
├── nginx/             # Configuration reverse proxy
├── scripts/           # Scripts de déploiement
├── docs/              # Documentation
│   ├── DOCUMENTATION_TECHNIQUE.html
│   ├── MANUEL_UTILISATEUR.html
│   └── PLAN_DU_SITE.html
├── docker-compose.yml # Orchestration Docker
├── .env.example       # Template variables d'environnement
├── DEPLOYMENT.md      # Guide de déploiement
└── README.md          # Ce fichier
```

### Documentation Incluse

1. **DOCUMENTATION_TECHNIQUE.html** - Documentation technique complète
   - Architecture système
   - Installation et configuration
   - API endpoints
   - Base de données
   - Maintenance

2. **MANUEL_UTILISATEUR.html** - Guide utilisateur (format PDF-ready)
   - Connexion au portail
   - Gestion des clients
   - Gestion des projets
   - Upload et gestion de fichiers
   - Messagerie
   - Administration

3. **PLAN_DU_SITE.html** - Structure de l'application
   - Pages publiques
   - Pages du portail client
   - Points d'accès API

### Déploiement Rapide

```bash
# 1. Configurer l'environnement
cp .env.example .env
nano .env  # Remplir les variables

# 2. Démarrer l'application
docker compose up -d

# 3. Vérifier
curl http://localhost/api/health
```

### Identifiants de Test

- **Email:** admin@peyconsultants.ca
- **Mot de passe:** Admin123!

### Support

Pour toute question technique, consultez:
- La documentation technique incluse
- Le guide de déploiement (DEPLOYMENT.md)

---

**Développé par [DG Solutions](https://www.dgsolutionscanada.com)**

© 2026 PEY Consultants Inc. Tous droits réservés.
