"""
PEY aCADemie - Pydantic Models
Updated with Sessions, Certificates, and enhanced Registration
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

class SessionStatus(str, Enum):
    UPCOMING = "upcoming"
    OPEN = "open"
    FULL = "full"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class RegistrationStatus(str, Enum):
    PENDING = "pending"
    REGISTERED = "registered"
    APPROVED = "approved"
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
    INVOICE = "invoice"
    FAILED = "failed"
    REFUNDED = "refunded"
    EXPIRED = "expired"

class PaymentMethod(str, Enum):
    STRIPE = "stripe"
    INVOICE = "invoice"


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
    organization: Optional[str] = None
    photo_url: Optional[str] = None
    signature_url: Optional[str] = None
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
    organization: Optional[str] = None
    photo_url: Optional[str] = None
    signature_url: Optional[str] = None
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
    training_materials: Optional[str] = None
    duration: Optional[str] = None
    duration_hours: Optional[int] = None
    language: str = "Francais"
    mode: TrainingMode = TrainingMode.DISTANCE
    price: float = 0.0
    promo_price: Optional[float] = None
    image_url: Optional[str] = None
    category_id: Optional[str] = None
    instructor_ids: List[str] = []
    outline: List[OutlineSection] = []
    certification: Optional[str] = None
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
    training_materials: Optional[str] = None
    duration: Optional[str] = None
    duration_hours: Optional[int] = None
    language: Optional[str] = None
    mode: Optional[TrainingMode] = None
    price: Optional[float] = None
    promo_price: Optional[float] = None
    image_url: Optional[str] = None
    category_id: Optional[str] = None
    instructor_ids: Optional[List[str]] = None
    outline: Optional[List[OutlineSection]] = None
    certification: Optional[str] = None
    is_featured: Optional[bool] = None
    status: Optional[TrainingStatus] = None
    seo_title: Optional[str] = None
    seo_description: Optional[str] = None
    order: Optional[int] = None

class TrainingResponse(TrainingBase):
    id: str
    created_at: datetime
    updated_at: datetime


# ==================== Sessions ====================
class SessionBase(BaseModel):
    course_id: str
    session_title: Optional[str] = None
    start_date: str
    end_date: Optional[str] = None
    teams_link: Optional[str] = None
    max_participants: int = 20
    status: SessionStatus = SessionStatus.OPEN
    notes: Optional[str] = None

class SessionCreate(SessionBase):
    pass

class SessionUpdate(BaseModel):
    session_title: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    teams_link: Optional[str] = None
    max_participants: Optional[int] = None
    status: Optional[SessionStatus] = None
    notes: Optional[str] = None

class SessionResponse(SessionBase):
    id: str
    course_title: Optional[str] = None
    registered_count: int = 0
    created_at: datetime


# ==================== Registrations ====================
class RegistrationBase(BaseModel):
    training_id: str
    session_id: Optional[str] = None
    first_name: str
    last_name: str
    email: str
    phone: Optional[str] = None
    company: Optional[str] = None
    professional_order_number: Optional[str] = None
    payment_method: PaymentMethod = PaymentMethod.STRIPE
    num_participants: int = 1
    comments: Optional[str] = None
    status: RegistrationStatus = RegistrationStatus.PENDING
    payment_status: PaymentStatus = PaymentStatus.PENDING
    payment_session_id: Optional[str] = None
    amount_paid: float = 0.0
    certificate_generated: bool = False

class RegistrationCreate(BaseModel):
    training_id: str
    session_id: Optional[str] = None
    first_name: str
    last_name: str
    email: str
    phone: Optional[str] = None
    company: Optional[str] = None
    professional_order_number: Optional[str] = None
    payment_method: PaymentMethod = PaymentMethod.STRIPE
    num_participants: int = 1
    comments: Optional[str] = None

class RegistrationUpdate(BaseModel):
    status: Optional[RegistrationStatus] = None
    payment_status: Optional[PaymentStatus] = None
    comments: Optional[str] = None
    certificate_generated: Optional[bool] = None

class RegistrationResponse(RegistrationBase):
    id: str
    training_title: Optional[str] = None
    session_title: Optional[str] = None
    created_at: datetime
    updated_at: datetime


# ==================== Certificates ====================
class CertificateBase(BaseModel):
    registration_id: str
    participant_name: str
    course_title: str
    instructor_name: str
    duration_hours: int
    session_date: Optional[str] = None
    certificate_url: Optional[str] = None

class CertificateResponse(CertificateBase):
    id: str
    issued_at: datetime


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
    allow_invoice_payment: bool = True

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
    allow_invoice_payment: Optional[bool] = None

class AcademySettingsResponse(AcademySettingsBase):
    id: str
    updated_at: datetime
