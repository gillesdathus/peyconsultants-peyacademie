"""
Script d'initialisation du contenu CMS avec les données PEY Consultants
"""
import asyncio
from datetime import datetime, timezone
from motor.motor_asyncio import AsyncIOMotorClient
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file
ROOT_DIR = Path(__file__).parent.parent
load_dotenv(ROOT_DIR / '.env')

MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
DB_NAME = os.environ.get("DB_NAME", "pey_consultants")

print(f"Using database: {DB_NAME}")

client = AsyncIOMotorClient(MONGO_URL)
db = client[DB_NAME]


async def init_site_settings():
    """Initialize site settings"""
    settings = {
        "_id": "main",
        "company_name": "PEY Consultants Inc.",
        "tagline": "Experts en hydrologie urbaine et en conception d'infrastructures durables",
        "phone": None,
        "email": "info@peyconsultants.ca",
        "address": "Montréal, Québec, Canada",
        "footer_text": "Consortium d'ingénieurs spécialisé dans la gestion durable des eaux de ruissellement, l'hydrologie urbaine, la modélisation hydraulique et les infrastructures urbaines.",
        "copyright_text": "© {year} PEY Consultants inc. Tous droits réservés.",
        "developer_credit": "DG Solutions",
        "developer_url": "https://www.dgsolutionscanada.com",
        "social_links": {},
        "logo_url": "/logo-pey.png",
        "favicon_url": "/favicon.ico",
        "primary_cta_text": "Demander une soumission",
        "secondary_cta_text": "Notre expertise",
        "seo_title": "PEY Consultants - Ingénierie hydraulique et infrastructures durables",
        "seo_description": "Firme d'ingénierie spécialisée en génie civil, hydrologie urbaine, modélisation hydraulique et gestion durable des eaux pluviales au Québec.",
        "seo_keywords": ["ingénierie", "hydrologie urbaine", "eaux pluviales", "modélisation hydraulique", "Québec", "infrastructures durables"],
        "updated_at": datetime.now(timezone.utc)
    }
    
    await db.site_settings.replace_one({"_id": "main"}, settings, upsert=True)
    print("✓ Site settings initialized")


