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

### CMS (Complet)
- [x] Backend + Frontend admin CRUD complet
- [x] Pages publiques dynamiques (Accueil, A propos, Services, Projets, Contact, Equipe)
- [x] Mediatheque, Recherche globale, Permissions (admin + employe)

### PEY aCADemie (Complet)
- [x] Page publique immersive avec branding aCADemie (CAD en or)
- [x] Catalogue formations dynamique avec filtres par categorie
- [x] Page detail formation avec objectifs, programme structure (outline), instructeurs, prix
- [x] Programmes de cours complets et CRUDables (outlines en BD, pas hardcode)
- [x] **CRUD UI pour les programmes (OutlineEditor)** - Editeur visuel avec sections/modules, reordonnement, ajout/suppression
- [x] **Apercu en direct (TrainingPreview)** - Panneau lateral montrant en temps reel ce que les etudiants verront sur la page publique
- [x] Formulaire d'inscription avec calcul de prix + Stripe checkout
- [x] Dashboard admin complet (/academy)
- [x] Parametres Stripe configurables via dashboard
- [x] Section LMS Futur (structure prete)

### Formulaire de contact
- [x] Selecteur de service/formation d'interet

### Page Equipe
- [x] Page publique /equipe fonctionnelle avec 6 membres
- [x] CMS admin pour gestion des membres

### Portail Client
- [x] Dashboard, gestion clients, projets, fichiers
- [x] Messagerie, commentaires, approbations
- [x] Archives, export, journal d'audit

### Refactoring (Mars 2026)
- [x] Suppression fichiers dupliques inutilises (routers/auth.py, clients.py, folders.py)
- [x] Nettoyage artefacts (=2.0.0)
- [x] Reorganisation __init__.py des routers

### Donnees initiales
- 4 formations avec programmes detailles (outlines):
  - PCSWMM Avance (3 jours, 1500$, 3 sections, 13 modules)
  - Modelisation HEC-RAS (2 jours, 1200$, 2 sections, 8 modules)
  - Gestion eaux pluviales (1 jour, 650$/promo, 2 sections, 8 modules)
  - AutoCAD ingenieurs (3 jours, 950$, 3 sections, 13 modules)
- 6 membres d'equipe avec photos

## P1 - Prochaines taches
- [ ] Ameliorations portail client (barres de progression projets)
- [ ] Signatures electroniques
- [ ] Calendrier partage

## P2 - Backlog
- [ ] LMS complet (videos, quiz, certificats)
- [ ] Chat en temps reel (WebSockets)
- [ ] i18n (internationalisation)
- [ ] Migration cloud storage (S3)
- [ ] Extraction server.py en sous-routeurs (refactoring majeur - 2500 lignes)

## Identifiants de test
- Admin: admin@peyconsultants.ca / Admin123!

## Architecture des fichiers

### Backend
```
/app/backend/
├── server.py              # API principale (~2500 lignes, contient la majorite des routes)
├── config.py, database.py
├── models/
│   ├── academy_models.py  # OutlineSection, OutlineItem, Training, etc.
│   ├── cms_models.py
│   ├── schemas.py
│   └── constants.py
├── routers/
│   ├── academy_router.py  # Routes academy admin + public
│   ├── cms_router.py      # Routes CMS admin + public
│   └── search_router.py   # Recherche globale
├── utils/
│   ├── auth.py
│   └── notifications.py
└── tests/
```

### Frontend
```
/app/frontend/src/
├── components/
│   ├── academy/
│   │   └── OutlineEditor.jsx  # NOUVEAU: Editeur de programmes
│   ├── layout/
│   └── ui/                    # Shadcn components
├── lib/
│   ├── academyApi.js
│   ├── cmsApi.js
│   └── api.js
├── pages/
│   ├── academy/               # Admin academy (formations, categories, etc.)
│   ├── cms/                   # Admin CMS
│   ├── portal/                # Portail client
│   └── public/                # Pages publiques
└── App.js
```
