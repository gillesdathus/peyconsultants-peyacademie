# PEY Consultants - PRD

## Enonce du probleme
Moderniser le site web corporatif de PEY Consultants avec un CMS dynamique et une plateforme de formation professionnelle (PEY aCADemie).

## Ce qui est implemente

### CMS Complet
- Pages, services, equipe, projets, partenaires, mediatheque, ImagePicker

### PEY aCADemie - Phase 1 Complete (Mars 2026)
- 10 formations officielles importees du catalogue PEY
- 3 categories (Hydrologie, Hydraulique urbaine, Gestion des eaux pluviales)
- Instructeur: Berenger Ypou, Ing., M.Sc.A.
- Catalogue public avec filtres par categorie
- Page detail avec objectifs, programme structure, audience, materiel, certification OIQ
- Sessions de formation (CRUD admin, dates, lien Teams, nb places, statut)
- Inscription avec prenom/nom, entreprise, telephone, No. OIQ, session
- Paiement Stripe (cle configurable via admin, pas hardcodee) + mode Facture
- Generation de certificats PDF professionnels avec logo PEY, signature instructeur, nom participant, formation, formateur, duree
- Signature instructeur : pad de dessin (canvas) OU upload d'image, sauvegardee dans le profil et integree automatiquement aux certificats (Mars 2026)
- Dashboard admin complet avec 7 sections (Formations, Sessions, Inscriptions, Certificats, Paiements, Analytique, Parametres)
- Apercu en direct dans l'editeur de formation
- OutlineEditor pour programmes CRUD
- Tableau de bord analytique (/academy/analytique) avec KPIs, graphiques Recharts (barres, lignes, camemberts), taux de remplissage et detail par formation (Mars 2026)

### Portail Client
- Dashboard, clients, projets, fichiers, messagerie, archives, recherche globale
- Invitation clients par courriel avec token securise, association a un client existant, suivi statut (en attente/acceptee/annulee), renvoi, annulation (Mars 2026)

## Backlog
- P0: LMS complet (videos, quiz, certificats automatiques) - audit en cours
- P1: Ameliorations portail client
- P2: Chat temps reel, i18n, Migration S3

## Changements recents
- Mars 2026: Stripe comme seule methode de paiement (option facture retiree)

## Identifiants
- Admin: admin@peyconsultants.ca / Admin123!