async def init_services():
    """Initialize services/expertises"""
    services = [
        {
            "title": "Gestion intégrée des eaux",
            "slug": "gestion-integree-eaux",
            "short_description": "Modélisation hydraulique, gestion des eaux pluviales, réseaux d'aqueduc et d'égouts, infrastructures vertes.",
            "full_description": "Nous intervenons sur l'ensemble du cycle de l'eau en milieu urbain, de la planification à l'optimisation des réseaux existants.",
            "icon": "Droplets",
            "bullet_points": [
                "Modélisation hydraulique des réseaux de drainage et de gestion des eaux (PCSWMM / HECRAS)",
                "Gestion des eaux pluviales et contrôle des débits",
                "Réseaux d'aqueduc et d'égouts",
                "Études de capacité résiduelle",
                "Intégration d'infrastructures vertes",
                "Stratégies de compensation et optimisation à l'échelle des bassins versants"
            ],
            "objective": None,
            "approaches": [
                {
                    "title": "Approche préventive",
                    "description": "Anticiper pour mieux protéger – planification stratégique, diagnostics techniques et plans d'action visant à anticiper les risques."
                },
                {
                    "title": "Approche curative",
                    "description": "Intervenir après les sinistres – analyse post-sinistre, rapports techniques, évaluation des défaillances et recommandations correctives durables."
                },
                {
                    "title": "Approche spécifique et innovante",
                    "description": "Innover et adapter – recherche appliquée, développement méthodologique et formation spécialisée."
                }
            ],
            "order": 0,
            "is_featured": True,
            "status": "publie"
        },
        {
            "title": "Gestion et valorisation des actifs municipaux",
            "slug": "gestion-actifs-municipaux",
            "short_description": "Systèmes de gestion intégrée, analyse de performance, priorisation des interventions.",
            "full_description": "Nous accompagnons les organisations dans l'optimisation et la pérennisation de leurs infrastructures.",
            "icon": "Building2",
            "bullet_points": [
                "Développement de systèmes de gestion intégrée",
                "Analyse de performance des réseaux",
                "Priorisation des interventions",
                "Formation des équipes techniques",
                "Outils d'aide à la décision"
            ],
            "objective": "Maximiser la durée de vie des actifs tout en optimisant les investissements publics.",
            "approaches": [],
            "order": 1,
            "is_featured": True,
            "status": "publie"
        },
        {
            "title": "Conception durable des infrastructures de transport",
            "slug": "infrastructures-transport",
            "short_description": "Drainage durable des routes, autoroutes et plateformes ferroviaires.",
            "full_description": "Nous concevons des solutions de drainage et de gestion hydraulique adaptées aux infrastructures routières et ferroviaires.",
            "icon": "Route",
            "bullet_points": [
                "Drainage durable des routes et autoroutes",
                "Gestion hydraulique des plateformes ferroviaires",
                "Prévention des inondations et érosion",
                "Protection et longévité des chaussées"
            ],
            "objective": "Améliorer la performance hydraulique et la résilience des ouvrages.",
            "approaches": [],
            "order": 2,
            "is_featured": True,
            "status": "publie"
        },
        {
            "title": "Aménagement et infrastructures vertes",
            "slug": "infrastructures-vertes",
            "short_description": "Bassins de biorétention, systèmes d'infiltration, aménagement paysager écologique.",
            "full_description": "Nous intégrons les solutions fondées sur la nature dans la planification urbaine.",
            "icon": "Trees",
            "bullet_points": [
                "Bassins de biorétention",
                "Aménagement paysager écologique",
                "Systèmes d'infiltration et de rétention",
                "Valorisation des espaces urbains"
            ],
            "objective": "Favoriser des environnements fonctionnels, esthétiques et adaptés aux enjeux climatiques.",
            "approaches": [],
            "order": 3,
            "is_featured": True,
            "status": "publie"
        },
        {
            "title": "Normes, cadres réglementaires et guides techniques",
            "slug": "normes-reglementaires",
            "short_description": "Lignes directrices techniques, conformité réglementaire, adaptation climatique.",
            "full_description": "Nous contribuons à l'élaboration et à l'application de normes encadrant la gestion durable des réseaux municipaux.",
            "icon": "FileText",
            "bullet_points": [
                "Lignes directrices techniques",
                "Adaptation et résilience face aux événements climatiques extrêmes",
                "Conformité réglementaire",
                "Optimisation des cadres de gestion de l'eau"
            ],
            "objective": "Aider les organisations à structurer des pratiques robustes et adaptées aux réalités territoriales.",
            "approaches": [],
            "order": 4,
            "is_featured": True,
            "status": "publie"
        },
        {
            "title": "Gestion de projet",
            "slug": "gestion-projet",
            "short_description": "Coordination multidisciplinaire, contrôle qualité, suivi technique et réglementaire.",
            "full_description": "Nous assurons un encadrement rigoureux des mandats, de la planification à la livraison.",
            "icon": "FolderKanban",
            "bullet_points": [
                "Structuration des processus",
                "Coordination multidisciplinaire",
                "Contrôle qualité",
                "Suivi technique et réglementaire"
            ],
            "objective": "Efficacité, transparence et performance.",
            "approaches": [],
            "order": 5,
            "is_featured": True,
            "status": "publie"
        }
    ]
    
    now = datetime.now(timezone.utc)
    for service in services:
        service["created_at"] = now
        service["updated_at"] = now
        await db.cms_services.replace_one(
            {"slug": service["slug"]},
            service,
            upsert=True
        )
    
    print(f"✓ {len(services)} services initialized")


