"""
PEY aCADemie - Seed script from official catalogue
Populates the database with 10 courses, 3 categories, and 1 instructor
"""
import asyncio
from datetime import datetime, timezone
from database import db

now = lambda: datetime.now(timezone.utc)

INSTRUCTOR = {
    "name": "Berenger Ypou",
    "slug": "berenger-ypou",
    "title": "Ing., M.Sc.A.",
    "bio": "Ingenieur civil specialiste en hydrologie et hydraulique urbaine. President de PEY Consultants et charge de cours a Polytechnique Montreal.",
    "organization": "PEY Consultants",
    "expertise_areas": ["Hydrologie", "Hydraulique urbaine", "Gestion des eaux pluviales", "Modelisation PCSWMM"],
    "photo_url": None,
    "email": None,
    "linkedin": None,
    "order": 0,
    "is_active": True,
    "created_at": now(),
}

CATEGORIES = [
    {"name": "Hydrologie", "slug": "hydrologie", "description": "Formations en hydrologie appliquee et transformation pluie-ruissellement", "icon": "Droplets", "order": 0, "is_active": True, "created_at": now()},
    {"name": "Hydraulique urbaine", "slug": "hydraulique-urbaine", "description": "Formations en conception et analyse des reseaux de drainage urbain", "icon": "Network", "order": 1, "is_active": True, "created_at": now()},
    {"name": "Gestion des eaux pluviales", "slug": "gestion-eaux-pluviales", "description": "Formations en gestion durable et traditionnelle des eaux pluviales", "icon": "CloudRain", "order": 2, "is_active": True, "created_at": now()},
]

def make_training(order, title, slug, short_desc, full_desc, objectives, outline_items, audience, duration, duration_hours, price, cat_slug, materials=None, certification=None):
    return {
        "title": title,
        "slug": slug,
        "short_description": short_desc,
        "full_description": full_desc,
        "objectives": objectives,
        "target_audience": audience,
        "prerequisites": None,
        "training_materials": materials or "Notes de cours detaillees incluant les principes theoriques et des exemples d'application. Supports visuels utilises durant la formation (presentations, schemas techniques, graphiques hydrologiques). Exemples de projets reels issus de projets municipaux et d'etudes d'ingenierie. Modeles hydrologiques ou hydrauliques pour illustrer les concepts presentes.",
        "duration": duration,
        "duration_hours": duration_hours,
        "language": "Francais",
        "mode": "distance",
        "price": price,
        "promo_price": None,
        "image_url": None,
        "category_slug": cat_slug,
        "instructor_ids": [],
        "outline": outline_items,
        "certification": certification or "Attestation de participation pour formation continue OIQ",
        "is_featured": order < 3,
        "status": "publie",
        "seo_title": None,
        "seo_description": None,
        "order": order,
        "created_at": now(),
        "updated_at": now(),
    }

