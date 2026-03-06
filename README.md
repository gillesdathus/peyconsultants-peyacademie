# PEY Consultants - Portail Client

Application web complète pour PEY Consultants, firme d'ingénierie civile, comprenant un site public et un portail client sécurisé.

## Fonctionnalités

### Site Public
- **Accueil** : Présentation de l'entreprise avec appel à l'action
- **À propos** : Mission, valeurs, histoire et équipe
- **Services** : Liste des services d'ingénierie offerts
- **Projets** : Portfolio des réalisations
- **Contact** : Formulaire de contact avec sauvegarde en base de données

### Portail Client Sécurisé

#### Rôles utilisateurs
- **Administrateur** : Accès complet à toutes les fonctionnalités
- **Employé** : Gestion des clients, projets et fichiers
- **Client** : Accès uniquement à ses projets et documents

#### Fonctionnalités
- Tableau de bord avec statistiques
- Gestion des clients (CRUD)
- Gestion des projets avec dossiers
- Téléversement de fichiers par glisser-déposer
- Versionnement automatique des fichiers
- Changement de statut des fichiers (En attente, Approuvé, Rejeté, Révision)
- Journal d'audit complet
- Système de notifications internes
- Recherche de fichiers par nom et statut
- Gestion des utilisateurs (admin uniquement)

## Technologies

- **Frontend** : React 19, Tailwind CSS, Shadcn/UI
- **Backend** : FastAPI (Python)
- **Base de données** : MongoDB
- **Authentification** : JWT
- **Emails** : Resend (optionnel)
- **Stockage** : Local (compatible S3)

## Installation

### Prérequis
- Docker et Docker Compose
- Node.js 20+ (pour développement local)
- Python 3.11+ (pour développement local)

### Déploiement avec Docker

1. Cloner le projet :
```bash
git clone <repository-url>
cd pey-consultants
```

2. Configurer les variables d'environnement :
```bash
cp .env.example .env
# Modifier les variables selon vos besoins
```

3. Lancer l'application :
```bash
docker-compose up -d
```

4. Accéder à l'application :
- Frontend : http://localhost:3000
- Backend API : http://localhost:8001/api

### Développement local

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

pip install -r requirements.txt
uvicorn server:app --reload --port 8001
```

#### Frontend
```bash
cd frontend
yarn install
yarn start
```

## Configuration

### Variables d'environnement Backend (.env)
```env
MONGO_URL=mongodb://localhost:27017
DB_NAME=pey_consultants
JWT_SECRET=votre-secret-jwt-securise
CORS_ORIGINS=http://localhost:3000
RESEND_API_KEY=re_votre_cle_api  # Optionnel
SENDER_EMAIL=noreply@votredomaine.com
```

### Variables d'environnement Frontend (.env)
```env
REACT_APP_BACKEND_URL=http://localhost:8001
```

## Compte administrateur par défaut

À la première exécution, un compte administrateur est automatiquement créé :
- **Courriel** : admin@peyconsultants.ca
- **Mot de passe** : Admin123!

⚠️ **Important** : Changez ce mot de passe en production!

## API Endpoints

### Authentification
- `POST /api/auth/register` - Inscription
- `POST /api/auth/login` - Connexion
- `GET /api/auth/me` - Profil utilisateur

### Clients
- `GET /api/clients` - Liste des clients
- `POST /api/clients` - Créer un client
- `GET /api/clients/{id}` - Détails d'un client
- `PUT /api/clients/{id}` - Modifier un client
- `DELETE /api/clients/{id}` - Supprimer un client

### Projets
- `GET /api/projects` - Liste des projets
- `POST /api/projects` - Créer un projet
- `GET /api/projects/{id}` - Détails d'un projet
- `PUT /api/projects/{id}` - Modifier un projet
- `DELETE /api/projects/{id}` - Supprimer un projet

### Fichiers
- `POST /api/files/upload` - Téléverser un fichier
- `GET /api/files/project/{project_id}` - Fichiers d'un projet
- `GET /api/files/{id}/download` - Télécharger un fichier
- `PUT /api/files/{id}/status` - Changer le statut
- `GET /api/files/{id}/history` - Historique du fichier
- `GET /api/files/search/query` - Rechercher des fichiers

### Dossiers
- `GET /api/folders/project/{project_id}` - Dossiers d'un projet
- `POST /api/folders` - Créer un dossier
- `DELETE /api/folders/{id}` - Supprimer un dossier

### Notifications
- `GET /api/notifications` - Liste des notifications
- `GET /api/notifications/unread/count` - Nombre non lues
- `PUT /api/notifications/{id}/read` - Marquer comme lue
- `PUT /api/notifications/read-all` - Tout marquer comme lu

### Contact
- `POST /api/contact` - Soumettre une demande
- `GET /api/contact` - Liste des demandes (admin/employé)
- `PUT /api/contact/{id}/traite` - Marquer comme traitée

### Administration
- `GET /api/admin/dashboard` - Statistiques
- `GET /api/admin/audit-log` - Journal d'audit
- `GET /api/admin/users` - Liste des utilisateurs
- `PUT /api/admin/users/{id}/role` - Changer le rôle
- `PUT /api/admin/users/{id}/client` - Associer à un client

## Structure du projet

```
/app
├── backend/
│   ├── server.py          # Application FastAPI
│   ├── requirements.txt   # Dépendances Python
│   ├── Dockerfile
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── components/    # Composants React
│   │   ├── pages/         # Pages de l'application
│   │   ├── context/       # Contextes React (Auth)
│   │   ├── lib/           # Utilitaires et API
│   │   └── App.js         # Point d'entrée
│   ├── package.json
│   ├── Dockerfile
│   └── .env
├── docker-compose.yml
└── README.md
```

## Licence

© 2024 PEY Consultants inc. Tous droits réservés.

## Support

Pour toute question technique, contactez l'équipe de développement.