async def init_formations():
    """Initialize formations"""
    formations = [
        {
            "title": "Règlement 20-030 – Ville de Montréal",
            "slug": "reglement-20-030",
            "short_intro": "Formation offerte notamment en collaboration avec Genium360.",
            "description": "Ce webinaire interactif, animé par l'ingénieur civil Bérenger Ypou, permet de comprendre et appliquer les exigences du Règlement 20-030.",
            "learning_outcomes": [
                "Comprendre les exigences du Règlement 20-030",
                "Maîtriser les notions liées aux branchements et à la gestion des eaux pluviales",
                "Interpréter les obligations en matière de plan directeur",
                "Appliquer concrètement les exigences réglementaires aux projets municipaux et privés"
            ],
            "collaborator": "Genium360",
            "trainer_name": "Bérenger Ypou, ing.",
            "external_link": "https://www.genium360.ca/fr-ca/formation/formation-en-ligne-webinaire/reglement-20-030-de-la-ville-de-montreal-volet-branchements-gestion-des-eaux-pluviales-plan-directeur-assujettissements-exigences-et-applications/S99397",
            "order": 0,
            "is_featured": True,
            "status": "publie"
        },
        {
            "title": "Modélisation des systèmes de gestion des eaux pluviales",
            "slug": "modelisation-systemes-eaux-pluviales",
            "short_intro": "Formation spécialisée portant sur la modélisation et l'analyse des systèmes de gestion des eaux.",
            "description": "Formation approfondie sur la modélisation des ouvrages de gestion des eaux de pluie et l'application du Règlement 20-030.",
            "learning_outcomes": [
                "La modélisation des ouvrages de gestion des eaux de pluie",
                "L'analyse des débits admissibles et des volumes de rétention",
                "L'application du Règlement 20-030 à l'échelle des bassins versants",
                "La validation des scénarios de conformité"
            ],
            "collaborator": None,
            "trainer_name": None,
            "order": 1,
            "is_featured": False,
            "status": "publie"
        },
        {
            "title": "Formation PCSWMM – Niveau 1 Fondamentaux",
            "slug": "pcswmm-niveau-1",
            "short_intro": "Introduction à la modélisation hydrologique avec PCSWMM.",
            "description": "Formation de base couvrant les fondamentaux de la modélisation hydrologique.",
            "learning_outcomes": [
                "Introduction à la modélisation hydrologique",
                "Paramétrage des bassins versants",
                "Simulation des réseaux d'égouts",
                "Analyse des résultats et interprétation"
            ],
            "collaborator": None,
            "trainer_name": None,
            "order": 2,
            "is_featured": True,
            "status": "publie"
        },
        {
            "title": "Formation PCSWMM – Niveau 2 Approfondissement",
            "slug": "pcswmm-niveau-2",
            "short_intro": "Formation avancée sur les techniques de modélisation avec PCSWMM.",
            "description": "Approfondissement des techniques de calibration et d'analyse avancée.",
            "learning_outcomes": [
                "Calibration et validation des modèles",
                "Analyse des capacités résiduelles",
                "Simulation d'événements pluvieux extrêmes",
                "Stratégies d'optimisation des réseaux"
            ],
            "collaborator": None,
            "trainer_name": None,
            "order": 3,
            "is_featured": False,
            "status": "publie"
        },
        {
            "title": "Modélisation avancée avec PCSWMM",
            "slug": "pcswmm-avance",
            "short_intro": "Formation destinée aux professionnels expérimentés.",
            "description": "Formation de niveau expert couvrant les fonctionnalités avancées de PCSWMM.",
            "learning_outcomes": [
                "Programmation des règles de contrôle",
                "Modélisation des LID (Low Impact Development)",
                "Intégration des systèmes de pompage",
                "Analyse des intercepteurs",
                "Optimisation dynamique des réseaux complexes"
            ],
            "collaborator": None,
            "trainer_name": None,
            "order": 4,
            "is_featured": False,
            "status": "publie"
        },
        {
            "title": "Perspectives et défis en gestion durable des eaux pluviales",
            "slug": "perspectives-gestion-durable",
            "short_intro": "Formation stratégique sur les enjeux actuels et futurs.",
            "description": "Formation portant sur l'évolution des pratiques et les défis climatiques.",
            "learning_outcomes": [
                "Les enjeux climatiques et l'intensification des pluies",
                "L'évolution des cadres réglementaires",
                "Les stratégies de compensation sectorielle",
                "L'intégration des infrastructures vertes",
                "Les approches innovantes en planification urbaine"
            ],
            "collaborator": None,
            "trainer_name": None,
            "order": 5,
            "is_featured": False,
            "status": "publie"
        }
    ]
    
    now = datetime.now(timezone.utc)
    for formation in formations:
        formation["created_at"] = now
        formation["updated_at"] = now
        await db.cms_formations.replace_one(
            {"slug": formation["slug"]},
            formation,
            upsert=True
        )
    
    print(f"✓ {len(formations)} formations initialized")