TRAININGS = [
    make_training(0,
        "Reglement 20-030 de la Ville de Montreal : Gestion des eaux pluviales",
        "reglement-20-030-montreal",
        "Comprendre le cadre reglementaire entourant la gestion des eaux pluviales a Montreal et le role du reglement 20-030.",
        "Formation complete sur le reglement 20-030 de la Ville de Montreal encadrant la gestion des eaux pluviales dans les projets de developpement et de reamenagement urbain.",
        [
            "Comprendre en profondeur le cadre reglementaire entourant la gestion des eaux pluviales a Montreal et le role du reglement 20-030 dans l'analyse des projets de developpement et reamenagement urbain.",
            "Identifier les projets assujettis au reglement et interpreter correctement les exigences techniques liees au controle des debits, a la gestion des surverses et a la qualite des eaux pluviales.",
            "Etre en mesure de preparer un dossier technique complet pour obtenir l'autorisation de la Ville de Montreal pour un projet de developpement.",
            "Comprendre les interactions entre les exigences reglementaires et la conception hydrologique et hydraulique des infrastructures.",
        ],
        [
            {"title": "Contexte reglementaire", "items": [
                {"title": "Presentation detaillee du contexte reglementaire ayant mene a l'adoption du reglement 20-030", "description": "Enjeux lies a la gestion des eaux pluviales dans les grandes villes", "duration": None, "order": 0},
                {"title": "Analyse des criteres d'applicabilite et des seuils reglementaires", "description": "Determiner si un projet doit etre soumis au reglement", "duration": None, "order": 1},
                {"title": "Processus administratif d'approbation des projets aupres de la Ville", "description": "Etapes de validation technique", "duration": None, "order": 2},
                {"title": "Presentation du formulaire FGE et des outils d'analyse", "description": "Outils utilises par les services municipaux", "duration": None, "order": 3},
            ], "order": 0},
            {"title": "Exigences techniques et application", "items": [
                {"title": "Analyse detaillee des articles techniques du reglement", "description": "Exigences liees au controle des debits et a la gestion des surverses", "duration": None, "order": 0},
                {"title": "Contenu technique d'un dossier de demande", "description": "Modelisation hydraulique, plans civils et fiches techniques", "duration": None, "order": 1},
                {"title": "Etude de cas illustrant l'application du reglement", "description": "Projet reel", "duration": None, "order": 2},
                {"title": "Atelier pratique d'analyse de conformite hydraulique", "description": "Application pratique", "duration": None, "order": 3},
            ], "order": 1},
        ],
        "Ingenieurs civils, Urbanistes, Architectes, Professionnels municipaux, Promoteurs immobiliers",
        "1 jour (7 heures)", 7, 700.0, "gestion-eaux-pluviales"
    ),
    make_training(1,
        "Gestion durable des eaux pluviales et infrastructures vertes (Niveau 1)",
        "gestion-durable-eaux-pluviales-niveau-1",
        "Principes de la gestion durable des eaux pluviales et des approches de developpement a faible impact (LID).",
        "Formation sur les principes de la gestion durable des eaux pluviales, l'importance de reproduire le cycle hydrologique naturel en milieu urbanise et les approches de developpement a faible impact.",
        [
            "Comprendre les principes de la gestion durable des eaux pluviales et l'importance de reproduire le cycle hydrologique naturel en milieu urbanise.",
            "Identifier les pratiques de gestion optimales (PGO) et les approches de developpement a faible impact (LID).",
        ],
        [
            {"title": "Cycle hydrologique et LID", "items": [
                {"title": "Presentation du cycle hydrologique urbain", "description": "Impacts de l'impermeabilisation des surfaces sur les volumes et debits de ruissellement", "duration": None, "order": 0},
                {"title": "Introduction aux principes de developpement a faible impact", "description": "Controle a la source des eaux pluviales", "duration": None, "order": 1},
                {"title": "Analyse detaillee des infrastructures vertes", "description": "Jardins de pluie, noues vegetalisees, tranchees d'infiltration, pavages permeables", "duration": None, "order": 2},
                {"title": "Criteres de conception hydrologique et hydraulique", "description": "Systemes de gestion durable", "duration": None, "order": 3},
            ], "order": 0},
        ],
        "Ingenieurs civils, Urbanistes, Architectes paysagistes, Municipalites, Consultants en environnement",
        "1 jour (7 heures)", 7, 700.0, "gestion-eaux-pluviales"
    ),
    make_training(2,
        "Gestion durable des eaux pluviales et infrastructures vertes (Niveau 2)",
        "gestion-durable-eaux-pluviales-niveau-2",
        "Niveau avance : evaluation, integration et maintenance des infrastructures vertes en climat nordique.",
        "Formation avancee sur l'evaluation des avantages, limites et conditions de mise en oeuvre des infrastructures vertes dans le contexte nord-americain.",
        [
            "Evaluer les avantages, les limites et les conditions de mise en oeuvre des infrastructures vertes dans le contexte nord-americain.",
            "Etre capable d'integrer ces approches dans des projets de developpement urbain.",
        ],
        [
            {"title": "Integration et maintenance", "items": [
                {"title": "Enjeux de maintenance et de performance des infrastructures vertes en climat nordique", "description": None, "duration": None, "order": 0},
                {"title": "Analyse de projets municipaux ayant integre des solutions de gestion durable", "description": None, "duration": None, "order": 1},
                {"title": "Atelier pratique de conception d'un systeme de gestion durable des eaux pluviales", "description": None, "duration": None, "order": 2},
            ], "order": 0},
        ],
        "Ingenieurs civils, Urbanistes, Architectes paysagistes, Municipalites, Consultants en environnement",
        "1 jour (7 heures)", 7, 700.0, "gestion-eaux-pluviales"
    ),
    make_training(3,
        "Defis et perspectives d'optimisation des systemes de gestion traditionnelle des eaux pluviales et reseaux urbains",
        "gestion-traditionnelle-eaux-pluviales",
        "Conception, analyse et optimisation des reseaux de drainage urbain traditionnels face aux changements climatiques.",
        "Formation sur les principes de conception historique des reseaux de drainage urbain, les impacts de l'urbanisation et les strategies d'optimisation et de modernisation des infrastructures.",
        [
            "Comprendre les principes de conception historique des reseaux de drainage urbain.",
            "Analyser les impacts de l'urbanisation sur les debits de ruissellement et la capacite hydraulique des reseaux existants.",
            "Identifier des strategies d'optimisation et de modernisation des infrastructures de drainage.",
            "Comprendre les enjeux lies aux changements climatiques et a l'intensification des evenements pluvieux.",
        ],
        [
            {"title": "Fondamentaux des reseaux urbains", "items": [
                {"title": "Introduction a l'hydrologie urbaine et le role des reseaux de drainage", "description": None, "duration": None, "order": 0},
                {"title": "Types de reseaux : separatif, unitaire et pseudo-separatif", "description": None, "duration": None, "order": 1},
                {"title": "Principes de dimensionnement hydraulique des conduites et ouvrages", "description": None, "duration": None, "order": 2},
                {"title": "Analyse des bassins de retention et systemes de controle des debits", "description": None, "duration": None, "order": 3},
            ], "order": 0},
            {"title": "Optimisation et adaptation climatique", "items": [
                {"title": "Impact de l'urbanisation et de l'impermeabilisation des surfaces", "description": None, "duration": None, "order": 0},
                {"title": "Strategies d'adaptation des reseaux existants face aux changements climatiques", "description": None, "duration": None, "order": 1},
                {"title": "Etude de cas municipale : analyse d'un reseau de drainage existant", "description": None, "duration": None, "order": 2},
            ], "order": 1},
        ],
        "Ingenieurs civils, Professionnels municipaux, Consultants, Gestionnaires d'infrastructure",
        "1 jour (7 heures)", 7, 700.0, "hydraulique-urbaine"
    ),
    make_training(4,
        "PCSWMM Initiation : Modelisation hydrologique et hydraulique",
        "pcswmm-initiation",
        "Apprendre a creer un modele hydrologique dans le logiciel PCSWMM et a simuler les ecoulements dans les reseaux.",
        "Formation d'initiation a la modelisation hydrologique et hydraulique avec le logiciel PCSWMM. Apprenez a creer un modele, integrer des donnees pluviometriques et analyser la performance des infrastructures.",
        [
            "Comprendre les principes fondamentaux de la modelisation hydrologique appliquee aux bassins versants urbains.",
            "Apprendre a creer un modele hydrologique dans le logiciel PCSWMM.",
            "Integrer des donnees pluviometriques et simuler les ecoulements dans les reseaux.",
            "Analyser la performance hydraulique des infrastructures existantes.",
        ],
        [
            {"title": "Jour 1 - Fondamentaux et prise en main", "items": [
                {"title": "Introduction aux concepts de modelisation hydrologique et hydraulique", "description": None, "duration": None, "order": 0},
                {"title": "Presentation de l'environnement de travail du logiciel PCSWMM", "description": None, "duration": None, "order": 1},
                {"title": "Creation d'un projet et organisation des fichiers de modelisation", "description": None, "duration": None, "order": 2},
                {"title": "Importation des donnees spatiales et georeferencement du projet", "description": None, "duration": None, "order": 3},
            ], "order": 0},
            {"title": "Jour 2 - Simulation et analyse", "items": [
                {"title": "Delimitation des bassins versants et parametrisation hydrologique", "description": None, "duration": None, "order": 0},
                {"title": "Integration des donnees pluviometriques et simulation d'evenements", "description": None, "duration": None, "order": 1},
                {"title": "Analyse des resultats de simulation et interpretation des hydrogrammes", "description": None, "duration": None, "order": 2},
            ], "order": 1},
        ],
        "Ingenieurs civils, Hydrologues, Municipalites, Consultants",
        "2 jours (14 heures)", 14, 900.0, "hydrologie"
    ),
    make_training(5,
        "PCSWMM Avance : Analyse et conception des reseaux pluviaux",
        "pcswmm-avance",
        "Approfondir l'utilisation de PCSWMM pour l'analyse hydraulique et le dimensionnement des reseaux pluviaux.",
        "Formation avancee sur l'utilisation de PCSWMM pour l'analyse hydraulique des reseaux pluviaux, le dimensionnement des infrastructures et l'evaluation des risques d'inondation.",
        [
            "Approfondir l'utilisation de PCSWMM pour l'analyse hydraulique des reseaux pluviaux.",
            "Dimensionner des infrastructures hydrauliques telles que des bassins de retention et des conduites.",
            "Analyser les risques d'inondation et la performance des infrastructures vertes.",
        ],
        [
            {"title": "Jour 1 - Analyse avancee", "items": [
                {"title": "Analyse detaillee des hydrogrammes et des resultats de simulation", "description": None, "duration": None, "order": 0},
                {"title": "Dimensionnement des reseaux pluviaux et analyse de leur capacite hydraulique", "description": None, "duration": None, "order": 1},
                {"title": "Conception et optimisation des bassins de retention", "description": None, "duration": None, "order": 2},
                {"title": "Evaluation de l'efficacite des infrastructures vertes (LID)", "description": None, "duration": None, "order": 3},
            ], "order": 0},
            {"title": "Jour 2 - Modelisation avancee", "items": [
                {"title": "Modelisation des PGO ou LID", "description": None, "duration": None, "order": 0},
                {"title": "Modelisation des regles de controle et dispositifs de regulation", "description": None, "duration": None, "order": 1},
                {"title": "Simulation des stations de pompage et analyse de scenarios", "description": None, "duration": None, "order": 2},
            ], "order": 1},
        ],
        "Ingenieurs civils, Modelisateurs, Municipalites, Consultants",
        "2 jours (14 heures)", 14, 900.0, "hydrologie"
    ),
    make_training(6,
        "Inspection des systemes de gestion des eaux pluviales",
        "inspection-systemes-eaux-pluviales",
        "Apprendre a lire les plans civils, identifier les composantes d'un systeme de gestion des eaux pluviales et mener une inspection technique.",
        "Formation sur la lecture et l'interpretation des plans civils et de drainage, l'identification des composantes des systemes de gestion des eaux pluviales et la conduite d'inspections techniques.",
        [
            "Apprendre a interpreter correctement les plans civils et les plans de drainage.",
            "Identifier les principales composantes d'un systeme de gestion des eaux pluviales.",
            "Mener une inspection technique des ouvrages hydrauliques.",
        ],
        [
            {"title": "Lecture de plans et inspection", "items": [
                {"title": "Introduction aux systemes de gestion des eaux pluviales", "description": None, "duration": None, "order": 0},
                {"title": "Lecture et interpretation des plans civils et profils de conduites", "description": None, "duration": None, "order": 1},
                {"title": "Identification des bassins de retention et ouvrages de controle", "description": None, "duration": None, "order": 2},
                {"title": "Analyse des fiches techniques des equipements hydrauliques", "description": None, "duration": None, "order": 3},
                {"title": "Utilisation de formulaires d'inspection", "description": "Verification de la conformite des ouvrages", "duration": None, "order": 4},
                {"title": "Atelier pratique base sur l'analyse d'un projet reel", "description": None, "duration": None, "order": 5},
            ], "order": 0},
        ],
        "Inspecteurs municipaux, Ingenieurs civils, Techniciens en genie civil",
        "1 jour (7 heures)", 7, 700.0, "gestion-eaux-pluviales"
    ),
    make_training(7,
        "Modelisation et analyse hydraulique des systemes de pompage",
        "modelisation-systemes-pompage",
        "Comprendre le fonctionnement hydraulique des stations de pompage et modeliser les systemes dans des modeles hydrauliques.",
        "Formation sur le fonctionnement hydraulique des stations de pompage, l'analyse des courbes de performance des pompes et la modelisation des systemes de pompage.",
        [
            "Comprendre le fonctionnement hydraulique des stations de pompage.",
            "Analyser les courbes de performance des pompes.",
            "Modeliser des systemes de pompage dans des modeles hydrauliques.",
        ],
        [
            {"title": "Stations de pompage et modelisation", "items": [
                {"title": "Presentation des composantes d'une station de pompage", "description": None, "duration": None, "order": 0},
                {"title": "Analyse des fiches techniques des fabricants", "description": None, "duration": None, "order": 1},
                {"title": "Interpretation des courbes de pompage", "description": None, "duration": None, "order": 2},
                {"title": "Modelisation hydraulique des systemes de pompage", "description": None, "duration": None, "order": 3},
                {"title": "Analyse de performance et validation des configurations hydrauliques", "description": None, "duration": None, "order": 4},
                {"title": "Etudes de cas et atelier pratique", "description": None, "duration": None, "order": 5},
            ], "order": 0},
        ],
        "Ingenieurs hydrauliciens, Techniciens, Consultants",
        "1 jour (7 heures)", 7, 700.0, "hydraulique-urbaine"
    ),
    make_training(8,
        "Modelisation et analyse des systemes de gestion de la qualite des rejets pluviaux",
        "qualite-rejets-pluviaux",
        "Comprendre les enjeux lies a la qualite des eaux pluviales et dimensionner des systemes de gestion de la qualite.",
        "Formation sur les enjeux lies a la qualite des eaux pluviales, les technologies de traitement et le dimensionnement des systemes de gestion de la qualite des rejets.",
        [
            "Comprendre les enjeux lies a la qualite des eaux pluviales.",
            "Identifier les technologies de traitement des eaux pluviales.",
            "Dimensionner des systemes de gestion de la qualite.",
        ],
        [
            {"title": "Qualite des eaux et traitement", "items": [
                {"title": "Introduction aux contaminants presents dans les eaux pluviales", "description": None, "duration": None, "order": 0},
                {"title": "Presentation du cadre reglementaire et des exigences de traitement", "description": None, "duration": None, "order": 1},
                {"title": "Analyse des technologies de traitement", "description": "Separateurs hydrodynamiques, filtration et bioretention", "duration": None, "order": 2},
                {"title": "Dimensionnement des systemes de traitement des eaux pluviales", "description": None, "duration": None, "order": 3},
                {"title": "Analyse de la performance des systemes et etudes de cas", "description": None, "duration": None, "order": 4},
            ], "order": 0},
        ],
        "Ingenieurs civils, Consultants en environnement, Municipalites",
        "1 jour (7 heures)", 7, 700.0, "gestion-eaux-pluviales"
    ),
    make_training(9,
        "Transformation de la pluie en ruissellement : hydrologie appliquee",
        "transformation-pluie-ruissellement",
        "Comprendre les processus hydrologiques transformant les precipitations en ruissellement et estimer les debits de conception.",
        "Formation en hydrologie appliquee couvrant les processus hydrologiques de transformation de la pluie en ruissellement, l'analyse de la reponse hydrologique d'un bassin versant et l'estimation des debits.",
        [
            "Comprendre les processus hydrologiques transformant les precipitations en ruissellement.",
            "Analyser la reponse hydrologique d'un bassin versant.",
            "Estimer les debits de ruissellement utilises dans la conception des infrastructures.",
        ],
        [
            {"title": "Hydrologie appliquee", "items": [
                {"title": "Presentation du cycle hydrologique et des processus d'infiltration", "description": None, "duration": None, "order": 0},
                {"title": "Analyse du role du bassin versant dans la transformation pluie-debit", "description": None, "duration": None, "order": 1},
                {"title": "Interpretation des hyetogrammes et des hydrogrammes", "description": None, "duration": None, "order": 2},
                {"title": "Presentation de la methode rationnelle et des courbes IDF", "description": None, "duration": None, "order": 3},
                {"title": "Analyse du temps de concentration et son influence sur les debits de pointe", "description": None, "duration": None, "order": 4},
            ], "order": 0},
        ],
        "Ingenieurs civils, Hydrologues, Urbanistes",
        "1 jour (7 heures)", 7, 700.0, "hydrologie"
    ),
]


