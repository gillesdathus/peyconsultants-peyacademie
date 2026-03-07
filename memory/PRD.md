# PEY Consultants - PRD (Product Requirements Document)

## Énoncé du problème
Moderniser le site web corporatif de PEY Consultants en remplaçant le contenu statique par un CMS dynamique, permettant au personnel non technique de gérer le contenu du site via un tableau de bord d'administration.

## Personas
- **Admin PEY**: Personnel non technique qui gère le contenu du site web
- **Client PEY**: Clients existants qui accèdent au portail client
- **Visiteur public**: Prospects et visiteurs du site public

## Architecture technique
- **Frontend**: React, React Router, Tailwind CSS, Shadcn UI
- **Backend**: FastAPI, MongoDB (motor), Pydantic, JWT
- **CMS**: Architecture headless - React consomme les données via API FastAPI
- **Intégrations**: Resend (emails)

## Exigences fondamentales

### 1. CMS Admin Dashboard
- CRUD complet pour: Pages, Services, Formations, Équipe, Projets, Partenaires
- Médiathèque avec téléversement d'images
- Paramètres globaux du site (nom, logo, contact, réseaux sociaux)
- Interface en français canadien

### 2. Site public dynamique
- Toutes les pages chargent le contenu depuis le CMS
- Pages: Accueil, À propos, Services, Projets, Contact

### 3. Portail client
- Gestion de projets avec fichiers
- Messagerie
- Recherche globale

## Ce qui est implémenté

### Terminé
- [x] Backend CMS complet (routers, models, scripts d'initialisation)
- [x] Frontend CMS admin dashboard avec toutes les sections
- [x] Pages publiques dynamiques (Accueil, Services, Projets, Contact, À propos)
- [x] Médiathèque avec upload/suppression d'images
- [x] Fichiers média servis via /api/public/media/file/{folder}/{filename}
- [x] Recherche globale backend (/api/search) - cherche dans projets, fichiers, messages, services, formations
- [x] Composant GlobalSearch connecté au backend
- [x] Portail client (projets, fichiers, messages, utilisateurs, admin)
- [x] Intégration Resend pour emails
- [x] Tests backend 94% pass rate, frontend 100%

### P0 - Prioritaire
- [ ] Ajouter des membres d'équipe via CMS et créer une page publique Équipe
- [ ] Ajouter des accents/caractères spéciaux dans les textes publics

### P1 - Important
- [ ] Améliorations du portail client (barres de progression visuelles)
- [ ] Signatures électroniques
- [ ] Calendrier partagé

### P2 - Backlog
- [ ] Chat en temps réel (WebSockets)
- [ ] Internationalisation (i18n)
- [ ] Migration stockage cloud (AWS S3)

## Endpoints API clés
- `GET/PUT /api/cms/settings` - Paramètres du site
- `GET/POST/PUT/DELETE /api/cms/services` - Services CRUD
- `GET/POST/PUT/DELETE /api/cms/formations` - Formations CRUD
- `GET/POST/PUT/DELETE /api/cms/team` - Équipe CRUD
- `GET/POST/PUT/DELETE /api/cms/projects` - Projets CRUD
- `GET/POST/PUT/DELETE /api/cms/partners` - Partenaires CRUD
- `POST /api/cms/media/upload` - Upload média
- `GET /api/cms/media` - Lister médias
- `DELETE /api/cms/media/{id}` - Supprimer média
- `GET /api/public/media/file/{folder}/{filename}` - Servir fichier média
- `GET /api/search?q=...` - Recherche globale
- `GET /api/public/*` - Endpoints publics (services, formations, team, projects, partners, settings)

## Schéma BD
- `site_settings`: Configuration globale du site
- `cms_pages`: Pages du site (slug, titre, sections)
- `cms_services`: Services/expertises
- `cms_formations`: Programmes de formation
- `cms_team`: Membres de l'équipe
- `cms_projects`: Projets publics
- `cms_partners`: Partenaires
- `cms_media`: Médiathèque

## Identifiants de test
- Admin: admin@peyconsultants.ca / Admin123!
