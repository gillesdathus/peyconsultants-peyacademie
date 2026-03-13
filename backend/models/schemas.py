"""
PEY Consultants - Pydantic Models
"""
from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional, Dict, Any
from models.constants import UserRole

# ==================== AUTH ====================

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    nom: str
    prenom: str
    role: str = UserRole.CLIENT

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: str
    email: str
    nom: str
    prenom: str
    role: str
    created_at: str
    client_id: Optional[str] = None

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse

# ==================== CLIENT ====================

class ClientCreate(BaseModel):
    nom_entreprise: str
    adresse: Optional[str] = None
    telephone: Optional[str] = None
    email_contact: Optional[EmailStr] = None
    personne_contact: Optional[str] = None

class ClientResponse(BaseModel):
    id: str
    nom_entreprise: str
    adresse: Optional[str] = None
    telephone: Optional[str] = None
    email_contact: Optional[str] = None
    personne_contact: Optional[str] = None
    created_at: str

# ==================== PROJECT ====================

class ProjectCreate(BaseModel):
    client_id: str
    nom: str
    description: Optional[str] = None
    statut: str = "actif"

class ProjectResponse(BaseModel):
    id: str
    client_id: str
    nom: str
    description: Optional[str] = None
    statut: str
    created_at: str
    updated_at: str
    client_nom: Optional[str] = None

class ProjectUpdate(BaseModel):
    nom: Optional[str] = None
    description: Optional[str] = None
    statut: Optional[str] = None

# ==================== FILE ====================

class FileResponse(BaseModel):
    id: str
    project_id: str
    folder_id: Optional[str] = None
    nom_fichier_original: str
    chemin_stockage: str
    type_mime: str
    taille_octets: int
    statut: str
    numero_version: int
    parent_id: Optional[str] = None
    uploaded_by: str
    uploaded_by_name: Optional[str] = None
    created_at: str
    versions: Optional[List[dict]] = None

class FileStatusUpdate(BaseModel):
    statut: str

# ==================== FOLDER ====================

class FolderCreate(BaseModel):
    project_id: str
    nom: str
    parent_id: Optional[str] = None

class FolderResponse(BaseModel):
    id: str
    project_id: str
    nom: str
    parent_id: Optional[str] = None
    created_at: str

# ==================== NOTIFICATION ====================

class NotificationResponse(BaseModel):
    id: str
    user_id: str
    type: str
    payload: Dict
    lu: bool
    created_at: str

# ==================== CONTACT ====================

class ContactSubmission(BaseModel):
    nom: str
    email: EmailStr
    telephone: Optional[str] = None
    entreprise: Optional[str] = None
    sujet: str
    message: str

# ==================== REQUIRED DOCUMENTS ====================

class RequiredDocCreate(BaseModel):
    project_id: str
    nom_document: str
    description: Optional[str] = None
    date_limite: Optional[str] = None
    priorite: str = "normale"

class RequiredDocResponse(BaseModel):
    id: str
    project_id: str
    nom_document: str
    description: Optional[str] = None
    date_limite: Optional[str] = None
    priorite: str
    statut: str
    file_id: Optional[str] = None
    created_at: str
    updated_at: str

# ==================== MESSAGING ====================

class MessageCreate(BaseModel):
    client_id: str
    project_id: Optional[str] = None
    contenu: str

class MessageResponse(BaseModel):
    id: str
    client_id: str
    project_id: Optional[str] = None
    sender_user_id: str
    sender_name: Optional[str] = None
    sender_role: Optional[str] = None
    contenu: str
    lu: bool
    created_at: str
    attachments: Optional[List[dict]] = None

# ==================== COMMENTS & APPROVALS ====================

class CommentCreate(BaseModel):
    contenu: str

class CommentResponse(BaseModel):
    id: str
    file_id: str
    user_id: str
    user_name: Optional[str] = None
    contenu: str
    created_at: str

class ApprovalCreate(BaseModel):
    status: str
    commentaire: Optional[str] = None

class ApprovalResponse(BaseModel):
    id: str
    file_id: str
    status: str
    commentaire: Optional[str] = None
    reviewer_user_id: str
    reviewer_name: Optional[str] = None
    created_at: str