async def seed_academy():
    """Seed academy data from official PEY catalogue"""
    print("=== Seeding PEY aCADemie from official catalogue ===")

    # Clear old data
    await db.academy_categories.delete_many({})
    await db.academy_instructors.delete_many({})
    await db.academy_trainings.delete_many({})
    print("Cleared existing academy data")

    # Seed categories
    cat_map = {}
    for cat in CATEGORIES:
        result = await db.academy_categories.insert_one(cat)
        cat_map[cat["slug"]] = str(result.inserted_id)
        print(f"  Category: {cat['name']}")

    # Seed instructor
    result = await db.academy_instructors.insert_one(INSTRUCTOR)
    instructor_id = str(result.inserted_id)
    print(f"  Instructor: {INSTRUCTOR['name']}")

    # Seed trainings
    for t in TRAININGS:
        cat_slug = t.pop("category_slug")
        t["category_id"] = cat_map.get(cat_slug, "")
        t["instructor_ids"] = [instructor_id]
        await db.academy_trainings.insert_one(t)
        print(f"  Training: {t['title']}")

    print(f"\n=== Seed complete: {len(CATEGORIES)} categories, 1 instructor, {len(TRAININGS)} trainings ===")


if __name__ == "__main__":
    asyncio.run(seed_academy())
