# PEY Consultants - Document de Requis Produit (PRD)

## Énoncé du problème original
Construire une application web full-stack prête pour la production pour "PEY Consultants". L'application doit être entièrement en français canadien (fr-CA) et comporter deux zones principales : un site web public et un portail client sécurisé avec accès basé sur les rôles (Admin, Employé, Client).

## Personas utilisateurs
1. **Administrateur** : Gestion complète des utilisateurs, clients, projets, fichiers
2. **Employé** : Gestion des projets, fichiers, messagerie, congés, disponibilités
3. **Client** : Consultation des projets, téléchargement/téléversement de fichiers, messagerie

## Exigences principales

### Site public (sans connexion)
- ✅ Page d'accueil
- ✅ Page À propos
- ✅ Page Services
- ✅ Page Projets
- ✅ Page Contact avec formulaire

### Portail client sécurisé
- ✅ Tableaux de bord par rôle
- ✅ Gestion des fichiers (téléversement, versioning, historique)
- ✅ Aperçu PDF/image
- ✅ Gestion des projets
- ✅ Notifications in-app et par courriel
- ✅ Messagerie interne sécurisée
- ✅ Gestion CRUD des utilisateurs
- 🔄 Recherche globale (UI complète, backend `/api/search` manquant)
- ✅ Mode sombre

### Image de marque
- ✅ Footer avec "Développé par DG Solutions" lié à leur site

### Déploiement
- ✅ Configuration Docker pour VPS GoDaddy avec Plesk et MongoDB local

---

## Historique des modifications

### 2025-03-06 - Mise à jour du contenu du site web
- **Modifié** : `HomePage.jsx` - Nouveau bandeau, titre, section "Qui nous sommes" enrichie
- **Modifié** : `AboutPage.jsx` - Sections ADN, philosophie, approche, mission, conviction, parcours, valeurs
- **Modifié** : `ServicesPage.jsx` - 6 domaines d'expertise, 3 cadres d'intervention, section formations

### Sessions précédentes
- Refactoring backend modulaire (routers, models, utils)
- Gestion employés (congés, disponibilités, activation/désactivation)
- Aperçu fichiers, recherche globale UI, mode sombre
- Correction bug messagerie "Nouveau Message"
- Configuration déploiement Plesk

---

## Backlog priorisé

### P0 - Critique
- [ ] Créer endpoint backend `/api/search` pour la recherche globale

### P1 - Important
- [ ] Tableau de bord client amélioré (barres de progression, documents en attente)
- [ ] Signatures électroniques
- [ ] Calendrier partagé pour échéances

### P2 - Futur
- [ ] Chat en temps réel (WebSockets)
- [ ] Internationalisation (i18n)
- [ ] Migration vers stockage cloud (S3)

---

## Architecture technique

```
/app/
├── backend/
│   ├── config.py
│   ├── database.py
│   ├── models/
│   ├── routers/
│   ├── utils/
│   ├── server.py
│   └── requirements.prod.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   └── pages/
│   └── package.json
├── docs/
├── nginx/
├── scripts/
└── docker-compose.yml
```

## Intégrations tierces
- **Resend** : Notifications par courriel

## Identifiants de test
- Email : admin@peyconsultants.ca
- Mot de passe : Admin123!
