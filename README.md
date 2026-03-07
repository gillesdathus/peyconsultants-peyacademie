# PEY Consultants - Plateforme Web

Application web complete pour PEY Consultants, firme d'ingenierie civile, comprenant un site public dynamique, un portail client securise, un CMS integre et une plateforme de formation professionnelle (PEY aCADemie).

## Fonctionnalites

### Site Public (CMS)
- **Accueil** : Presentation de l'entreprise
- **A propos** : Mission, valeurs, histoire
- **Services** : Liste des services d'ingenierie
- **Equipe** : Membres de l'equipe avec profils
- **Projets** : Portfolio des realisations
- **Contact** : Formulaire avec selecteur de service/formation
- Tout le contenu est gere via le CMS integre

### PEY aCADemie
- **Catalogue de formations** : Filtrage par categorie, recherche
- **Pages detail** : Description, objectifs, programme structure, instructeurs, prix
- **Inscription en ligne** : Formulaire + paiement Stripe
- **Dashboard admin** : Gestion formations, categories, instructeurs, inscriptions, paiements
- **Editeur de programme** : CRUD visuel des sections/modules avec apercu en direct
- **Architecture LMS** : Schema BD pret pour video, quiz, certificats (futur)

### Portail Client Securise
- Tableau de bord avec statistiques
- Gestion des clients et projets
- Televersement de fichiers avec versionnement
- Messagerie, commentaires, approbations
- Journal d'audit, archives, export
- Recherche globale

### CMS Admin
- Pages, services, formations, equipe, projets, partenaires
- Mediatheque avec upload
- Parametres du site
- Permissions: administrateur + employe

## Technologies

- **Frontend** : React 19, Tailwind CSS, Shadcn/UI, React Router
- **Backend** : FastAPI (Python), Pydantic
- **Base de donnees** : MongoDB (Motor async driver)
- **Authentification** : JWT
- **Paiements** : Stripe (via emergentintegrations)
- **Emails** : Resend
- **Stockage** : Local (compatible S3)

## Installation

### Prerequis
- Docker et Docker Compose
- Node.js 20+ (dev local)
- Python 3.11+ (dev local)
- MongoDB 6+

### Deploiement avec Docker

```bash
git clone <repository-url>
cd pey-consultants

# Configurer les variables d'environnement
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
# Modifier les valeurs dans les fichiers .env

# Lancer
docker-compose up -d
```

### Developpement local

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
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
CORS_ORIGINS=https://votre-domaine.com
RESEND_API_KEY=re_votre_cle
SENDER_EMAIL=noreply@votredomaine.com
STRIPE_API_KEY=sk_live_votre_cle
```

### Variables d'environnement Frontend (.env)
```env
REACT_APP_BACKEND_URL=https://votre-domaine.com
```

## Compte administrateur par defaut

- **Courriel** : admin@peyconsultants.ca
- **Mot de passe** : Admin123!

> **Important** : Changez ce mot de passe en production!

## Structure du projet

```
/app
├── backend/
│   ├── server.py              # API principale FastAPI
│   ├── config.py              # Configuration centralisee
│   ├── database.py            # Connexion MongoDB
│   ├── models/
│   │   ├── academy_models.py  # Modeles PEY aCADemie
│   │   ├── cms_models.py      # Modeles CMS
│   │   ├── schemas.py         # Schemas portail client
│   │   └── constants.py       # Enums et constantes
│   ├── routers/
│   │   ├── academy_router.py  # Routes aCADemie (admin + public)
│   │   ├── cms_router.py      # Routes CMS (admin + public)
│   │   └── search_router.py   # Recherche globale
│   ├── utils/
│   │   ├── auth.py            # Authentification JWT
│   │   └── notifications.py   # Systeme de notifications
│   ├── tests/                 # Tests pytest
│   ├── scripts/               # Scripts d'initialisation
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── academy/       # OutlineEditor, TrainingPreview
│   │   │   ├── layout/        # Navbar, Footer, Sidebar
│   │   │   └── ui/            # Shadcn/UI components
│   │   ├── pages/
│   │   │   ├── public/        # Pages publiques
│   │   │   ├── academy/       # Admin aCADemie
│   │   │   ├── cms/           # Admin CMS
│   │   │   ├── portal/        # Portail client
│   │   │   └── auth/          # Connexion/Inscription
│   │   ├── lib/               # API clients (api.js, cmsApi.js, academyApi.js)
│   │   ├── context/           # AuthContext, ThemeContext
│   │   └── App.js
│   ├── package.json
│   └── tailwind.config.js
├── docker-compose.yml
├── docker-compose.prod.yml
└── README.md
```

## API Endpoints

### Authentification
- `POST /api/auth/login` - Connexion
- `POST /api/auth/register` - Inscription
- `GET /api/auth/me` - Profil

### CMS Public
- `GET /api/public/settings` - Parametres du site
- `GET /api/public/services` - Services
- `GET /api/public/team` - Equipe
- `GET /api/public/projects` - Projets
- `GET /api/public/formations` - Formations CMS

### PEY aCADemie Public
- `GET /api/public/academy/trainings` - Catalogue
- `GET /api/public/academy/trainings/{slug}` - Detail formation
- `GET /api/public/academy/categories` - Categories
- `POST /api/public/academy/register` - Inscription + paiement

### PEY aCADemie Admin
- `CRUD /api/academy/trainings` - Formations
- `CRUD /api/academy/categories` - Categories
- `CRUD /api/academy/instructors` - Instructeurs
- `GET/PUT /api/academy/registrations` - Inscriptions
- `GET/PUT /api/academy/settings` - Parametres

### Portail Client
- `CRUD /api/clients` - Clients
- `CRUD /api/projects` - Projets
- `POST /api/files/upload` - Televersement
- `CRUD /api/messages` - Messagerie
- `GET /api/search` - Recherche globale

## Licence

(c) 2026 PEY Consultants inc. Tous droits reserves.
