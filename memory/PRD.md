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
- [x] Backend + Frontend admin CRUD complet
- [x] Pages publiques dynamiques
- [x] Mediatheque, Recherche globale, Permissions

### PEY aCADemie (Complete)
- [x] Page publique immersive avec branding aCADemie (CAD en or)
- [x] Catalogue formations dynamique avec filtres par categorie
- [x] Page detail formation avec objectifs, programme structure (outline), instructeurs, prix
- [x] Programmes de cours complets et CRUDables (outlines en BD, pas hardcode)
- [x] Formulaire d'inscription avec calcul de prix + Stripe checkout
- [x] Dashboard admin complet (/academy)
- [x] Parametres Stripe configurables via dashboard
- [x] Section LMS Futur (structure prete)

### Formulaire de contact
- [x] Selecteur de service/formation d'interet (services CMS + formations aCADemie + autres options)

### Donnees initiales
- 4 formations avec programmes detailles (outlines):
  - PCSWMM Avance (3 jours, 1500$, 3 sections, 13 modules)
  - Modelisation HEC-RAS (2 jours, 1200$, 2 sections, 8 modules)
  - Gestion eaux pluviales (1 jour, 650$/promo, 2 sections, 8 modules)
  - AutoCAD ingenieurs (3 jours, 950$, 3 sections, 13 modules)

## P1 - Prochaines taches
- [ ] Ameliorations portail client
- [ ] Signatures electroniques
- [ ] Calendrier partage

## P2 - Backlog
- [ ] Chat en temps reel
- [ ] i18n
- [ ] Migration cloud storage
- [ ] Activation LMS

## Identifiants de test
- Admin: admin@peyconsultants.ca / Admin123!
