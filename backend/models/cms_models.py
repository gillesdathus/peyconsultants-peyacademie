"""
CMS Models - Modèles Pydantic pour le système de gestion de contenu
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum


class ContentStatus(str, Enum):
    DRAFT = "brouillon"
    PUBLISHED = "publie"


class SectionType(str, Enum):
    HERO = "hero"
    TEXT = "text"
    CARDS = "cards"
    QUOTE = "quote"
    CTA = "cta"
    STATS = "stats"
    LIST = "list"
    IMAGE_TEXT = "image_text"
    FOCUS = "focus"


# ==================== Site Settings ====================

class SocialLinks(BaseModel):
    linkedin: Optional[str] = None
    facebook: Optional[str] = None
    twitter: Optional[str] = None
    instagram: Optional[str] = None


class SiteSettingsBase(BaseModel):
    company_name: str = "PEY Consultants Inc."
    tagline: str = "Experts en hydrologie urbaine et en conception d'infrastructures durables"
    phone: Optional[str] = None
    email: str = "info@peyconsultants.ca"
    address: str = "Montréal, Québec, Canada"
    footer_text: str = "Consortium d'ingénieurs spécialisé dans la gestion durable des eaux de ruissellement"
    copyright_text: str = "© {year} PEY Consultants inc. Tous droits réservés."
    developer_credit: str = "DG Solutions"
    developer_url: str = "https://www.dgsolutionscanada.com"
    social_links: SocialLinks = SocialLinks()
    logo_url: Optional[str] = None
    favicon_url: Optional[str] = None
    primary_cta_text: str = "Demander une soumission"
    secondary_cta_text: str = "Notre expertise"
    seo_title: str = "PEY Consultants - Ingénierie hydraulique et infrastructures durables"
    seo_description: str = "Firme d'ingénierie spécialisée en hydrologie urbaine, modélisation hydraulique et gestion durable des eaux pluviales au Québec."
    seo_keywords: List[str] = []


class SiteSettingsUpdate(SiteSettingsBase):
    pass


class SiteSettingsResponse(SiteSettingsBase):
    id: str
    updated_at: datetime


# ==================== Page Sections ====================

class PageSectionBase(BaseModel):
    section_type: SectionType
    section_key: str  # e.g., "hero", "about_preview", "services_preview"
    title: Optional[str] = None
    eyebrow: Optional[str] = None  # Small text above title
    subtitle: Optional[str] = None
    content: Optional[str] = None  # Rich text / HTML
    items: List[Dict[str, Any]] = []  # For cards, lists, stats
    image_url: Optional[str] = None
    background_image_url: Optional[str] = None
    cta_text: Optional[str] = None
    cta_link: Optional[str] = None
    cta_secondary_text: Optional[str] = None
    cta_secondary_link: Optional[str] = None
    order: int = 0
    is_visible: bool = True
    custom_data: Dict[str, Any] = {}


class PageSectionCreate(PageSectionBase):
    pass


class PageSectionUpdate(BaseModel):
    section_type: Optional[SectionType] = None
    title: Optional[str] = None
    eyebrow: Optional[str] = None
    subtitle: Optional[str] = None
    content: Optional[str] = None
    items: Optional[List[Dict[str, Any]]] = None
    image_url: Optional[str] = None
    background_image_url: Optional[str] = None
    cta_text: Optional[str] = None
    cta_link: Optional[str] = None
    cta_secondary_text: Optional[str] = None
    cta_secondary_link: Optional[str] = None
    order: Optional[int] = None
    is_visible: Optional[bool] = None
    custom_data: Optional[Dict[str, Any]] = None


class PageSectionResponse(PageSectionBase):
    id: str


# ==================== Pages ====================

class PageBase(BaseModel):
    slug: str  # e.g., "home", "about", "services"
    title: str
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    status: ContentStatus = ContentStatus.PUBLISHED


class PageCreate(PageBase):
    sections: List[PageSectionCreate] = []


class PageUpdate(BaseModel):
    title: Optional[str] = None
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    status: Optional[ContentStatus] = None


class PageResponse(PageBase):
    id: str
    sections: List[PageSectionResponse] = []
    created_at: datetime
    updated_at: datetime


# ==================== Services / Expertises ====================

class ServiceBase(BaseModel):
    title: str
    slug: str
    short_description: str
    full_description: Optional[str] = None
    icon: str = "Droplets"  # Lucide icon name
    image_url: Optional[str] = None
    bullet_points: List[str] = []
    objective: Optional[str] = None
    approaches: List[Dict[str, str]] = []  # {title, description}
    order: int = 0
    is_featured: bool = False
    status: ContentStatus = ContentStatus.PUBLISHED
    seo_title: Optional[str] = None
    seo_description: Optional[str] = None


class ServiceCreate(ServiceBase):
    pass


class ServiceUpdate(BaseModel):
    title: Optional[str] = None
    slug: Optional[str] = None
    short_description: Optional[str] = None
    full_description: Optional[str] = None
    icon: Optional[str] = None
    image_url: Optional[str] = None
    bullet_points: Optional[List[str]] = None
    objective: Optional[str] = None
    approaches: Optional[List[Dict[str, str]]] = None
    order: Optional[int] = None
    is_featured: Optional[bool] = None
    status: Optional[ContentStatus] = None
    seo_title: Optional[str] = None
    seo_description: Optional[str] = None


class ServiceResponse(ServiceBase):
    id: str
    created_at: datetime
    updated_at: datetime


# ==================== Formations ====================

class FormationBase(BaseModel):
    title: str
    slug: str
    short_intro: str
    description: Optional[str] = None
    learning_outcomes: List[str] = []
    collaborator: Optional[str] = None  # e.g., "Genium360"
    trainer_name: Optional[str] = None
    brochure_url: Optional[str] = None
    external_link: Optional[str] = None
    image_url: Optional[str] = None
    order: int = 0
    is_featured: bool = False
    status: ContentStatus = ContentStatus.PUBLISHED


class FormationCreate(FormationBase):
    pass


class FormationUpdate(BaseModel):
    title: Optional[str] = None
    slug: Optional[str] = None
    short_intro: Optional[str] = None
    description: Optional[str] = None
    learning_outcomes: Optional[List[str]] = None
    collaborator: Optional[str] = None
    trainer_name: Optional[str] = None
    brochure_url: Optional[str] = None
    external_link: Optional[str] = None
    image_url: Optional[str] = None
    order: Optional[int] = None
    is_featured: Optional[bool] = None
    status: Optional[ContentStatus] = None


class FormationResponse(FormationBase):
    id: str
    created_at: datetime
    updated_at: datetime


# ==================== Team Members ====================

class TeamMemberBase(BaseModel):
    name: str
    slug: str
    title: str  # Job title
    bio: Optional[str] = None
    expertise_tags: List[str] = []
    photo_url: Optional[str] = None
    email: Optional[str] = None
    linkedin: Optional[str] = None
    order: int = 0
    is_featured: bool = False
    status: ContentStatus = ContentStatus.PUBLISHED


class TeamMemberCreate(TeamMemberBase):
    pass


class TeamMemberUpdate(BaseModel):
    name: Optional[str] = None
    slug: Optional[str] = None
    title: Optional[str] = None
    bio: Optional[str] = None
    expertise_tags: Optional[List[str]] = None
    photo_url: Optional[str] = None
    email: Optional[str] = None
    linkedin: Optional[str] = None
    order: Optional[int] = None
    is_featured: Optional[bool] = None
    status: Optional[ContentStatus] = None


class TeamMemberResponse(TeamMemberBase):
    id: str
    created_at: datetime
    updated_at: datetime


# ==================== Public Projects ====================

class PublicProjectBase(BaseModel):
    title: str
    slug: str
    location: str
    category: str
    short_description: str
    full_description: Optional[str] = None
    image_url: Optional[str] = None
    gallery_images: List[str] = []
    client_name: Optional[str] = None
    year: Optional[int] = None
    services_used: List[str] = []
    order: int = 0
    is_featured: bool = False
    status: ContentStatus = ContentStatus.PUBLISHED


class PublicProjectCreate(PublicProjectBase):
    pass


class PublicProjectUpdate(BaseModel):
    title: Optional[str] = None
    slug: Optional[str] = None
    location: Optional[str] = None
    category: Optional[str] = None
    short_description: Optional[str] = None
    full_description: Optional[str] = None
    image_url: Optional[str] = None
    gallery_images: Optional[List[str]] = None
    client_name: Optional[str] = None
    year: Optional[int] = None
    services_used: Optional[List[str]] = None
    order: Optional[int] = None
    is_featured: Optional[bool] = None
    status: Optional[ContentStatus] = None


class PublicProjectResponse(PublicProjectBase):
    id: str
    created_at: datetime
    updated_at: datetime


# ==================== Media ====================

class MediaBase(BaseModel):
    filename: str
    original_filename: str
    file_type: str  # image, document, video
    mime_type: str
    file_size: int
    url: str
    alt_text: Optional[str] = None
    caption: Optional[str] = None
    folder: str = "general"


class MediaCreate(MediaBase):
    pass


class MediaResponse(MediaBase):
    id: str
    uploaded_at: datetime
    uploaded_by: str


# ==================== Partners ====================

class PartnerBase(BaseModel):
    name: str
    logo_url: Optional[str] = None
    website_url: Optional[str] = None
    order: int = 0
    is_visible: bool = True


class PartnerCreate(PartnerBase):
    pass


class PartnerUpdate(BaseModel):
    name: Optional[str] = None
    logo_url: Optional[str] = None
    website_url: Optional[str] = None
    order: Optional[int] = None
    is_visible: Optional[bool] = None


class PartnerResponse(PartnerBase):
    id: str
