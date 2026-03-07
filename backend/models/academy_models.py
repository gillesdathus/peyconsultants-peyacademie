"""
PEY aCADemie - Pydantic Models
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime, timezone
from enum import Enum


# ==================== Enums ====================
class TrainingMode(str, Enum):
    PRESENTIEL = "presentiel"
    DISTANCE = "distance"
    HYBRIDE = "hybride"

class TrainingStatus(str, Enum):
    PUBLIE = "publie"
    BROUILLON = "brouillon"
    ARCHIVE = "archive"

class RegistrationStatus(str, Enum):
    PENDING = "pending"
    PAID = "paid"
    AWAITING_CONTACT = "awaiting_contact"
    CONTACTED = "contacted"
    SCHEDULED = "scheduled"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class PaymentStatus(str, Enum):
    INITIATED = "initiated"
    PENDING = "pending"
    PAID = "paid"
    FAILED = "failed"
    REFUNDED = "refunded"
    EXPIRED = "expired"


# ==================== Categories ====================
class CategoryBase(BaseModel):
    name: str
    slug: str
    description: Optional[str] = None
    icon: Optional[str] = None
    order: int = 0
    is_active: bool = True

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    slug: Optional[str] = None
    description: Optional[str] = None
    icon: Optional[str] = None
    order: Optional[int] = None
    is_active: Optional[bool] = None

class CategoryResponse(CategoryBase):
    id: str
    created_at: datetime


# ==================== Instructors ====================
class InstructorBase(BaseModel):
    name: str
    slug: str
    title: Optional[str] = None
    bio: Optional[str] = None
    photo_url: Optional[str] = None
    expertise_areas: List[str] = []
    email: Optional[str] = None
    linkedin: Optional[str] = None
    order: int = 0
    is_active: bool = True

class InstructorCreate(InstructorBase):
    pass

class InstructorUpdate(BaseModel):
    name: Optional[str] = None
    slug: Optional[str] = None
    title: Optional[str] = None
    bio: Optional[str] = None
    photo_url: Optional[str] = None
    expertise_areas: Optional[List[str]] = None
    email: Optional[str] = None
    linkedin: Optional[str] = None
    order: Optional[int] = None
    is_active: Optional[bool] = None

class InstructorResponse(InstructorBase):
    id: str
    created_at: datetime


# ==================== Training Outline ====================
class OutlineItem(BaseModel):
    title: str
    description: Optional[str] = None
    duration: Optional[str] = None
    order: int = 0

class OutlineSection(BaseModel):
    title: str
    items: List[OutlineItem] = []
    order: int = 0


# ==================== Trainings ====================
class TrainingBase(BaseModel):
    title: str
    slug: str
    short_description: Optional[str] = None
    full_description: Optional[str] = None
    objectives: List[str] = []
    target_audience: Optional[str] = None
    prerequisites: Optional[str] = None
    duration: Optional[str] = None
    language: str = "Francais"
    mode: TrainingMode = TrainingMode.PRESENTIEL
    price: float = 0.0
    promo_price: Optional[float] = None
    image_url: Optional[str] = None
    category_id: Optional[str] = None
    instructor_ids: List[str] = []
    outline: List[OutlineSection] = []
    is_featured: bool = False
    status: TrainingStatus = TrainingStatus.PUBLIE
    seo_title: Optional[str] = None
    seo_description: Optional[str] = None
    order: int = 0

class TrainingCreate(TrainingBase):
    pass

class TrainingUpdate(BaseModel):
    title: Optional[str] = None
    slug: Optional[str] = None
    short_description: Optional[str] = None
    full_description: Optional[str] = None
    objectives: Optional[List[str]] = None
    target_audience: Optional[str] = None
    prerequisites: Optional[str] = None
    duration: Optional[str] = None
    language: Optional[str] = None
    mode: Optional[TrainingMode] = None
    price: Optional[float] = None
    promo_price: Optional[float] = None
    image_url: Optional[str] = None
    category_id: Optional[str] = None
    instructor_ids: Optional[List[str]] = None
    outline: Optional[List[OutlineSection]] = None
    is_featured: Optional[bool] = None
    status: Optional[TrainingStatus] = None
    seo_title: Optional[str] = None
    seo_description: Optional[str] = None
    order: Optional[int] = None

class TrainingResponse(TrainingBase):
    id: str
    created_at: datetime
    updated_at: datetime


# ==================== Registrations ====================
class RegistrationBase(BaseModel):
    training_id: str
    name: str
    email: str
    phone: Optional[str] = None
    company: Optional[str] = None
    job_title: Optional[str] = None
    num_participants: int = 1
    preferred_mode: Optional[TrainingMode] = None
    preferred_dates: Optional[str] = None
    comments: Optional[str] = None
    status: RegistrationStatus = RegistrationStatus.PENDING
    payment_session_id: Optional[str] = None
    amount_paid: float = 0.0

class RegistrationCreate(BaseModel):
    training_id: str
    name: str
    email: str
    phone: Optional[str] = None
    company: Optional[str] = None
    job_title: Optional[str] = None
    num_participants: int = 1
    preferred_mode: Optional[TrainingMode] = None
    preferred_dates: Optional[str] = None
    comments: Optional[str] = None

class RegistrationUpdate(BaseModel):
    status: Optional[RegistrationStatus] = None
    comments: Optional[str] = None

class RegistrationResponse(RegistrationBase):
    id: str
    training_title: Optional[str] = None
    created_at: datetime
    updated_at: datetime


# ==================== Academy Settings ====================
class StripeSettings(BaseModel):
    publishable_key: str = ""
    secret_key: str = ""
    webhook_secret: str = ""
    mode: str = "test"

class AcademySettingsBase(BaseModel):
    intro_title: Optional[str] = "PEY aCADemie"
    intro_text: Optional[str] = None
    hero_image_url: Optional[str] = None
    hero_subtitle: Optional[str] = None
    cta_text: str = "Explorer les formations"
    cta_url: str = "/academie#catalogue"
    enterprise_section_title: Optional[str] = None
    enterprise_section_text: Optional[str] = None
    notification_email: Optional[str] = None
    stripe_settings: StripeSettings = StripeSettings()

class AcademySettingsUpdate(BaseModel):
    intro_title: Optional[str] = None
    intro_text: Optional[str] = None
    hero_image_url: Optional[str] = None
    hero_subtitle: Optional[str] = None
    cta_text: Optional[str] = None
    cta_url: Optional[str] = None
    enterprise_section_title: Optional[str] = None
    enterprise_section_text: Optional[str] = None
    notification_email: Optional[str] = None
    stripe_settings: Optional[StripeSettings] = None

class AcademySettingsResponse(AcademySettingsBase):
    id: str
    updated_at: datetime
