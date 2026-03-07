# PEY Consultants - Document de Requis Produit (PRD)

## Énoncé du problème original
Transformer le site web existant de PEY Consultants d'un site statique hardcodé en un système CMS dynamique permettant au personnel de PEY de mettre à jour le contenu sans connaissance technique.

## Personas utilisateurs
1. **Administrateur** : Gestion complète du site web et du portail client
2. **Employé** : Gestion des projets, messagerie, congés
3. **Client** : Consultation des projets et documents
4. **Gestionnaire de contenu** : Mise à jour du site web via CMS

---

## CMS Implémenté (100%)

### Sections CMS complétées

| Section | Route | Fonctionnalités |
|---------|-------|-----------------|
| Tableau de bord | `/cms` | Stats, navigation, aide rapide |
| Expertises/Services | `/cms/services` | CRUD, images, statut, vedette |
| Formations | `/cms/formations` | CRUD, partenaires, objectifs |
| Équipe | `/cms/team` | CRUD, photos, bio, expertise |
| Projets publics | `/cms/projects` | CRUD, images, catégories |
| Partenaires | `/cms/partners` | CRUD, logos, visibilité |
| Médiathèque | `/cms/media` | Upload, dossiers, grille/liste |
| Paramètres | `/cms/settings` | Infos, réseaux sociaux, SEO |

### Fonctionnalités de chaque section
- ✅ Création / Modification / Suppression
- ✅ Upload et sélection d'images depuis la médiathèque
- ✅ Statut Publié / Brouillon
- ✅ Option "Vedette" pour mise en avant
- ✅ Interface en français
- ✅ Validation des formulaires

### Modèles de données MongoDB
- `site_settings` - Paramètres globaux
- `cms_pages` - Contenu des pages avec sections modulaires
- `cms_services` - 6 services initialisés
- `cms_formations` - 6 formations initialisées
- `cms_team` - Collection prête (vide)
- `cms_projects` - 2 projets initialisés
- `cms_partners` - 4 partenaires initialisés
- `cms_media` - Gestion des fichiers uploadés

---

## Pages publiques mises à jour

| Page | Fichier | Source données |
|------|---------|----------------|
| Accueil | `HomePage.jsx` | CMS API |
| Services | `ServicesPage.jsx` | CMS API |
| À propos | `AboutPage.jsx` | Hardcodé (à migrer) |
| Projets | `ProjectsPage.jsx` | Hardcodé (à migrer) |
| Contact | `ContactPage.jsx` | Hardcodé (à migrer) |

---

## Backlog priorisé

### P0 - À compléter bientôt
- [ ] Migrer AboutPage.jsx vers données CMS
- [ ] Migrer ProjectsPage.jsx vers données CMS
- [ ] Migrer ContactPage.jsx vers données CMS
- [ ] Créer page publique "Équipe"

### P1 - Important
- [ ] Éditeur WYSIWYG pour le contenu riche
- [ ] Gestion des pages CMS (/cms/pages)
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

### Frontend CMS Admin
- `/app/frontend/src/lib/cmsApi.js`
- `/app/frontend/src/pages/cms/CmsDashboard.jsx`
- `/app/frontend/src/pages/cms/CmsServices.jsx`
- `/app/frontend/src/pages/cms/CmsFormations.jsx`
- `/app/frontend/src/pages/cms/CmsTeam.jsx`
- `/app/frontend/src/pages/cms/CmsProjects.jsx`
- `/app/frontend/src/pages/cms/CmsPartners.jsx`
- `/app/frontend/src/pages/cms/CmsMedia.jsx`
- `/app/frontend/src/pages/cms/CmsSettings.jsx`

### Pages publiques
- `/app/frontend/src/pages/public/HomePage.jsx`
- `/app/frontend/src/pages/public/ServicesPage.jsx`

---

## Accès et identifiants

### CMS Admin
- **URL** : `/cms`
- **Accès** : Administrateurs uniquement
- **Lien depuis** : Portail admin → "Gestion du site web"

### Identifiants de test
- **Email** : admin@peyconsultants.ca
- **Mot de passe** : Admin123!

---

## Notes techniques

### Structure des médias
```
/app/uploads/cms/
├── general/
├── services/
├── formations/
├── team/
├── projects/
└── pages/
```

### API Endpoints
- **Public** : `/api/public/*` (lecture seule)
- **Admin** : `/api/cms/*` (authentification requise)

### Statuts de contenu
- `publie` : Visible sur le site public
- `brouillon` : Masqué du site public

---

## Historique des modifications

### 2025-03-07 - CMS Complet
- Créé système CMS complet avec 8 sections
- Implémenté médiathèque avec upload
- Migré HomePage et ServicesPage vers CMS
- Ajouté gestion des images dans tous les formulaires

### 2025-03-06 - Mise à jour contenu
- Mis à jour le contenu du site avec document PEY
- Créé structure backend CMS de base
