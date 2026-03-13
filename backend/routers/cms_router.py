"""
CMS Router - API endpoints pour le système de gestion de contenu
"""
from fastapi import APIRouter, HTTPException, Depends, UploadFile, File, Query
from typing import List, Optional
from datetime import datetime, timezone
from bson import ObjectId
import uuid
import os
import logging

from database import db
from models.cms_models import (
    ContentStatus,
    SiteSettingsUpdate, SiteSettingsResponse,
    PageCreate, PageUpdate, PageResponse, PageSectionCreate, PageSectionUpdate, PageSectionResponse,
    ServiceCreate, ServiceUpdate, ServiceResponse,
    FormationCreate, FormationUpdate, FormationResponse,
    TeamMemberCreate, TeamMemberUpdate, TeamMemberResponse,
    PublicProjectCreate, PublicProjectUpdate, PublicProjectResponse,
    MediaCreate, MediaResponse,
    PartnerCreate, PartnerUpdate, PartnerResponse
)
from utils import get_current_user, require_roles

logger = logging.getLogger("pey-api.cms")

CMS_ALLOWED_ROLES = {"administrateur", "employe"}

def check_cms_access(current_user: dict):
    """Check if user has CMS access (admin or staff)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")

# Create CMS router
cms_router = APIRouter(prefix="/api/cms", tags=["CMS"])
cms_public_router = APIRouter(prefix="/api/public", tags=["Public Content"])

STORAGE_DIR = os.environ.get("STORAGE_DIR", "/app/uploads")
CMS_MEDIA_DIR = os.path.join(STORAGE_DIR, "cms")
os.makedirs(CMS_MEDIA_DIR, exist_ok=True)


def serialize_doc(doc):
    """Convert MongoDB document to JSON-serializable format"""
    if doc is None:
        return None
    doc["id"] = str(doc.pop("_id"))
    return doc


def serialize_docs(docs):
    """Convert list of MongoDB documents"""
    return [serialize_doc(doc) for doc in docs]


# ==================== SITE SETTINGS ====================

@cms_public_router.get("/settings", response_model=SiteSettingsResponse)
async def get_site_settings():
    """Get public site settings"""
    settings = await db.site_settings.find_one({"_id": "main"})
    if not settings:
        # Return defaults if not set
        settings = {
            "_id": "main",
            "company_name": "PEY Consultants Inc.",
            "tagline": "Experts en hydrologie urbaine et en conception d'infrastructures durables",
            "email": "info@peyconsultants.ca",
            "address": "Montréal, Québec, Canada",
            "footer_text": "Consortium d'ingénieurs spécialisé dans la gestion durable des eaux de ruissellement",
            "copyright_text": "© {year} PEY Consultants inc. Tous droits réservés.",
            "developer_credit": "DG Solutions",
            "developer_url": "https://www.dgsolutionscanada.com",
            "social_links": {},
            "primary_cta_text": "Demander une soumission",
            "secondary_cta_text": "Notre expertise",
            "seo_title": "PEY Consultants - Ingénierie hydraulique et infrastructures durables",
            "seo_description": "Firme d'ingénierie spécialisée en hydrologie urbaine",
            "seo_keywords": [],
            "updated_at": datetime.now(timezone.utc)
        }
    settings["id"] = "main"
    if "_id" in settings:
        del settings["_id"]
    return settings


@cms_router.put("/settings", response_model=SiteSettingsResponse)
async def update_site_settings(
    data: SiteSettingsUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update site settings (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    update_data = data.model_dump()
    update_data["updated_at"] = datetime.now(timezone.utc)
    
    await db.site_settings.update_one(
        {"_id": "main"},
        {"$set": update_data},
        upsert=True
    )
    
    settings = await db.site_settings.find_one({"_id": "main"})
    settings["id"] = "main"
    del settings["_id"]
    return settings


# ==================== PAGES ====================

@cms_public_router.get("/pages/{slug}", response_model=PageResponse)
async def get_public_page(slug: str):
    """Get a published page by slug"""
    page = await db.cms_pages.find_one({
        "slug": slug,
        "status": "publie"
    })
    if not page:
        raise HTTPException(status_code=404, detail="Page non trouvée")
    return serialize_doc(page)


@cms_router.get("/pages", response_model=List[PageResponse])
async def list_pages(current_user: dict = Depends(get_current_user)):
    """List all pages (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    pages = await db.cms_pages.find().sort("slug", 1).to_list(100)
    return serialize_docs(pages)


@cms_router.get("/pages/{slug}")
async def get_page_admin(slug: str, current_user: dict = Depends(get_current_user)):
    """Get page by slug (Admin)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    page = await db.cms_pages.find_one({"slug": slug})
    if not page:
        raise HTTPException(status_code=404, detail="Page non trouvée")
    return serialize_doc(page)


@cms_router.post("/pages", response_model=PageResponse)
async def create_page(
    data: PageCreate,
    current_user: dict = Depends(get_current_user)
):
    """Create a new page (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    existing = await db.cms_pages.find_one({"slug": data.slug})
    if existing:
        raise HTTPException(status_code=400, detail="Une page avec ce slug existe déjà")
    
    now = datetime.now(timezone.utc)
    page_data = data.model_dump()
    
    # Add IDs to sections
    for i, section in enumerate(page_data.get("sections", [])):
        section["id"] = str(uuid.uuid4())
    
    page_data["created_at"] = now
    page_data["updated_at"] = now
    
    result = await db.cms_pages.insert_one(page_data)
    page_data["id"] = str(result.inserted_id)
    return page_data


@cms_router.put("/pages/{slug}", response_model=PageResponse)
async def update_page(
    slug: str,
    data: PageUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update a page (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    page = await db.cms_pages.find_one({"slug": slug})
    if not page:
        raise HTTPException(status_code=404, detail="Page non trouvée")
    
    update_data = {k: v for k, v in data.model_dump().items() if v is not None}
    update_data["updated_at"] = datetime.now(timezone.utc)
    
    await db.cms_pages.update_one({"slug": slug}, {"$set": update_data})
    
    updated = await db.cms_pages.find_one({"slug": slug})
    return serialize_doc(updated)


@cms_router.put("/pages/{slug}/sections/{section_key}")
async def update_page_section(
    slug: str,
    section_key: str,
    data: PageSectionUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update a specific section of a page"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    page = await db.cms_pages.find_one({"slug": slug})
    if not page:
        raise HTTPException(status_code=404, detail="Page non trouvée")
    
    sections = page.get("sections", [])
    section_found = False
    
    for section in sections:
        if section.get("section_key") == section_key:
            update_dict = {k: v for k, v in data.model_dump().items() if v is not None}
            section.update(update_dict)
            section_found = True
            break
    
    if not section_found:
        raise HTTPException(status_code=404, detail="Section non trouvée")
    
    await db.cms_pages.update_one(
        {"slug": slug},
        {"$set": {"sections": sections, "updated_at": datetime.now(timezone.utc)}}
    )
    
    return {"message": "Section mise à jour"}


@cms_router.delete("/pages/{slug}")
async def delete_page(slug: str, current_user: dict = Depends(get_current_user)):
    """Delete a page (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    # Prevent deleting core pages
    if slug in ["home", "about", "services", "contact"]:
        raise HTTPException(status_code=400, detail="Impossible de supprimer une page principale")
    
    result = await db.cms_pages.delete_one({"slug": slug})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Page non trouvée")
    
    return {"message": "Page supprimée"}


# ==================== SERVICES / EXPERTISES ====================

@cms_public_router.get("/services", response_model=List[ServiceResponse])
async def get_public_services(featured_only: bool = False):
    """Get all published services"""
    query = {"status": "publie"}
    if featured_only:
        query["is_featured"] = True
    
    services = await db.cms_services.find(query).sort("order", 1).to_list(100)
    return serialize_docs(services)


@cms_public_router.get("/services/{slug}", response_model=ServiceResponse)
async def get_public_service(slug: str):
    """Get a published service by slug"""
    service = await db.cms_services.find_one({
        "slug": slug,
        "status": "publie"
    })
    if not service:
        raise HTTPException(status_code=404, detail="Service non trouvé")
    return serialize_doc(service)


@cms_router.get("/services", response_model=List[ServiceResponse])
async def list_services_admin(current_user: dict = Depends(get_current_user)):
    """List all services (Admin)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    services = await db.cms_services.find().sort("order", 1).to_list(100)
    return serialize_docs(services)


@cms_router.post("/services", response_model=ServiceResponse)
async def create_service(
    data: ServiceCreate,
    current_user: dict = Depends(get_current_user)
):
    """Create a new service (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    existing = await db.cms_services.find_one({"slug": data.slug})
    if existing:
        raise HTTPException(status_code=400, detail="Un service avec ce slug existe déjà")
    
    now = datetime.now(timezone.utc)
    service_data = data.model_dump()
    service_data["created_at"] = now
    service_data["updated_at"] = now
    
    result = await db.cms_services.insert_one(service_data)
    service_data["id"] = str(result.inserted_id)
    return service_data


@cms_router.put("/services/{service_id}", response_model=ServiceResponse)
async def update_service(
    service_id: str,
    data: ServiceUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update a service (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    service = await db.cms_services.find_one({"_id": ObjectId(service_id)})
    if not service:
        raise HTTPException(status_code=404, detail="Service non trouvé")
    
    update_data = {k: v for k, v in data.model_dump().items() if v is not None}
    update_data["updated_at"] = datetime.now(timezone.utc)
    
    await db.cms_services.update_one(
        {"_id": ObjectId(service_id)},
        {"$set": update_data}
    )
    
    updated = await db.cms_services.find_one({"_id": ObjectId(service_id)})
    return serialize_doc(updated)


@cms_router.delete("/services/{service_id}")
async def delete_service(service_id: str, current_user: dict = Depends(get_current_user)):
    """Delete a service (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    result = await db.cms_services.delete_one({"_id": ObjectId(service_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Service non trouvé")
    
    return {"message": "Service supprimé"}


# ==================== FORMATIONS ====================

@cms_public_router.get("/formations", response_model=List[FormationResponse])
async def get_public_formations(featured_only: bool = False):
    """Get all published formations"""
    query = {"status": "publie"}
    if featured_only:
        query["is_featured"] = True
    
    formations = await db.cms_formations.find(query).sort("order", 1).to_list(100)
    return serialize_docs(formations)


@cms_public_router.get("/formations/{slug}", response_model=FormationResponse)
async def get_public_formation(slug: str):
    """Get a published formation by slug"""
    formation = await db.cms_formations.find_one({
        "slug": slug,
        "status": "publie"
    })
    if not formation:
        raise HTTPException(status_code=404, detail="Formation non trouvée")
    return serialize_doc(formation)


@cms_router.get("/formations", response_model=List[FormationResponse])
async def list_formations_admin(current_user: dict = Depends(get_current_user)):
    """List all formations (Admin)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    formations = await db.cms_formations.find().sort("order", 1).to_list(100)
    return serialize_docs(formations)


@cms_router.post("/formations", response_model=FormationResponse)
async def create_formation(
    data: FormationCreate,
    current_user: dict = Depends(get_current_user)
):
    """Create a new formation (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    existing = await db.cms_formations.find_one({"slug": data.slug})
    if existing:
        raise HTTPException(status_code=400, detail="Une formation avec ce slug existe déjà")
    
    now = datetime.now(timezone.utc)
    formation_data = data.model_dump()
    formation_data["created_at"] = now
    formation_data["updated_at"] = now
    
    result = await db.cms_formations.insert_one(formation_data)
    formation_data["id"] = str(result.inserted_id)
    return formation_data


@cms_router.put("/formations/{formation_id}", response_model=FormationResponse)
async def update_formation(
    formation_id: str,
    data: FormationUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update a formation (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    formation = await db.cms_formations.find_one({"_id": ObjectId(formation_id)})
    if not formation:
        raise HTTPException(status_code=404, detail="Formation non trouvée")
    
    update_data = {k: v for k, v in data.model_dump().items() if v is not None}
    update_data["updated_at"] = datetime.now(timezone.utc)
    
    await db.cms_formations.update_one(
        {"_id": ObjectId(formation_id)},
        {"$set": update_data}
    )
    
    updated = await db.cms_formations.find_one({"_id": ObjectId(formation_id)})
    return serialize_doc(updated)


@cms_router.delete("/formations/{formation_id}")
async def delete_formation(formation_id: str, current_user: dict = Depends(get_current_user)):
    """Delete a formation (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    result = await db.cms_formations.delete_one({"_id": ObjectId(formation_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Formation non trouvée")
    
    return {"message": "Formation supprimée"}


# ==================== TEAM MEMBERS ====================

@cms_public_router.get("/team", response_model=List[TeamMemberResponse])
async def get_public_team(featured_only: bool = False):
    """Get all published team members"""
    query = {"status": "publie"}
    if featured_only:
        query["is_featured"] = True
    
    members = await db.cms_team.find(query).sort("order", 1).to_list(100)
    return serialize_docs(members)


@cms_public_router.get("/team/{slug}", response_model=TeamMemberResponse)
async def get_public_team_member(slug: str):
    """Get a published team member by slug"""
    member = await db.cms_team.find_one({
        "slug": slug,
        "status": "publie"
    })
    if not member:
        raise HTTPException(status_code=404, detail="Membre non trouvé")
    return serialize_doc(member)


@cms_router.get("/team", response_model=List[TeamMemberResponse])
async def list_team_admin(current_user: dict = Depends(get_current_user)):
    """List all team members (Admin)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    members = await db.cms_team.find().sort("order", 1).to_list(100)
    return serialize_docs(members)


@cms_router.post("/team", response_model=TeamMemberResponse)
async def create_team_member(
    data: TeamMemberCreate,
    current_user: dict = Depends(get_current_user)
):
    """Create a new team member (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    existing = await db.cms_team.find_one({"slug": data.slug})
    if existing:
        raise HTTPException(status_code=400, detail="Un membre avec ce slug existe déjà")
    
    now = datetime.now(timezone.utc)
    member_data = data.model_dump()
    member_data["created_at"] = now
    member_data["updated_at"] = now
    
    result = await db.cms_team.insert_one(member_data)
    member_data["id"] = str(result.inserted_id)
    return member_data


@cms_router.put("/team/{member_id}", response_model=TeamMemberResponse)
async def update_team_member(
    member_id: str,
    data: TeamMemberUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update a team member (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    member = await db.cms_team.find_one({"_id": ObjectId(member_id)})
    if not member:
        raise HTTPException(status_code=404, detail="Membre non trouvé")
    
    update_data = {k: v for k, v in data.model_dump().items() if v is not None}
    update_data["updated_at"] = datetime.now(timezone.utc)
    
    await db.cms_team.update_one(
        {"_id": ObjectId(member_id)},
        {"$set": update_data}
    )
    
    updated = await db.cms_team.find_one({"_id": ObjectId(member_id)})
    return serialize_doc(updated)


@cms_router.delete("/team/{member_id}")
async def delete_team_member(member_id: str, current_user: dict = Depends(get_current_user)):
    """Delete a team member (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    result = await db.cms_team.delete_one({"_id": ObjectId(member_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Membre non trouvé")
    
    return {"message": "Membre supprimé"}


# ==================== PUBLIC PROJECTS ====================

@cms_public_router.get("/projects", response_model=List[PublicProjectResponse])
async def get_public_projects(featured_only: bool = False, category: str = None):
    """Get all published public projects"""
    query = {"status": "publie"}
    if featured_only:
        query["is_featured"] = True
    if category:
        query["category"] = category
    
    projects = await db.cms_projects.find(query).sort("order", 1).to_list(100)
    return serialize_docs(projects)


@cms_public_router.get("/projects/{slug}", response_model=PublicProjectResponse)
async def get_public_project(slug: str):
    """Get a published project by slug"""
    project = await db.cms_projects.find_one({
        "slug": slug,
        "status": "publie"
    })
    if not project:
        raise HTTPException(status_code=404, detail="Projet non trouvé")
    return serialize_doc(project)


@cms_router.get("/projects", response_model=List[PublicProjectResponse])
async def list_projects_admin(current_user: dict = Depends(get_current_user)):
    """List all public projects (Admin)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    projects = await db.cms_projects.find().sort("order", 1).to_list(100)
    return serialize_docs(projects)


@cms_router.post("/projects", response_model=PublicProjectResponse)
async def create_public_project(
    data: PublicProjectCreate,
    current_user: dict = Depends(get_current_user)
):
    """Create a new public project (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    existing = await db.cms_projects.find_one({"slug": data.slug})
    if existing:
        raise HTTPException(status_code=400, detail="Un projet avec ce slug existe déjà")
    
    now = datetime.now(timezone.utc)
    project_data = data.model_dump()
    project_data["created_at"] = now
    project_data["updated_at"] = now
    
    result = await db.cms_projects.insert_one(project_data)
    project_data["id"] = str(result.inserted_id)
    return project_data


@cms_router.put("/projects/{project_id}", response_model=PublicProjectResponse)
async def update_public_project(
    project_id: str,
    data: PublicProjectUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update a public project (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    project = await db.cms_projects.find_one({"_id": ObjectId(project_id)})
    if not project:
        raise HTTPException(status_code=404, detail="Projet non trouvé")
    
    update_data = {k: v for k, v in data.model_dump().items() if v is not None}
    update_data["updated_at"] = datetime.now(timezone.utc)
    
    await db.cms_projects.update_one(
        {"_id": ObjectId(project_id)},
        {"$set": update_data}
    )
    
    updated = await db.cms_projects.find_one({"_id": ObjectId(project_id)})
    return serialize_doc(updated)


@cms_router.delete("/projects/{project_id}")
async def delete_public_project(project_id: str, current_user: dict = Depends(get_current_user)):
    """Delete a public project (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    result = await db.cms_projects.delete_one({"_id": ObjectId(project_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Projet non trouvé")
    
    return {"message": "Projet supprimé"}


# ==================== PARTNERS ====================

@cms_public_router.get("/partners", response_model=List[PartnerResponse])
async def get_public_partners():
    """Get all visible partners"""
    partners = await db.cms_partners.find({"is_visible": True}).sort("order", 1).to_list(100)
    return serialize_docs(partners)


@cms_router.get("/partners", response_model=List[PartnerResponse])
async def list_partners_admin(current_user: dict = Depends(get_current_user)):
    """List all partners (Admin)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    partners = await db.cms_partners.find().sort("order", 1).to_list(100)
    return serialize_docs(partners)


@cms_router.post("/partners", response_model=PartnerResponse)
async def create_partner(
    data: PartnerCreate,
    current_user: dict = Depends(get_current_user)
):
    """Create a new partner (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    partner_data = data.model_dump()
    result = await db.cms_partners.insert_one(partner_data)
    partner_data["id"] = str(result.inserted_id)
    return partner_data


@cms_router.put("/partners/{partner_id}", response_model=PartnerResponse)
async def update_partner(
    partner_id: str,
    data: PartnerUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update a partner (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    partner = await db.cms_partners.find_one({"_id": ObjectId(partner_id)})
    if not partner:
        raise HTTPException(status_code=404, detail="Partenaire non trouvé")
    
    update_data = {k: v for k, v in data.model_dump().items() if v is not None}
    
    await db.cms_partners.update_one(
        {"_id": ObjectId(partner_id)},
        {"$set": update_data}
    )
    
    updated = await db.cms_partners.find_one({"_id": ObjectId(partner_id)})
    return serialize_doc(updated)


@cms_router.delete("/partners/{partner_id}")
async def delete_partner(partner_id: str, current_user: dict = Depends(get_current_user)):
    """Delete a partner (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    result = await db.cms_partners.delete_one({"_id": ObjectId(partner_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Partenaire non trouvé")
    
    return {"message": "Partenaire supprimé"}


# ==================== MEDIA UPLOAD ====================

@cms_router.post("/media/upload", response_model=MediaResponse)
async def upload_media(
    file: UploadFile = File(...),
    folder: str = Query(default="general"),
    alt_text: str = Query(default=None),
    current_user: dict = Depends(get_current_user)
):
    """Upload a media file (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    # Validate file type
    allowed_types = ["image/jpeg", "image/png", "image/webp", "image/gif", "application/pdf"]
    if file.content_type not in allowed_types:
        raise HTTPException(status_code=400, detail="Type de fichier non autorisé")
    
    # Create folder if not exists
    folder_path = os.path.join(CMS_MEDIA_DIR, folder)
    os.makedirs(folder_path, exist_ok=True)
    
    # Generate unique filename
    ext = os.path.splitext(file.filename)[1]
    unique_filename = f"{uuid.uuid4()}{ext}"
    file_path = os.path.join(folder_path, unique_filename)
    
    # Save file
    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)
    
    # Determine file type
    file_type = "image" if file.content_type.startswith("image/") else "document"
    
    # Create media record
    media_data = {
        "filename": unique_filename,
        "original_filename": file.filename,
        "file_type": file_type,
        "mime_type": file.content_type,
        "file_size": len(content),
        "url": f"/api/public/media/file/{folder}/{unique_filename}",
        "alt_text": alt_text,
        "folder": folder,
        "uploaded_at": datetime.now(timezone.utc),
        "uploaded_by": current_user.get("id")
    }
    
    result = await db.cms_media.insert_one(media_data)
    media_data["id"] = str(result.inserted_id)
    if "_id" in media_data:
        del media_data["_id"]
    
    return media_data


@cms_router.get("/media", response_model=List[MediaResponse])
async def list_media(
    folder: str = Query(default=None),
    current_user: dict = Depends(get_current_user)
):
    """List all media files (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    query = {}
    if folder:
        query["folder"] = folder
    
    media = await db.cms_media.find(query).sort("uploaded_at", -1).to_list(500)
    return serialize_docs(media)


@cms_router.delete("/media/{media_id}")
async def delete_media(media_id: str, current_user: dict = Depends(get_current_user)):
    """Delete a media file (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    media = await db.cms_media.find_one({"_id": ObjectId(media_id)})
    if not media:
        raise HTTPException(status_code=404, detail="Média non trouvé")
    
    # Delete file from disk
    file_path = os.path.join(CMS_MEDIA_DIR, media["folder"], media["filename"])
    if os.path.exists(file_path):
        os.remove(file_path)
    
    # Delete record
    await db.cms_media.delete_one({"_id": ObjectId(media_id)})
    
    return {"message": "Média supprimé"}


# ==================== MEDIA FILE SERVING ====================

from fastapi.responses import FileResponse as FastAPIFileResponse

@cms_public_router.get("/media/file/{folder}/{filename}")
async def serve_media_file(folder: str, filename: str):
    """Serve a media file publicly"""
    file_path = os.path.join(CMS_MEDIA_DIR, folder, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Fichier non trouvé")
    
    import mimetypes
    content_type = mimetypes.guess_type(file_path)[0] or "application/octet-stream"
    return FastAPIFileResponse(path=file_path, media_type=content_type)


# ==================== BULK OPERATIONS ====================

@cms_router.put("/services/reorder")
async def reorder_services(
    order_data: List[dict],  # [{"id": "xxx", "order": 0}, ...]
    current_user: dict = Depends(get_current_user)
):
    """Reorder services (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    for item in order_data:
        await db.cms_services.update_one(
            {"_id": ObjectId(item["id"])},
            {"$set": {"order": item["order"]}}
        )
    
    return {"message": "Ordre mis à jour"}


@cms_router.put("/formations/reorder")
async def reorder_formations(
    order_data: List[dict],
    current_user: dict = Depends(get_current_user)
):
    """Reorder formations (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    for item in order_data:
        await db.cms_formations.update_one(
            {"_id": ObjectId(item["id"])},
            {"$set": {"order": item["order"]}}
        )
    
    return {"message": "Ordre mis à jour"}


@cms_router.put("/team/reorder")
async def reorder_team(
    order_data: List[dict],
    current_user: dict = Depends(get_current_user)
):
    """Reorder team members (Admin only)"""
    if current_user.get("role") not in CMS_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    for item in order_data:
        await db.cms_team.update_one(
            {"_id": ObjectId(item["id"])},
            {"$set": {"order": item["order"]}}
        )
    
    return {"message": "Ordre mis à jour"}