async def init_public_projects():
    """Initialize public projects"""
    projects = [
        {
            "title": "Bio-rétention dans un secteur de l'arrondissement",
            "slug": "bioretention-rosemont",
            "location": "Rosemont-La-Petite-Patrie, QC",
            "category": "Gestion des eaux",
            "short_description": "Mise en place de systèmes de bio-rétention pour la gestion durable des eaux pluviales dans un secteur urbain dense.",
            "full_description": "Projet d'implantation de systèmes de bio-rétention intégrés dans le tissu urbain existant, permettant une gestion à la source des eaux pluviales tout en améliorant la qualité de l'eau et la biodiversité locale.",
            "image_url": "https://images.unsplash.com/photo-1449824913935-59a10b8d2000?auto=format&fit=crop&w=800&q=80",
            "client_name": "Arrondissement Rosemont-La-Petite-Patrie",
            "services_used": ["Gestion intégrée des eaux", "Infrastructures vertes"],
            "order": 0,
            "is_featured": True,
            "status": "publie"
        },
        {
            "title": "Diagnostics et gestion des grands volumes de ruissellement",
            "slug": "ruissellement-dollard-ormeaux",
            "location": "Dollard-des-Ormeaux, QC",
            "category": "Hydrologie",
            "short_description": "Analyse complète et solutions de gestion pour les grands volumes de ruissellement dans la ville.",
            "full_description": "Diagnostic hydrologique complet du réseau de drainage municipal, identification des zones problématiques et développement de stratégies d'intervention pour gérer les grands volumes de ruissellement lors d'événements pluvieux majeurs.",
            "image_url": "https://images.unsplash.com/photo-1517089596392-fb9a9033e05b?auto=format&fit=crop&w=800&q=80",
            "client_name": "Ville de Dollard-des-Ormeaux",
            "services_used": ["Gestion intégrée des eaux", "Gestion des actifs municipaux"],
            "order": 1,
            "is_featured": True,
            "status": "publie"
        }
    ]
    
    now = datetime.now(timezone.utc)
    for project in projects:
        project["created_at"] = now
        project["updated_at"] = now
        project["gallery_images"] = []
        project["year"] = None
        await db.cms_projects.replace_one(
            {"slug": project["slug"]},
            project,
            upsert=True
        )
    
    print(f"✓ {len(projects)} public projects initialized")


async def init_partners():
    """Initialize partners"""
    partners = [
        {"name": "Ville de Dollard-des-Ormeaux", "order": 0, "is_visible": True},
        {"name": "Espace pour la vie", "order": 1, "is_visible": True},
        {"name": "Arrondissement Rosemont-La-Petite-Patrie", "order": 2, "is_visible": True},
        {"name": "Polytechnique Montréal", "order": 3, "is_visible": True}
    ]
    
    for partner in partners:
        await db.cms_partners.replace_one(
            {"name": partner["name"]},
            partner,
            upsert=True
        )
    
    print(f"✓ {len(partners)} partners initialized")


