# PEY Consultants - PRD (Product Requirements Document)

## Enonce du probleme
Moderniser le site web corporatif de PEY Consultants avec un CMS dynamique et une plateforme de formation professionnelle (PEY aCADemie).

## Architecture technique
- **Frontend**: React, React Router, Tailwind CSS, Shadcn UI
- **Backend**: FastAPI, MongoDB (motor), Pydantic, JWT
- **CMS**: Architecture headless
- **Paiements**: Stripe via emergentintegrations
- **Emails**: Resend

## Ce qui est implemente

### CMS (Complete)
- [x] Backend + Frontend admin CRUD complet (Pages, Services, Formations, Equipe, Projets, Partenaires, Media, Parametres)
- [x] Pages publiques dynamiques (Accueil, Services, Projets, Contact, A propos, Equipe)
- [x] Mediatheque avec upload/suppression d'images
- [x] Recherche globale (/api/search)
- [x] Permissions CMS (admin + employe)

### PEY aCADemie (Complete)
- [x] Page publique immersive /academie avec branding aCADemie (CAD en or)
- [x] Catalogue formations dynamique avec filtres par categorie
- [x] Page detail formation avec objectifs, programme, instructeurs, prix
- [x] Formulaire d'inscription avec calcul de prix
- [x] Integration Stripe (checkout sessions, fallback en cas d'erreur)
- [x] Page confirmation paiement avec polling status
- [x] Dashboard admin complet (/academy) avec sidebar
  - Tableau de bord, Formations CRUD, Categories CRUD, Instructeurs CRUD
  - Inscriptions (gestion statuts), Paiements, Parametres (General/Stripe/Emails)
  - Section LMS Futur (structure prete, non activee)
- [x] Parametres Stripe configurables via dashboard (pk, sk, webhook, mode test/prod)
- [x] Lien aCADemie dans navbar publique et sidebar portail
- [x] Tests: Backend 100%, Frontend 100%

### Portail Client (Complete)
- [x] Gestion projets, fichiers, messages, utilisateurs
- [x] Recherche globale
- [x] Integration Resend emails

## Donnees initiales
- 4 categories: Ingenierie, Maintenance industrielle, Gestion de projets, Formation technique
- 4 formations: PCSWMM Avance, Modelisation HEC-RAS, Gestion eaux pluviales, AutoCAD ingenieurs
- 2 instructeurs: Pierre-Etienne Bherer, Isabelle Cote
- 6 membres equipe

## Endpoints API cles
### CMS
- /api/cms/{services,formations,team,projects,partners,media,settings}
- /api/public/{services,formations,team,projects,partners,settings}

### Academy
- /api/academy/{categories,trainings,instructors,registrations,payments,settings}
- /api/public/academy/{categories,trainings,trainings/{slug},instructors,settings}
- /api/public/academy/register (POST - inscription + Stripe checkout)
- /api/public/academy/checkout-status/{session_id}

## P1 - Prochaines taches
- [ ] Ameliorations portail client (barres de progression visuelles)
- [ ] Signatures electroniques
- [ ] Calendrier partage

## P2 - Backlog
- [ ] Chat en temps reel (WebSockets)
- [ ] Internationalisation (i18n)
- [ ] Migration stockage cloud (AWS S3)
- [ ] Activation LMS (courses, modules, lessons, videos, resources, certificates, quizzes)

## Identifiants de test
- Admin: admin@peyconsultants.ca / Admin123!
- Stripe: sk_test_emergent (env variable)
