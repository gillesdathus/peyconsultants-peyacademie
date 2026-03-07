# PEY Consultants - PRD (Product Requirements Document)

## Énoncé du problème
Moderniser le site web corporatif de PEY Consultants en remplaçant le contenu statique par un CMS dynamique, permettant au personnel non technique de gérer le contenu du site via un tableau de bord d'administration.

## Personas
- **Admin PEY**: Personnel non technique qui gère le contenu du site web
- **Employé PEY**: Personnel qui peut aussi gérer le contenu CMS
- **Client PEY**: Clients existants qui accèdent au portail client
- **Visiteur public**: Prospects et visiteurs du site public

## Architecture technique
- **Frontend**: React, React Router, Tailwind CSS, Shadcn UI
- **Backend**: FastAPI, MongoDB (motor), Pydantic, JWT
- **CMS**: Architecture headless - React consomme les données via API FastAPI
- **Intégrations**: Resend (emails)

## Ce qui est implémenté

### Terminé
- [x] Backend CMS complet (routers, models, scripts d'initialisation)
- [x] Frontend CMS admin dashboard avec toutes les sections
- [x] Pages publiques dynamiques (Accueil, Services, Projets, Contact, À propos, **Équipe**)
- [x] Médiathèque avec upload/suppression d'images
- [x] Fichiers média servis via /api/public/media/file/{folder}/{filename}
- [x] Recherche globale backend (/api/search)
- [x] Composant GlobalSearch connecté au backend
- [x] **Page publique Équipe** (/equipe) - charge les membres depuis le CMS
- [x] **CMS dans le menu portail** - visible pour admin et employé
- [x] **Permissions CMS** - admin et employé peuvent accéder, clients non
- [x] Portail client (projets, fichiers, messages, utilisateurs, admin)
- [x] Intégration Resend pour emails
- [x] Tests: Backend 87.5-94%, Frontend 100%

### P1 - Important
- [ ] Améliorations du portail client (barres de progression visuelles)
- [ ] Signatures électroniques
- [ ] Calendrier partagé

### P2 - Backlog
- [ ] Chat en temps réel (WebSockets)
- [ ] Internationalisation (i18n)
- [ ] Migration stockage cloud (AWS S3)

## Endpoints API clés
- CMS CRUD: /api/cms/{services,formations,team,projects,partners,media,settings}
- Public: /api/public/{services,formations,team,projects,partners,settings}
- Média: /api/public/media/file/{folder}/{filename}
- Recherche: /api/search?q=...

## Permissions CMS
- `administrateur`: accès complet CMS + gestion utilisateurs
- `employe`: accès CMS (lecture/écriture contenu)
- `client`: aucun accès CMS

## Identifiants de test
- Admin: admin@peyconsultants.ca / Admin123!