async def init_pages():
    """Initialize page content"""
    now = datetime.now(timezone.utc)
    
    # Home page content
    home_page = {
        "slug": "home",
        "title": "Accueil",
        "meta_title": "PEY Consultants - Ingénierie hydraulique et infrastructures durables",
        "meta_description": "Firme d'ingénierie spécialisée en génie civil, hydrologie urbaine, modélisation hydraulique et gestion durable des eaux pluviales au Québec.",
        "status": "publie",
        "sections": [
            {
                "id": "home-hero",
                "section_type": "hero",
                "section_key": "hero",
                "eyebrow": "Experts en hydrologie urbaine et en conception d'infrastructures durables",
                "title": "Concevoir des villes",
                "subtitle": "résilientes, performantes et durables",
                "content": """PEY Consultants Inc. est une firme d'ingénierie spécialisée en génie civil, en hydrologie urbaine, en modélisation hydraulique et en gestion durable des eaux pluviales.

Grâce à une approche fondée sur la modélisation avancée, l'analyse des bassins versants et l'optimisation des réseaux municipaux, nous développons des solutions adaptées aux réalités climatiques actuelles et aux exigences réglementaires en vigueur.""",
                "background_image_url": "https://images.unsplash.com/photo-1504307651254-35680f356dfd?auto=format&fit=crop&w=2000&q=80",
                "cta_text": "Demander une soumission",
                "cta_link": "/contact",
                "cta_secondary_text": "Notre expertise",
                "cta_secondary_link": "/services",
                "order": 0,
                "is_visible": True
            },
            {
                "id": "home-stats",
                "section_type": "stats",
                "section_key": "stats",
                "items": [
                    {"value": "Depuis 2020", "label": "Au service des collectivités"},
                    {"value": "6", "label": "Domaines d'expertise"},
                    {"value": "Québec", "label": "Et Amérique du Nord"},
                    {"value": "100%", "label": "Engagement durable"}
                ],
                "order": 1,
                "is_visible": True
            },
            {
                "id": "home-about",
                "section_type": "image_text",
                "section_key": "about_preview",
                "eyebrow": "QUI NOUS SOMMES",
                "title": "Une expertise structurée au service de décisions éclairées",
                "content": """PEY Consultants Inc. est une firme québécoise de génie-conseil qui accompagne les organisations publiques et privées dans la réalisation de projets structurants. Au-delà de la conception technique, nous intervenons comme partenaire stratégique.

Notre approche repose sur l'analyse rigoureuse des données, une méthodologie éprouvée et une capacité à traduire la complexité technique en solutions concrètes, durables et adaptées aux réalités locales.""",
                "items": [
                    {"text": "Vision globale du territoire"},
                    {"text": "Maîtrise des cadres réglementaires"},
                    {"text": "Culture de précision et de responsabilité"},
                    {"text": "Recherche constante d'optimisation et d'innovation"}
                ],
                "image_url": "https://images.unsplash.com/photo-1581092160607-ee22621dd758?auto=format&fit=crop&w=800&q=80",
                "cta_text": "En savoir plus",
                "cta_link": "/a-propos",
                "order": 2,
                "is_visible": True,
                "custom_data": {"foundation_year": "2020"}
            },
            {
                "id": "home-values",
                "section_type": "cards",
                "section_key": "values",
                "eyebrow": "CE QUI NOUS GUIDE",
                "title": "Nos valeurs",
                "items": [
                    {
                        "icon": "Target",
                        "title": "Durabilité",
                        "description": "Principes de gestion durable de l'eau et d'adaptation climatique intégrés à chaque mandat."
                    },
                    {
                        "icon": "Lightbulb",
                        "title": "Excellence technique",
                        "description": "Expertise approfondie en hydraulique urbaine, modélisation et conception d'infrastructures."
                    },
                    {
                        "icon": "Users",
                        "title": "Collaboration",
                        "description": "Approche collaborative favorisant l'échange entre experts, partenaires et clients."
                    }
                ],
                "order": 3,
                "is_visible": True
            },
            {
                "id": "home-quote",
                "section_type": "quote",
                "section_key": "engagement_quote",
                "content": "Chez PEY Consultants, nous sommes convaincus qu'un environnement urbain résilient repose sur une gestion responsable, durable et innovante de l'eau.",
                "subtitle": "— NOTRE ENGAGEMENT",
                "order": 4,
                "is_visible": True
            },
            {
                "id": "home-cta",
                "section_type": "cta",
                "section_key": "bottom_cta",
                "title": "Prêt à démarrer votre projet?",
                "content": "Contactez notre équipe pour discuter de vos besoins en gestion des eaux et infrastructures durables.",
                "cta_text": "Nous contacter",
                "cta_link": "/contact",
                "cta_secondary_text": "Appelez-nous",
                "cta_secondary_link": "tel:+15145551234",
                "order": 5,
                "is_visible": True
            }
        ],
        "created_at": now,
        "updated_at": now
    }
    
    # About page content
    about_page = {
        "slug": "about",
        "title": "À propos",
        "meta_title": "À propos - PEY Consultants",
        "meta_description": "Découvrez PEY Consultants, firme québécoise de génie-conseil spécialisée en hydrologie urbaine et infrastructures durables.",
        "status": "publie",
        "sections": [
            {
                "id": "about-hero",
                "section_type": "hero",
                "section_key": "hero",
                "eyebrow": "NOTRE ADN",
                "title": "L'ingénierie hydraulique au cœur de notre identité",
                "content": "Chez PEY Consultants, notre ADN repose sur une conviction claire : la résilience des milieux urbains commence par une compréhension approfondie du comportement de l'eau.",
                "order": 0,
                "is_visible": True
            },
            {
                "id": "about-who",
                "section_type": "image_text",
                "section_key": "qui_nous_sommes",
                "eyebrow": "QUI NOUS SOMMES",
                "title": "Une expertise structurée au service de décisions éclairées",
                "content": """PEY Consultants Inc. est une firme québécoise de génie-conseil qui accompagne les organisations publiques et privées dans la réalisation de projets structurants.

Au-delà de la conception technique, nous intervenons comme partenaire stratégique, en apportant une compréhension approfondie des enjeux territoriaux, réglementaires et climatiques qui influencent la performance des infrastructures.

Notre approche repose sur l'analyse rigoureuse des données, une méthodologie éprouvée et une capacité à traduire la complexité technique en solutions concrètes, durables et adaptées aux réalités locales.""",
                "image_url": "https://images.unsplash.com/photo-1581092160607-ee22621dd758?auto=format&fit=crop&w=800&q=80",
                "order": 1,
                "is_visible": True
            },
            {
                "id": "about-mission",
                "section_type": "focus",
                "section_key": "mission",
                "title": "Notre mission",
                "content": """Contribuer à la résilience des collectivités en concevant des solutions d'ingénierie performantes, durables et responsables.

Chez PEY Consultants, nous développons des infrastructures adaptées aux réalités urbaines et climatiques actuelles, en assurant une gestion rigoureuse de l'eau et une optimisation durable des systèmes municipaux. Nous mettons notre expertise au service d'un aménagement réfléchi, sécuritaire et respectueux des ressources, afin de bâtir des milieux de vie durables pour les générations futures.""",
                "order": 2,
                "is_visible": True
            },
            {
                "id": "about-conviction",
                "section_type": "image_text",
                "section_key": "conviction",
                "eyebrow": "NOTRE CONVICTION",
                "title": "Chaque projet représente une opportunité d'améliorer durablement le territoire",
                "content": """Nous croyons qu'une infrastructure bien planifiée et scientifiquement validée permet de réduire les risques, d'optimiser les investissements publics et de renforcer la sécurité des collectivités.

Notre approche combine rigueur technique et analyse approfondie, innovation et amélioration continue, responsabilité environnementale, et vision à long terme.

Nous accompagnons nos clients vers des décisions éclairées et des solutions résilientes, adaptées aux défis croissants des milieux urbains.""",
                "image_url": "https://images.unsplash.com/photo-1504307651254-35680f356dfd?auto=format&fit=crop&w=800&q=80",
                "items": [
                    {"text": "Rigueur technique et analyse approfondie"},
                    {"text": "Innovation et amélioration continue"},
                    {"text": "Responsabilité environnementale"},
                    {"text": "Vision à long terme"}
                ],
                "order": 3,
                "is_visible": True
            },
            {
                "id": "about-engagement",
                "section_type": "quote",
                "section_key": "engagement",
                "content": "Chez PEY Consultants, nous sommes convaincus qu'un environnement urbain résilient repose sur une gestion responsable, durable et innovante de l'eau.",
                "subtitle": "— NOTRE ENGAGEMENT",
                "order": 4,
                "is_visible": True
            },
            {
                "id": "about-parcours",
                "section_type": "image_text",
                "section_key": "parcours",
                "eyebrow": "NOTRE PARCOURS",
                "title": "Depuis 2020",
                "content": """Fondée au Québec, PEY Consultants s'est spécialisée dans l'analyse et l'optimisation des systèmes hydrauliques urbains. Nous accompagnons les municipalités, institutions et promoteurs dans la planification et la conception de projets liés notamment à :

Notre croissance repose sur une combinaison de spécialisation technique, d'agilité organisationnelle et d'un engagement constant envers la qualité des livrables.""",
                "items": [
                    {"text": "La gestion des eaux pluviales et de ruissellement"},
                    {"text": "Le drainage durable des infrastructures routières et ferroviaires"},
                    {"text": "L'intégration d'infrastructures vertes"},
                    {"text": "L'évaluation et la valorisation des actifs municipaux"}
                ],
                "image_url": "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=800&q=80",
                "order": 5,
                "is_visible": True
            }
        ],
        "created_at": now,
        "updated_at": now
    }
    
    # Contact page content
    contact_page = {
        "slug": "contact",
        "title": "Contact",
        "meta_title": "Contactez-nous - PEY Consultants",
        "meta_description": "Contactez PEY Consultants pour vos projets en gestion des eaux et infrastructures durables au Québec.",
        "status": "publie",
        "sections": [
            {
                "id": "contact-hero",
                "section_type": "hero",
                "section_key": "hero",
                "eyebrow": "PARLONS DE VOTRE PROJET",
                "title": "Contactez-nous",
                "content": "Nous sommes à votre écoute pour discuter de vos projets et répondre à vos questions en gestion des eaux et infrastructures durables.",
                "order": 0,
                "is_visible": True
            },
            {
                "id": "contact-info",
                "section_type": "cards",
                "section_key": "contact_info",
                "title": "Coordonnées",
                "items": [
                    {
                        "icon": "MapPin",
                        "title": "Adresse",
                        "content": "Montréal, Québec, Canada"
                    },
                    {
                        "icon": "Mail",
                        "title": "Courriel",
                        "content": "info@peyconsultants.ca",
                        "href": "mailto:info@peyconsultants.ca"
                    },
                    {
                        "icon": "Clock",
                        "title": "Heures d'ouverture",
                        "content": "Lundi - Vendredi\n8h00 - 17h00"
                    }
                ],
                "order": 1,
                "is_visible": True
            }
        ],
        "created_at": now,
        "updated_at": now
    }
    
    # Services page content
    services_page = {
        "slug": "services",
        "title": "Services",
        "meta_title": "Nos expertises - PEY Consultants",
        "meta_description": "Découvrez nos services en ingénierie hydraulique, gestion des eaux, infrastructures durables et formations spécialisées.",
        "status": "publie",
        "sections": [
            {
                "id": "services-hero",
                "section_type": "hero",
                "section_key": "hero",
                "eyebrow": "EXPERTISE PLURIDISCIPLINAIRE",
                "title": "Une expertise spécialisée au service des infrastructures urbaines",
                "content": "PEY Consultants met à profit une expertise technique pointue en ingénierie municipale, avec une spécialisation reconnue en hydrologie urbaine, modélisation hydraulique et gestion intégrée de l'eau.",
                "order": 0,
                "is_visible": True
            },
            {
                "id": "services-focus",
                "section_type": "focus",
                "section_key": "focus_ruissellement",
                "eyebrow": "FOCUS",
                "title": "Gestion des eaux de ruissellement",
                "content": "La gestion des eaux de ruissellement constitue un pilier central de notre expertise. Qu'il s'agisse de milieux urbains ou ruraux, nos interventions couvrent l'ensemble du cycle de l'eau, incluant l'analyse hydrologique, la modélisation hydraulique, le drainage, l'assainissement et l'optimisation des réseaux.",
                "items": [
                    {
                        "icon": "Shield",
                        "title": "Approche préventive",
                        "subtitle": "Anticiper pour mieux protéger.",
                        "bullets": [
                            "Planification stratégique à l'échelle des bassins versants",
                            "Diagnostics hydrologiques et hydrauliques",
                            "Modélisation des scénarios de pluie de conception",
                            "Plans d'action et stratégies de mitigation"
                        ]
                    },
                    {
                        "icon": "Wrench",
                        "title": "Approche curative",
                        "subtitle": "Intervenir avec rigueur après les sinistres.",
                        "bullets": [
                            "Rapports techniques post-événement",
                            "Analyse des zones sinistrées et des défaillances",
                            "Évaluation des capacités résiduelles",
                            "Recommandations correctives durables"
                        ]
                    },
                    {
                        "icon": "Lightbulb",
                        "title": "Approche innovante",
                        "subtitle": "Innover pour mieux s'adapter.",
                        "bullets": [
                            "Recherche appliquée et développement méthodologique",
                            "Collaboration académique et technique",
                            "Formation des gestionnaires et professionnels",
                            "Intégration de solutions fondées sur la nature"
                        ]
                    }
                ],
                "custom_data": {
                    "objective": "Accompagner nos clients vers une gestion intégrée, structurée et résiliente des ressources en eau. Nous développons des solutions adaptées aux enjeux climatiques actuels, aux exigences réglementaires et aux réalités territoriales, afin de soutenir des collectivités plus sécuritaires et durables."
                },
                "order": 1,
                "is_visible": True
            },
            {
                "id": "services-formations",
                "section_type": "cards",
                "section_key": "formations_intro",
                "eyebrow": "FORMATIONS",
                "title": "Développer les compétences en gestion durable des eaux",
                "content": "PEY Consultants contribue activement au transfert de connaissances et au perfectionnement des professionnels œuvrant dans le domaine de l'ingénierie municipale et de la gestion des eaux pluviales.",
                "custom_data": {
                    "public_cible": [
                        "Ingénieurs civils et hydrauliques",
                        "Architectes et urbanistes",
                        "Gestionnaires municipaux",
                        "Professionnels impliqués dans des projets d'infrastructures publiques et privées"
                    ]
                },
                "order": 2,
                "is_visible": True
            }
        ],
        "created_at": now,
        "updated_at": now
    }
    
    # Projects page
    projects_page = {
        "slug": "projects",
        "title": "Projets",
        "meta_title": "Nos réalisations - PEY Consultants",
        "meta_description": "Découvrez nos projets en gestion des eaux et infrastructures durables au Québec et en Amérique du Nord.",
        "status": "publie",
        "sections": [
            {
                "id": "projects-hero",
                "section_type": "hero",
                "section_key": "hero",
                "eyebrow": "NOS RÉALISATIONS",
                "title": "Nos projets",
                "content": "Notre expertise concrétisée à travers nos réalisations au Québec et en Amérique du Nord.",
                "order": 0,
                "is_visible": True
            }
        ],
        "created_at": now,
        "updated_at": now
    }
    
    pages = [home_page, about_page, contact_page, services_page, projects_page]
    
    for page in pages:
        await db.cms_pages.replace_one(
            {"slug": page["slug"]},
            page,
            upsert=True
        )
    
    print(f"✓ {len(pages)} pages initialized")


async def main():
    print("\n=== Initialisation du contenu CMS PEY Consultants ===\n")
    
    await init_site_settings()
    await init_services()
    await init_formations()
    await init_public_projects()
    await init_partners()
    await init_pages()
    
    print("\n=== Initialisation terminée avec succès! ===\n")
    
    client.close()


if __name__ == "__main__":
    asyncio.run(main())
