# PEY Consultants - Document de Requis Produit (PRD)

## Énoncé du problème original
Transformer le site web existant de PEY Consultants d'un site statique hardcodé en un système CMS dynamique permettant au personnel de PEY de mettre à jour le contenu sans connaissance technique.

## Personas utilisateurs
1. **Administrateur** : Gestion complète du site web et du portail client
2. **Employé** : Gestion des projets, messagerie, congés
3. **Client** : Consultation des projets et documents
4. **Gestionnaire de contenu (nouveau)** : Mise à jour du site web via CMS

## Architecture CMS implémentée

### Modèles de données CMS (MongoDB)
- `site_settings` - Paramètres globaux du site
- `cms_pages` - Contenu des pages avec sections modulaires
- `cms_services` - Services/Expertises CRUD
- `cms_formations` - Formations CRUD  
- `cms_team` - Membres de l'équipe CRUD
- `cms_projects` - Projets publics CRUD (séparé du portail client)
- `cms_partners` - Partenaires CRUD
- `cms_media` - Gestion des médias

### Endpoints API CMS
**Publics (/api/public/*)**
- GET /api/public/settings
- GET /api/public/pages/{slug}
- GET /api/public/services
- GET /api/public/formations
- GET /api/public/team
- GET /api/public/projects
- GET /api/public/partners

**Admin (/api/cms/*) - Auth requise**
- CRUD complet pour toutes les collections
- Upload de médias
- Réordonnancement (services, formations, équipe)

### Frontend CMS Admin
- `/cms` - Tableau de bord CMS avec statistiques
- `/cms/services` - Gestion des expertises

---

## Travail accompli dans cette session

### Phase 1 : Backend CMS (100% complété)
- ✅ Créé `/app/backend/models/cms_models.py` - Modèles Pydantic
- ✅ Créé `/app/backend/routers/cms_router.py` - API endpoints CMS
- ✅ Script d'initialisation du contenu PEY
- ✅ Intégration avec server.py

### Phase 2 : Dashboard Admin CMS (partiellement complété)
- ✅ Créé `/app/frontend/src/pages/cms/CmsDashboard.jsx`
- ✅ Créé `/app/frontend/src/pages/cms/CmsServices.jsx`
- ✅ API client `/app/frontend/src/lib/cmsApi.js`
- ✅ Routes CMS ajoutées dans App.js
- ✅ Lien vers CMS depuis le portail admin

### Phase 3 : Frontend dynamique (partiellement complété)
- ✅ HomePage.jsx - Consomme les données CMS
- ✅ ServicesPage.jsx - Consomme les données CMS

### Contenu migré depuis le document PEY
- ✅ 6 services/expertises
- ✅ 6 formations
- ✅ 2 projets publics
- ✅ 4 partenaires
- ✅ Contenu des pages (accueil, à propos, services, contact, projets)

---

## Backlog priorisé

### P0 - En cours
- [ ] Compléter CMS Formations (/cms/formations)
- [ ] Compléter CMS Équipe (/cms/team)
- [ ] Compléter CMS Projets (/cms/projects)
- [ ] Compléter CMS Paramètres (/cms/settings)
- [ ] Compléter CMS Médias (/cms/media)
- [ ] Migrer AboutPage.jsx vers données CMS
- [ ] Migrer ProjectsPage.jsx vers données CMS
- [ ] Migrer ContactPage.jsx vers données CMS

### P1 - Important
- [ ] Éditeur WYSIWYG pour le contenu riche
- [ ] Drag-and-drop pour réordonner les sections
- [ ] Prévisualisation des modifications
- [ ] Système brouillon/publié avec workflow

### P2 - Futur
- [ ] SEO avancé par page
- [ ] Historique des modifications
- [ ] Multi-langues (i18n)
- [ ] Cache des contenus publics

---

## Fichiers clés

### Backend CMS
- `/app/backend/models/cms_models.py`
- `/app/backend/routers/cms_router.py`
- `/app/backend/scripts/init_cms_content.py`

### Frontend CMS
- `/app/frontend/src/lib/cmsApi.js`
- `/app/frontend/src/pages/cms/CmsDashboard.jsx`
- `/app/frontend/src/pages/cms/CmsServices.jsx`

### Pages publiques mises à jour
- `/app/frontend/src/pages/public/HomePage.jsx`
- `/app/frontend/src/pages/public/ServicesPage.jsx`

---

## Identifiants de test
- Email : admin@peyconsultants.ca
- Mot de passe : Admin123!
- Accès CMS : /cms (admin uniquement)

---

## Notes techniques
- Le contenu des pages est stocké en sections modulaires (hero, cards, quote, etc.)
- Les services, formations, équipe supportent le statut "brouillon/publié"
- L'upload de médias est stocké dans /app/uploads/cms/
- Les slugs sont générés automatiquement à partir des titres
