"""
PEY Consultants - API Backend
Version modulaire avec imports organisés
"""
from fastapi import FastAPI, APIRouter, HTTPException, Depends, status, UploadFile, File, Query, BackgroundTasks
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import RedirectResponse
from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional, Dict, Any
import os
import uuid
from datetime import datetime, timezone, timedelta
import mimetypes
import logging
from pathlib import Path

# Import des modules locaux
from config import (
    ROOT_DIR, MONGO_URL, DB_NAME, JWT_SECRET, JWT_ALGORITHM, JWT_EXPIRATION_HOURS,
    RESEND_API_KEY, SENDER_EMAIL, STORAGE_DIR, LOG_LEVEL, CORS_ORIGINS
)
from database import db, client, close_db
from models import (
    UserRole, FileStatus, EventType,
    UserCreate, UserLogin, UserResponse, TokenResponse,
    ClientCreate, ClientResponse,
    ProjectCreate, ProjectResponse, ProjectUpdate,
    FileResponse, FileStatusUpdate,
    FolderCreate, FolderResponse,
    NotificationResponse,
    ContactSubmission,
    RequiredDocCreate, RequiredDocResponse,
    MessageCreate, MessageResponse,
    CommentCreate, CommentResponse,
    ApprovalCreate, ApprovalResponse
)
from utils import (
    hash_password, verify_password, create_token, decode_token,
    get_current_user, require_roles, check_project_access, security,
    send_notification_email, create_notification, log_file_event
)

# Configure structured logging
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL, logging.INFO),
    format='%(asctime)s - %(levelname)s - [%(name)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger("pey-api")

# Create the main app
app = FastAPI(
    title="PEY Consultants API",
    version="1.0.0",
    docs_url="/api/docs" if LOG_LEVEL == "DEBUG" else None,
    redoc_url="/api/redoc" if LOG_LEVEL == "DEBUG" else None
)

# Create routers
api_router = APIRouter(prefix="/api")
auth_router = APIRouter(prefix="/api/auth", tags=["Authentification"])
clients_router = APIRouter(prefix="/api/clients", tags=["Clients"])
projects_router = APIRouter(prefix="/api/projects", tags=["Projets"])
folders_router = APIRouter(prefix="/api/folders", tags=["Dossiers"])
files_router = APIRouter(prefix="/api/files", tags=["Fichiers"])
notifications_router = APIRouter(prefix="/api/notifications", tags=["Notifications"])
contact_router = APIRouter(prefix="/api/contact", tags=["Contact"])
admin_router = APIRouter(prefix="/api/admin", tags=["Administration"])
required_docs_router = APIRouter(prefix="/api/required-documents", tags=["Documents Requis"])
messages_router = APIRouter(prefix="/api/messages", tags=["Messagerie"])
comments_router = APIRouter(prefix="/api/comments", tags=["Commentaires"])
approvals_router = APIRouter(prefix="/api/approvals", tags=["Approbations"])
archive_router = APIRouter(prefix="/api/archive", tags=["Archivage"])
export_router = APIRouter(prefix="/api/export", tags=["Export"])

# ==================== MODELS ====================

class UserRole:
    ADMIN = "administrateur"
    EMPLOYEE = "employe"
    CLIENT = "client"

class FileStatus:
    RECEIVED = "recu"
    IN_REVIEW = "en_cours_revision"
    APPROVED = "approuve"
    REJECTED = "refuse"
    TO_COMPLETE = "a_completer"

class EventType:
    UPLOAD = "televersement"
    DOWNLOAD = "telechargement"
    STATUS_CHANGE = "changement_statut"
    DELETE = "suppression"
    VERSION_UPDATE = "nouvelle_version"
    REQUIRED_DOC_CREATED = "document_requis_cree"
    REQUIRED_DOC_UPLOADED = "document_requis_televerse"
    # Phase 2 & 3 events
    MESSAGE_SENT = "message_envoye"
    MESSAGE_RECEIVED = "message_recu"
    COMMENT_ADDED = "commentaire_ajoute"
    APPROVAL_GRANTED = "approbation_accordee"
    APPROVAL_REJECTED = "approbation_refusee"
    CORRECTIONS_REQUESTED = "corrections_demandees"
    PROJECT_ARCHIVED = "projet_archive"
    FILE_ARCHIVED = "fichier_archive"
    PROJECT_RESTORED = "projet_restaure"
    FILE_RESTORED = "fichier_restaure"

class LeaveType:
    VACATION = "vacances"
    SICK = "maladie"
    PERSONAL = "personnel"
    OTHER = "autre"

class LeaveStatus:
    PENDING = "en_attente"
    APPROVED = "approuve"
    REJECTED = "refuse"

# Auth Models
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    nom: str
    prenom: str
    role: str = UserRole.CLIENT

class EmployeeCreate(BaseModel):
    email: EmailStr
    password: str
    nom: str
    prenom: str
    telephone: Optional[str] = None
    poste: Optional[str] = None
    date_embauche: Optional[str] = None

class UserUpdate(BaseModel):
    nom: Optional[str] = None
    prenom: Optional[str] = None
    telephone: Optional[str] = None
    poste: Optional[str] = None
    actif: Optional[bool] = None
    role: Optional[str] = None
    client_id: Optional[str] = None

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
    telephone: Optional[str] = None
    poste: Optional[str] = None
    date_embauche: Optional[str] = None
    actif: bool = True

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse

# Leave Request Models
class LeaveRequestCreate(BaseModel):
    type_conge: str
    date_debut: str
    date_fin: str
    motif: Optional[str] = None

class LeaveRequestResponse(BaseModel):
    id: str
    user_id: str
    user_name: Optional[str] = None
    type_conge: str
    date_debut: str
    date_fin: str
    motif: Optional[str] = None
    statut: str
    created_at: str
    reviewed_by: Optional[str] = None
    reviewed_at: Optional[str] = None

# Availability Models  
class AvailabilityUpdate(BaseModel):
    lundi: Optional[str] = None
    mardi: Optional[str] = None
    mercredi: Optional[str] = None
    jeudi: Optional[str] = None
    vendredi: Optional[str] = None
    notes: Optional[str] = None

# Client Models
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

# Project Models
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

# Folder Models
class FolderCreate(BaseModel):
    project_id: str
    nom: str
    dossier_parent_id: Optional[str] = None

class FolderResponse(BaseModel):
    id: str
    project_id: str
    nom: str
    dossier_parent_id: Optional[str] = None
    created_at: str

# File Models
class FileResponse(BaseModel):
    id: str
    dossier_id: Optional[str] = None
    project_id: str
    utilisateur_upload_id: str
    nom_fichier_original: str
    chemin_stockage: str
    type_mime: str
    taille_octets: int
    numero_version: int
    statut: str
    created_at: str
    uploaded_by_name: Optional[str] = None

class FileStatusUpdate(BaseModel):
    statut: str

# File Event Models
class FileEventResponse(BaseModel):
    id: str
    fichier_id: str
    acteur_user_id: str
    type_evenement: str
    metadata: Dict[str, Any]
    created_at: str
    acteur_nom: Optional[str] = None

# Notification Models
class NotificationResponse(BaseModel):
    id: str
    user_id: str
    type: str
    payload: Dict[str, Any]
    lu: bool
    created_at: str

# Contact Models
class ContactSubmission(BaseModel):
    nom: str
    email: EmailStr
    telephone: Optional[str] = None
    entreprise: Optional[str] = None
    message: str

class ContactResponse(BaseModel):
    id: str
    nom: str
    email: str
    telephone: Optional[str] = None
    entreprise: Optional[str] = None
    message: str
    created_at: str
    traite: bool

# Project Member Models
class ProjectMemberCreate(BaseModel):
    user_id: str
    role: str = "membre"

class ProjectMemberResponse(BaseModel):
    id: str
    project_id: str
    user_id: str
    role: str
    user_nom: Optional[str] = None
    user_email: Optional[str] = None

# Required Document Models
class RequiredDocumentCreate(BaseModel):
    project_id: str
    titre: str
    description: Optional[str] = None

class RequiredDocumentResponse(BaseModel):
    id: str
    project_id: str
    titre: str
    description: Optional[str] = None
    statut: str  # "en_attente" or "recu"
    fichier_id: Optional[str] = None
    created_at: str
    uploaded_at: Optional[str] = None

# ==================== PHASE 2 & 3 MODELS ====================

# Message Models
class MessageCreate(BaseModel):
    client_id: str
    project_id: Optional[str] = None
    contenu: str

class MessageResponse(BaseModel):
    id: str
    client_id: str
    project_id: Optional[str] = None
    sender_user_id: str
    contenu: str
    created_at: str
    sender_nom: Optional[str] = None
    sender_role: Optional[str] = None
    attachments: List[Dict] = []
    project_nom: Optional[str] = None

# File Comment Models
class FileCommentCreate(BaseModel):
    contenu: str

class FileCommentResponse(BaseModel):
    id: str
    file_id: str
    user_id: str
    contenu: str
    created_at: str
    user_nom: Optional[str] = None
    user_role: Optional[str] = None

# File Approval Models
class FileApprovalCreate(BaseModel):
    status: str  # approuve, refuse, corrections_demandees
    commentaire: Optional[str] = None

class FileApprovalResponse(BaseModel):
    id: str
    file_id: str
    status: str
    reviewer_user_id: str
    commentaire: Optional[str] = None
    created_at: str
    reviewer_nom: Optional[str] = None

# Client Extended Response
class ClientExtendedResponse(BaseModel):
    id: str
    nom_entreprise: str
    adresse: Optional[str] = None
    telephone: Optional[str] = None
    email_contact: Optional[str] = None
    personne_contact: Optional[str] = None
    created_at: str
    statut: str = "actif"
    projets_count: int = 0
    fichiers_count: int = 0

# ==================== HELPERS ====================
# (Maintenant importés depuis utils)

# ==================== INVITATION MODELS ====================

class InvitationCreate(BaseModel):
    email: EmailStr
    client_id: Optional[str] = None
    message: Optional[str] = None

class InvitationResponse(BaseModel):
    id: str
    email: str
    client_id: Optional[str] = None
    client_name: Optional[str] = None
    status: str
    invited_by: str
    invited_by_name: Optional[str] = None
    message: Optional[str] = None
    created_at: str
    accepted_at: Optional[str] = None

# ==================== INVITATION ROUTES ====================

invitations_router = APIRouter(prefix="/api/invitations", tags=["Invitations"])

@invitations_router.post("", response_model=InvitationResponse)
@invitations_router.post("/", response_model=InvitationResponse)
async def send_invitation(
    data: InvitationCreate,
    background_tasks: BackgroundTasks,
    current_user: dict = Depends(get_current_user)
):
    """Admin/staff sends an invite email to a client"""
    if current_user.get("role") not in ("administrateur", "employe"):
        raise HTTPException(403, "Acces non autorise")

    # Check if already registered
    existing_user = await db.utilisateurs.find_one({"email": data.email}, {"_id": 0})
    if existing_user:
        raise HTTPException(400, "Un compte avec ce courriel existe deja")

    # Check for pending invite
    existing_invite = await db.invitations.find_one({"email": data.email, "status": "pending"}, {"_id": 0})
    if existing_invite:
        raise HTTPException(400, "Une invitation est deja en attente pour ce courriel")

    # Resolve client name
    client_name = None
    if data.client_id:
        client_doc = await db.clients.find_one({"id": data.client_id}, {"_id": 0})
        if client_doc:
            client_name = client_doc.get("nom_entreprise")

    invite_id = str(uuid.uuid4())
    token = str(uuid.uuid4())
    now_ts = datetime.now(timezone.utc).isoformat()

    invite = {
        "id": invite_id,
        "email": data.email,
        "client_id": data.client_id,
        "client_name": client_name,
        "token": token,
        "status": "pending",
        "invited_by": current_user["id"],
        "invited_by_name": f"{current_user.get('prenom','')} {current_user.get('nom','')}".strip(),
        "message": data.message,
        "created_at": now_ts,
        "accepted_at": None,
    }
    await db.invitations.insert_one(invite)

    # Build invite link
    frontend_url = os.environ.get("REACT_APP_BACKEND_URL", "").replace("/api", "")
    invite_link = f"{frontend_url}/inscription?invite={token}"

    # Send email
    inviter_name = invite["invited_by_name"] or "PEY Consultants"
    subject = f"Invitation au portail client PEY Consultants"
    html = f"""
    <div style="font-family:Arial,sans-serif;max-width:600px;margin:0 auto;padding:20px;">
      <div style="background:#1D1D1B;padding:24px;text-align:center;border-radius:8px 8px 0 0;">
        <h1 style="color:#F9B438;margin:0;font-size:24px;">PEY Consultants</h1>
        <p style="color:#aaa;margin:4px 0 0;font-size:13px;">Portail client</p>
      </div>
      <div style="background:#fff;border:1px solid #eee;border-top:none;padding:30px;border-radius:0 0 8px 8px;">
        <p style="color:#333;font-size:15px;">Bonjour,</p>
        <p style="color:#333;font-size:15px;"><strong>{inviter_name}</strong> vous invite a rejoindre le portail client de PEY Consultants{f' pour <strong>{client_name}</strong>' if client_name else ''}.</p>
        {f'<div style="background:#f8f8f8;border-left:3px solid #F9B438;padding:12px 16px;margin:16px 0;border-radius:4px;"><p style="color:#555;font-size:14px;margin:0;font-style:italic;">{data.message}</p></div>' if data.message else ''}
        <p style="color:#333;font-size:15px;">Ce portail vous permet de suivre vos projets, partager des documents et communiquer avec notre equipe.</p>
        <div style="text-align:center;margin:28px 0;">
          <a href="{invite_link}" style="background:#F9B438;color:#1D1D1B;text-decoration:none;padding:14px 36px;border-radius:6px;font-weight:bold;font-size:15px;display:inline-block;">Creer mon compte</a>
        </div>
        <p style="color:#999;font-size:12px;text-align:center;">Si le bouton ne fonctionne pas, copiez ce lien :<br/><a href="{invite_link}" style="color:#F9B438;">{invite_link}</a></p>
      </div>
      <p style="text-align:center;color:#aaa;font-size:11px;margin-top:16px;">PEY Consultants inc. | peyconsultants.ca</p>
    </div>
    """
    background_tasks.add_task(send_notification_email, data.email, subject, html)

    return InvitationResponse(**{k: v for k, v in invite.items() if k != "token" and k != "_id"})

@invitations_router.get("", response_model=List[InvitationResponse])
@invitations_router.get("/", response_model=List[InvitationResponse])
async def list_invitations(current_user: dict = Depends(get_current_user)):
    """List all invitations (admin/staff only)"""
    if current_user.get("role") not in ("administrateur", "employe"):
        raise HTTPException(403, "Acces non autorise")
    docs = await db.invitations.find({}, {"_id": 0, "token": 0}).sort("created_at", -1).to_list(500)
    return docs

@invitations_router.delete("/{invite_id}")
async def cancel_invitation(invite_id: str, current_user: dict = Depends(get_current_user)):
    """Cancel a pending invitation"""
    if current_user.get("role") not in ("administrateur", "employe"):
        raise HTTPException(403, "Acces non autorise")
    result = await db.invitations.update_one(
        {"id": invite_id, "status": "pending"},
        {"$set": {"status": "cancelled"}}
    )
    if result.modified_count == 0:
        raise HTTPException(404, "Invitation non trouvee ou deja traitee")
    return {"message": "Invitation annulee"}

@invitations_router.post("/{invite_id}/resend")
async def resend_invitation(invite_id: str, background_tasks: BackgroundTasks, current_user: dict = Depends(get_current_user)):
    """Resend an invitation email"""
    if current_user.get("role") not in ("administrateur", "employe"):
        raise HTTPException(403, "Acces non autorise")
    invite = await db.invitations.find_one({"id": invite_id, "status": "pending"}, {"_id": 0})
    if not invite:
        raise HTTPException(404, "Invitation non trouvee ou deja traitee")

    frontend_url = os.environ.get("REACT_APP_BACKEND_URL", "").replace("/api", "")
    invite_link = f"{frontend_url}/inscription?invite={invite['token']}"
    inviter_name = invite.get("invited_by_name") or "PEY Consultants"
    client_name = invite.get("client_name")

    subject = f"Rappel : Invitation au portail client PEY Consultants"
    html = f"""
    <div style="font-family:Arial,sans-serif;max-width:600px;margin:0 auto;padding:20px;">
      <div style="background:#1D1D1B;padding:24px;text-align:center;border-radius:8px 8px 0 0;">
        <h1 style="color:#F9B438;margin:0;font-size:24px;">PEY Consultants</h1>
        <p style="color:#aaa;margin:4px 0 0;font-size:13px;">Portail client</p>
      </div>
      <div style="background:#fff;border:1px solid #eee;border-top:none;padding:30px;border-radius:0 0 8px 8px;">
        <p style="color:#333;font-size:15px;">Bonjour,</p>
        <p style="color:#333;font-size:15px;">Ceci est un rappel de votre invitation a rejoindre le portail client de PEY Consultants{f' pour <strong>{client_name}</strong>' if client_name else ''}.</p>
        <div style="text-align:center;margin:28px 0;">
          <a href="{invite_link}" style="background:#F9B438;color:#1D1D1B;text-decoration:none;padding:14px 36px;border-radius:6px;font-weight:bold;font-size:15px;display:inline-block;">Creer mon compte</a>
        </div>
        <p style="color:#999;font-size:12px;text-align:center;">Si le bouton ne fonctionne pas, copiez ce lien :<br/><a href="{invite_link}" style="color:#F9B438;">{invite_link}</a></p>
      </div>
    </div>
    """
    background_tasks.add_task(send_notification_email, invite["email"], subject, html)
    return {"message": "Invitation renvoyee"}

# Public: validate invite token
@auth_router.get("/invite/{token}")
async def validate_invite(token: str):
    """Validate an invitation token and return its data"""
    invite = await db.invitations.find_one({"token": token, "status": "pending"}, {"_id": 0})
    if not invite:
        raise HTTPException(404, "Invitation invalide ou expiree")
    return {"email": invite["email"], "client_id": invite.get("client_id"), "client_name": invite.get("client_name")}

# ==================== AUTH ROUTES ====================

@auth_router.post("/register", response_model=TokenResponse)
async def register(user_data: UserCreate, invite_token: Optional[str] = Query(None)):
    # Check if user exists
    existing = await db.utilisateurs.find_one({"email": user_data.email}, {"_id": 0})
    if existing:
        raise HTTPException(status_code=400, detail="Un compte avec ce courriel existe déjà")
    
    # Resolve invite token
    client_id = None
    if invite_token:
        invite = await db.invitations.find_one({"token": invite_token, "status": "pending"}, {"_id": 0})
        if invite:
            client_id = invite.get("client_id")
            await db.invitations.update_one(
                {"token": invite_token},
                {"$set": {"status": "accepted", "accepted_at": datetime.now(timezone.utc).isoformat()}}
            )

    # Create user
    user_id = str(uuid.uuid4())
    user = {
        "id": user_id,
        "email": user_data.email,
        "password_hash": hash_password(user_data.password),
        "nom": user_data.nom,
        "prenom": user_data.prenom,
        "role": user_data.role,
        "client_id": client_id,
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    await db.utilisateurs.insert_one(user)
    
    token = create_token(user_id, user["email"], user["role"])
    
    return TokenResponse(
        access_token=token,
        user=UserResponse(
            id=user_id,
            email=user["email"],
            nom=user["nom"],
            prenom=user["prenom"],
            role=user["role"],
            created_at=user["created_at"],
            client_id=user.get("client_id")
        )
    )

@auth_router.post("/login", response_model=TokenResponse)
async def login(credentials: UserLogin):
    user = await db.utilisateurs.find_one({"email": credentials.email}, {"_id": 0})
    if not user or not verify_password(credentials.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Courriel ou mot de passe incorrect")
    
    token = create_token(user["id"], user["email"], user["role"])
    
    return TokenResponse(
        access_token=token,
        user=UserResponse(
            id=user["id"],
            email=user["email"],
            nom=user["nom"],
            prenom=user["prenom"],
            role=user["role"],
            created_at=user["created_at"],
            client_id=user.get("client_id")
        )
    )

@auth_router.get("/me", response_model=UserResponse)
async def get_me(user: Dict = Depends(get_current_user)):
    return UserResponse(
        id=user["id"],
        email=user["email"],
        nom=user["nom"],
        prenom=user["prenom"],
        role=user["role"],
        created_at=user["created_at"],
        client_id=user.get("client_id")
    )

# ==================== CLIENT ROUTES ====================

@clients_router.post("", response_model=ClientResponse)
@clients_router.post("/", response_model=ClientResponse)
async def create_client(
    client_data: ClientCreate,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    client_id = str(uuid.uuid4())
    client = {
        "id": client_id,
        "nom_entreprise": client_data.nom_entreprise,
        "adresse": client_data.adresse,
        "telephone": client_data.telephone,
        "email_contact": client_data.email_contact,
        "personne_contact": client_data.personne_contact,
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    await db.clients.insert_one(client)
    return ClientResponse(**client)

@clients_router.get("", response_model=List[ClientResponse])
@clients_router.get("/", response_model=List[ClientResponse])
async def get_clients(user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))):
    clients = await db.clients.find({}, {"_id": 0}).to_list(1000)
    return [ClientResponse(**c) for c in clients]

@clients_router.get("/{client_id}", response_model=ClientResponse)
async def get_client(client_id: str, user: Dict = Depends(get_current_user)):
    # Clients can only view their own client info
    if user["role"] == UserRole.CLIENT and user.get("client_id") != client_id:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    client = await db.clients.find_one({"id": client_id}, {"_id": 0})
    if not client:
        raise HTTPException(status_code=404, detail="Client non trouvé")
    return ClientResponse(**client)

@clients_router.put("/{client_id}", response_model=ClientResponse)
async def update_client(
    client_id: str,
    client_data: ClientCreate,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    result = await db.clients.update_one(
        {"id": client_id},
        {"$set": {
            "nom_entreprise": client_data.nom_entreprise,
            "adresse": client_data.adresse,
            "telephone": client_data.telephone,
            "email_contact": client_data.email_contact,
            "personne_contact": client_data.personne_contact
        }}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Client non trouvé")
    
    client = await db.clients.find_one({"id": client_id}, {"_id": 0})
    return ClientResponse(**client)

@clients_router.delete("/{client_id}")
async def delete_client(
    client_id: str,
    user: Dict = Depends(require_roles(UserRole.ADMIN))
):
    result = await db.clients.delete_one({"id": client_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Client non trouvé")
    return {"message": "Client supprimé avec succès"}

# ==================== PROJECT ROUTES ====================

@projects_router.post("", response_model=ProjectResponse)
@projects_router.post("/", response_model=ProjectResponse)
async def create_project(
    project_data: ProjectCreate,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    # Verify client exists
    client = await db.clients.find_one({"id": project_data.client_id}, {"_id": 0})
    if not client:
        raise HTTPException(status_code=404, detail="Client non trouvé")
    
    project_id = str(uuid.uuid4())
    now = datetime.now(timezone.utc).isoformat()
    project = {
        "id": project_id,
        "client_id": project_data.client_id,
        "nom": project_data.nom,
        "description": project_data.description,
        "statut": project_data.statut,
        "created_at": now,
        "updated_at": now
    }
    await db.projets.insert_one(project)
    
    # Create default folder
    default_folder = {
        "id": str(uuid.uuid4()),
        "project_id": project_id,
        "nom": "Documents",
        "dossier_parent_id": None,
        "created_at": now
    }
    await db.dossiers.insert_one(default_folder)
    
    return ProjectResponse(**project, client_nom=client["nom_entreprise"])

@projects_router.get("", response_model=List[ProjectResponse])
@projects_router.get("/", response_model=List[ProjectResponse])
async def get_projects(user: Dict = Depends(get_current_user)):
    if user["role"] in [UserRole.ADMIN, UserRole.EMPLOYEE]:
        projects = await db.projets.find({}, {"_id": 0}).to_list(1000)
    else:
        # Client: only their projects
        projects = await db.projets.find(
            {"client_id": user.get("client_id")}, {"_id": 0}
        ).to_list(1000)
    
    # Add client names
    result = []
    for p in projects:
        client = await db.clients.find_one({"id": p["client_id"]}, {"_id": 0})
        p["client_nom"] = client["nom_entreprise"] if client else None
        result.append(ProjectResponse(**p))
    
    return result

@projects_router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(project_id: str, user: Dict = Depends(get_current_user)):
    if not await check_project_access(project_id, user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    project = await db.projets.find_one({"id": project_id}, {"_id": 0})
    if not project:
        raise HTTPException(status_code=404, detail="Projet non trouvé")
    
    client = await db.clients.find_one({"id": project["client_id"]}, {"_id": 0})
    project["client_nom"] = client["nom_entreprise"] if client else None
    
    return ProjectResponse(**project)

@projects_router.put("/{project_id}", response_model=ProjectResponse)
async def update_project(
    project_id: str,
    project_data: ProjectCreate,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    result = await db.projets.update_one(
        {"id": project_id},
        {"$set": {
            "nom": project_data.nom,
            "description": project_data.description,
            "statut": project_data.statut,
            "updated_at": datetime.now(timezone.utc).isoformat()
        }}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Projet non trouvé")
    
    project = await db.projets.find_one({"id": project_id}, {"_id": 0})
    client = await db.clients.find_one({"id": project["client_id"]}, {"_id": 0})
    project["client_nom"] = client["nom_entreprise"] if client else None
    
    return ProjectResponse(**project)

@projects_router.delete("/{project_id}")
async def delete_project(
    project_id: str,
    user: Dict = Depends(require_roles(UserRole.ADMIN))
):
    result = await db.projets.delete_one({"id": project_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Projet non trouvé")
    
    # Delete related folders and files
    await db.dossiers.delete_many({"project_id": project_id})
    await db.fichiers.delete_many({"project_id": project_id})
    
    return {"message": "Projet supprimé avec succès"}

# Project Members
@projects_router.post("/{project_id}/members", response_model=ProjectMemberResponse)
async def add_project_member(
    project_id: str,
    member_data: ProjectMemberCreate,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    # Verify project and user exist
    project = await db.projets.find_one({"id": project_id}, {"_id": 0})
    if not project:
        raise HTTPException(status_code=404, detail="Projet non trouvé")
    
    target_user = await db.utilisateurs.find_one({"id": member_data.user_id}, {"_id": 0})
    if not target_user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    
    # Check if already a member
    existing = await db.membres_projet.find_one({
        "project_id": project_id,
        "user_id": member_data.user_id
    }, {"_id": 0})
    if existing:
        raise HTTPException(status_code=400, detail="L'utilisateur est déjà membre de ce projet")
    
    member_id = str(uuid.uuid4())
    member = {
        "id": member_id,
        "project_id": project_id,
        "user_id": member_data.user_id,
        "role": member_data.role
    }
    await db.membres_projet.insert_one(member)
    
    return ProjectMemberResponse(
        **member,
        user_nom=f"{target_user['prenom']} {target_user['nom']}",
        user_email=target_user["email"]
    )

@projects_router.get("/{project_id}/members", response_model=List[ProjectMemberResponse])
async def get_project_members(
    project_id: str,
    user: Dict = Depends(get_current_user)
):
    if not await check_project_access(project_id, user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    members = await db.membres_projet.find({"project_id": project_id}, {"_id": 0}).to_list(1000)
    
    result = []
    for m in members:
        target_user = await db.utilisateurs.find_one({"id": m["user_id"]}, {"_id": 0})
        if target_user:
            m["user_nom"] = f"{target_user['prenom']} {target_user['nom']}"
            m["user_email"] = target_user["email"]
        result.append(ProjectMemberResponse(**m))
    
    return result

# ==================== FOLDER ROUTES ====================

@folders_router.post("/", response_model=FolderResponse)
async def create_folder(
    folder_data: FolderCreate,
    user: Dict = Depends(get_current_user)
):
    if not await check_project_access(folder_data.project_id, user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    folder_id = str(uuid.uuid4())
    folder = {
        "id": folder_id,
        "project_id": folder_data.project_id,
        "nom": folder_data.nom,
        "dossier_parent_id": folder_data.dossier_parent_id,
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    await db.dossiers.insert_one(folder)
    return FolderResponse(**folder)

@folders_router.get("/project/{project_id}", response_model=List[FolderResponse])
async def get_project_folders(
    project_id: str,
    user: Dict = Depends(get_current_user)
):
    if not await check_project_access(project_id, user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    folders = await db.dossiers.find({"project_id": project_id}, {"_id": 0}).to_list(1000)
    return [FolderResponse(**f) for f in folders]

@folders_router.delete("/{folder_id}")
async def delete_folder(
    folder_id: str,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    folder = await db.dossiers.find_one({"id": folder_id}, {"_id": 0})
    if not folder:
        raise HTTPException(status_code=404, detail="Dossier non trouvé")
    
    # Delete folder and its files
    await db.dossiers.delete_one({"id": folder_id})
    await db.fichiers.delete_many({"dossier_id": folder_id})
    
    # Delete child folders recursively
    await db.dossiers.delete_many({"dossier_parent_id": folder_id})
    
    return {"message": "Dossier supprimé avec succès"}

# ==================== FILE ROUTES ====================

@files_router.post("/upload", response_model=FileResponse)
async def upload_file(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    project_id: str = Query(...),
    dossier_id: Optional[str] = Query(None),
    user: Dict = Depends(get_current_user)
):
    if not await check_project_access(project_id, user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    # Check file type (allow common document types)
    allowed_types = ['application/pdf', 'image/jpeg', 'image/png', 'application/msword',
                     'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
                     'application/vnd.ms-excel', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet']
    
    content_type = file.content_type or mimetypes.guess_type(file.filename)[0] or 'application/octet-stream'
    
    # Check for existing file with same name (versioning)
    existing_file = await db.fichiers.find_one({
        "project_id": project_id,
        "dossier_id": dossier_id,
        "nom_fichier_original": file.filename
    }, {"_id": 0}, sort=[("numero_version", -1)])
    
    version = 1
    if existing_file:
        version = existing_file["numero_version"] + 1
    
    # Save file to local storage
    file_id = str(uuid.uuid4())
    file_ext = Path(file.filename).suffix
    storage_path = f"{project_id}/{file_id}{file_ext}"
    full_path = STORAGE_DIR / storage_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    
    content = await file.read()
    with open(full_path, "wb") as f:
        f.write(content)
    
    # Create file record
    file_record = {
        "id": file_id,
        "dossier_id": dossier_id,
        "project_id": project_id,
        "utilisateur_upload_id": user["id"],
        "nom_fichier_original": file.filename,
        "chemin_stockage": storage_path,
        "type_mime": content_type,
        "taille_octets": len(content),
        "numero_version": version,
        "statut": FileStatus.RECEIVED,
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    await db.fichiers.insert_one(file_record)
    
    # Log event
    await log_file_event(
        file_id, user["id"], EventType.UPLOAD,
        {"nom_fichier": file.filename, "version": version}
    )
    
    # Notify employees of new upload (if uploaded by client)
    if user["role"] == UserRole.CLIENT:
        employees = await db.utilisateurs.find(
            {"role": {"$in": [UserRole.ADMIN, UserRole.EMPLOYEE]}},
            {"_id": 0}
        ).to_list(100)
        
        project = await db.projets.find_one({"id": project_id}, {"_id": 0})
        
        for emp in employees:
            # Create in-app notification
            await create_notification(
                emp["id"],
                "nouveau_fichier",
                {
                    "fichier_nom": file.filename,
                    "projet_nom": project["nom"] if project else "Inconnu",
                    "utilisateur": f"{user['prenom']} {user['nom']}"
                }
            )
            
            # Send email notification
            if emp.get("email"):
                background_tasks.add_task(
                    send_notification_email,
                    emp["email"],
                    f"Nouveau fichier téléversé - {project['nom'] if project else 'Projet'}",
                    f"""
                    <div style="font-family: Arial, sans-serif; padding: 20px;">
                        <h2 style="color: #0F2942;">Nouveau fichier téléversé</h2>
                        <p>Un nouveau fichier a été téléversé par <strong>{user['prenom']} {user['nom']}</strong>.</p>
                        <ul>
                            <li><strong>Fichier:</strong> {file.filename}</li>
                            <li><strong>Projet:</strong> {project['nom'] if project else 'Inconnu'}</li>
                            <li><strong>Version:</strong> {version}</li>
                        </ul>
                        <p>Connectez-vous au portail pour consulter ce fichier.</p>
                    </div>
                    """
                )
    
    file_record["uploaded_by_name"] = f"{user['prenom']} {user['nom']}"
    return FileResponse(**file_record)

@files_router.get("/project/{project_id}", response_model=List[FileResponse])
async def get_project_files(
    project_id: str,
    dossier_id: Optional[str] = Query(None),
    user: Dict = Depends(get_current_user)
):
    if not await check_project_access(project_id, user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    query = {"project_id": project_id}
    if dossier_id:
        query["dossier_id"] = dossier_id
    
    files = await db.fichiers.find(query, {"_id": 0}).to_list(1000)
    
    result = []
    for f in files:
        uploader = await db.utilisateurs.find_one({"id": f["utilisateur_upload_id"]}, {"_id": 0})
        if uploader:
            f["uploaded_by_name"] = f"{uploader['prenom']} {uploader['nom']}"
        result.append(FileResponse(**f))
    
    return result

@files_router.get("/{file_id}", response_model=FileResponse)
async def get_file(file_id: str, user: Dict = Depends(get_current_user)):
    file = await db.fichiers.find_one({"id": file_id}, {"_id": 0})
    if not file:
        raise HTTPException(status_code=404, detail="Fichier non trouvé")
    
    if not await check_project_access(file["project_id"], user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    uploader = await db.utilisateurs.find_one({"id": file["utilisateur_upload_id"]}, {"_id": 0})
    if uploader:
        file["uploaded_by_name"] = f"{uploader['prenom']} {uploader['nom']}"
    
    return FileResponse(**file)

@files_router.get("/{file_id}/download")
async def download_file(file_id: str, user: Dict = Depends(get_current_user)):
    file = await db.fichiers.find_one({"id": file_id}, {"_id": 0})
    if not file:
        raise HTTPException(status_code=404, detail="Fichier non trouvé")
    
    if not await check_project_access(file["project_id"], user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    full_path = STORAGE_DIR / file["chemin_stockage"]
    if not full_path.exists():
        raise HTTPException(status_code=404, detail="Fichier non trouvé sur le serveur")
    
    # Log download event
    await log_file_event(
        file_id, user["id"], EventType.DOWNLOAD,
        {"nom_fichier": file["nom_fichier_original"]}
    )
    
    from fastapi.responses import FileResponse as FastAPIFileResponse
    return FastAPIFileResponse(
        path=str(full_path),
        filename=file["nom_fichier_original"],
        media_type=file["type_mime"]
    )

@files_router.put("/{file_id}/status", response_model=FileResponse)
async def update_file_status(
    file_id: str,
    status_data: FileStatusUpdate,
    background_tasks: BackgroundTasks,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    file = await db.fichiers.find_one({"id": file_id}, {"_id": 0})
    if not file:
        raise HTTPException(status_code=404, detail="Fichier non trouvé")
    
    old_status = file["statut"]
    
    await db.fichiers.update_one(
        {"id": file_id},
        {"$set": {"statut": status_data.statut}}
    )
    
    # Log status change
    await log_file_event(
        file_id, user["id"], EventType.STATUS_CHANGE,
        {"ancien_statut": old_status, "nouveau_statut": status_data.statut}
    )
    
    # Notify file owner of status change
    uploader = await db.utilisateurs.find_one({"id": file["utilisateur_upload_id"]}, {"_id": 0})
    if uploader and uploader["role"] == UserRole.CLIENT:
        project = await db.projets.find_one({"id": file["project_id"]}, {"_id": 0})
        
        # Create in-app notification
        await create_notification(
            uploader["id"],
            "statut_fichier",
            {
                "fichier_nom": file["nom_fichier_original"],
                "projet_nom": project["nom"] if project else "Inconnu",
                "nouveau_statut": status_data.statut
            }
        )
        
        # Send email
        if uploader.get("email"):
            status_labels = {
                FileStatus.APPROVED: "Approuvé",
                FileStatus.REJECTED: "Rejeté",
                FileStatus.REVISION: "Révision requise",
                FileStatus.PENDING: "En attente"
            }
            background_tasks.add_task(
                send_notification_email,
                uploader["email"],
                f"Mise à jour du statut de fichier - {file['nom_fichier_original']}",
                f"""
                <div style="font-family: Arial, sans-serif; padding: 20px;">
                    <h2 style="color: #0F2942;">Mise à jour du statut de votre fichier</h2>
                    <p>Le statut de votre fichier a été mis à jour.</p>
                    <ul>
                        <li><strong>Fichier:</strong> {file['nom_fichier_original']}</li>
                        <li><strong>Projet:</strong> {project['nom'] if project else 'Inconnu'}</li>
                        <li><strong>Nouveau statut:</strong> {status_labels.get(status_data.statut, status_data.statut)}</li>
                    </ul>
                    <p>Connectez-vous au portail pour plus de détails.</p>
                </div>
                """
            )
    
    file["statut"] = status_data.statut
    if uploader:
        file["uploaded_by_name"] = f"{uploader['prenom']} {uploader['nom']}"
    
    return FileResponse(**file)

@files_router.get("/{file_id}/history", response_model=List[FileEventResponse])
async def get_file_history(file_id: str, user: Dict = Depends(get_current_user)):
    file = await db.fichiers.find_one({"id": file_id}, {"_id": 0})
    if not file:
        raise HTTPException(status_code=404, detail="Fichier non trouvé")
    
    if not await check_project_access(file["project_id"], user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    events = await db.evenements_fichier.find(
        {"fichier_id": file_id}, {"_id": 0}
    ).sort("created_at", -1).to_list(1000)
    
    result = []
    for e in events:
        actor = await db.utilisateurs.find_one({"id": e["acteur_user_id"]}, {"_id": 0})
        if actor:
            e["acteur_nom"] = f"{actor['prenom']} {actor['nom']}"
        result.append(FileEventResponse(**e))
    
    return result

@files_router.delete("/{file_id}")
async def delete_file(
    file_id: str,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    file = await db.fichiers.find_one({"id": file_id}, {"_id": 0})
    if not file:
        raise HTTPException(status_code=404, detail="Fichier non trouvé")
    
    # Delete physical file
    full_path = STORAGE_DIR / file["chemin_stockage"]
    if full_path.exists():
        full_path.unlink()
    
    # Log deletion
    await log_file_event(
        file_id, user["id"], EventType.DELETE,
        {"nom_fichier": file["nom_fichier_original"]}
    )
    
    # Delete record
    await db.fichiers.delete_one({"id": file_id})
    
    return {"message": "Fichier supprimé avec succès"}

# File search
@files_router.get("/search/query")
async def search_files(
    q: str = Query(..., min_length=1),
    statut: Optional[str] = Query(None),
    user: Dict = Depends(get_current_user)
):
    query = {"nom_fichier_original": {"$regex": q, "$options": "i"}}
    
    if statut:
        query["statut"] = statut
    
    # Filter by accessible projects for clients
    if user["role"] == UserRole.CLIENT:
        accessible_projects = await db.projets.find(
            {"client_id": user.get("client_id")}, {"_id": 0, "id": 1}
        ).to_list(1000)
        project_ids = [p["id"] for p in accessible_projects]
        query["project_id"] = {"$in": project_ids}
    
    files = await db.fichiers.find(query, {"_id": 0}).to_list(100)
    
    result = []
    for f in files:
        uploader = await db.utilisateurs.find_one({"id": f["utilisateur_upload_id"]}, {"_id": 0})
        if uploader:
            f["uploaded_by_name"] = f"{uploader['prenom']} {uploader['nom']}"
        project = await db.projets.find_one({"id": f["project_id"]}, {"_id": 0})
        f["project_nom"] = project["nom"] if project else "Inconnu"
        result.append(f)
    
    return result

# ==================== NOTIFICATION ROUTES ====================

@notifications_router.get("", response_model=List[NotificationResponse])
@notifications_router.get("/", response_model=List[NotificationResponse])
async def get_notifications(
    limit: int = Query(50, le=100),
    user: Dict = Depends(get_current_user)
):
    notifications = await db.notifications.find(
        {"user_id": user["id"]}, {"_id": 0}
    ).sort("created_at", -1).limit(limit).to_list(limit)
    
    return [NotificationResponse(**n) for n in notifications]

@notifications_router.get("/unread/count")
async def get_unread_count(user: Dict = Depends(get_current_user)):
    count = await db.notifications.count_documents({"user_id": user["id"], "lu": False})
    return {"count": count}

@notifications_router.put("/{notification_id}/read")
async def mark_as_read(notification_id: str, user: Dict = Depends(get_current_user)):
    result = await db.notifications.update_one(
        {"id": notification_id, "user_id": user["id"]},
        {"$set": {"lu": True}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Notification non trouvée")
    return {"message": "Notification marquée comme lue"}

@notifications_router.put("/read-all")
async def mark_all_as_read(user: Dict = Depends(get_current_user)):
    await db.notifications.update_many(
        {"user_id": user["id"], "lu": False},
        {"$set": {"lu": True}}
    )
    return {"message": "Toutes les notifications marquées comme lues"}

# ==================== CONTACT ROUTES ====================

@contact_router.post("", response_model=ContactResponse)
@contact_router.post("/", response_model=ContactResponse)
async def submit_contact(
    contact_data: ContactSubmission,
    background_tasks: BackgroundTasks
):
    contact_id = str(uuid.uuid4())
    contact = {
        "id": contact_id,
        "nom": contact_data.nom,
        "email": contact_data.email,
        "telephone": contact_data.telephone,
        "entreprise": contact_data.entreprise,
        "message": contact_data.message,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "traite": False
    }
    await db.soumissions_contact.insert_one(contact)
    
    # Notify admins
    admins = await db.utilisateurs.find({"role": UserRole.ADMIN}, {"_id": 0}).to_list(100)
    for admin in admins:
        await create_notification(
            admin["id"],
            "nouveau_contact",
            {
                "nom": contact_data.nom,
                "email": contact_data.email,
                "entreprise": contact_data.entreprise
            }
        )
        
        if admin.get("email"):
            background_tasks.add_task(
                send_notification_email,
                admin["email"],
                f"Nouvelle demande de contact - {contact_data.nom}",
                f"""
                <div style="font-family: Arial, sans-serif; padding: 20px;">
                    <h2 style="color: #0F2942;">Nouvelle demande de contact</h2>
                    <ul>
                        <li><strong>Nom:</strong> {contact_data.nom}</li>
                        <li><strong>Courriel:</strong> {contact_data.email}</li>
                        <li><strong>Téléphone:</strong> {contact_data.telephone or 'Non fourni'}</li>
                        <li><strong>Entreprise:</strong> {contact_data.entreprise or 'Non fournie'}</li>
                    </ul>
                    <h3>Message:</h3>
                    <p>{contact_data.message}</p>
                </div>
                """
            )
    
    return ContactResponse(**contact)

@contact_router.get("", response_model=List[ContactResponse])
@contact_router.get("/", response_model=List[ContactResponse])
async def get_contacts(user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))):
    contacts = await db.soumissions_contact.find({}, {"_id": 0}).sort("created_at", -1).to_list(1000)
    return [ContactResponse(**c) for c in contacts]

@contact_router.put("/{contact_id}/traite")
async def mark_contact_processed(
    contact_id: str,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    result = await db.soumissions_contact.update_one(
        {"id": contact_id},
        {"$set": {"traite": True}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Soumission non trouvée")
    return {"message": "Soumission marquée comme traitée"}

# ==================== ADMIN ROUTES ====================

@admin_router.get("/dashboard")
async def get_admin_dashboard(user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))):
    clients_count = await db.clients.count_documents({})
    projects_count = await db.projets.count_documents({})
    files_count = await db.fichiers.count_documents({})
    pending_files = await db.fichiers.count_documents({"statut": {"$in": [FileStatus.RECEIVED, FileStatus.IN_REVIEW]}})
    unprocessed_contacts = await db.soumissions_contact.count_documents({"traite": False})
    
    recent_files = await db.fichiers.find({}, {"_id": 0}).sort("created_at", -1).limit(10).to_list(10)
    for f in recent_files:
        uploader = await db.utilisateurs.find_one({"id": f["utilisateur_upload_id"]}, {"_id": 0})
        if uploader:
            f["uploaded_by_name"] = f"{uploader['prenom']} {uploader['nom']}"
        project = await db.projets.find_one({"id": f["project_id"]}, {"_id": 0})
        f["project_nom"] = project["nom"] if project else "Inconnu"
    
    recent_activities = await db.evenements_fichier.find({}, {"_id": 0}).sort("created_at", -1).limit(20).to_list(20)
    for a in recent_activities:
        actor = await db.utilisateurs.find_one({"id": a["acteur_user_id"]}, {"_id": 0})
        if actor:
            a["acteur_nom"] = f"{actor['prenom']} {actor['nom']}"
        file = await db.fichiers.find_one({"id": a["fichier_id"]}, {"_id": 0})
        if file:
            a["fichier_nom"] = file["nom_fichier_original"]
    
    return {
        "stats": {
            "clients": clients_count,
            "projets": projects_count,
            "fichiers": files_count,
            "fichiers_en_attente": pending_files,
            "contacts_non_traites": unprocessed_contacts
        },
        "fichiers_recents": recent_files,
        "activites_recentes": recent_activities
    }

@admin_router.get("/audit-log")
async def get_audit_log(
    limit: int = Query(100, le=500),
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    events = await db.evenements_fichier.find({}, {"_id": 0}).sort("created_at", -1).limit(limit).to_list(limit)
    
    result = []
    for e in events:
        actor = await db.utilisateurs.find_one({"id": e["acteur_user_id"]}, {"_id": 0})
        if actor:
            e["acteur_nom"] = f"{actor['prenom']} {actor['nom']}"
        file = await db.fichiers.find_one({"id": e["fichier_id"]}, {"_id": 0})
        if file:
            e["fichier_nom"] = file["nom_fichier_original"]
            project = await db.projets.find_one({"id": file["project_id"]}, {"_id": 0})
            e["projet_nom"] = project["nom"] if project else "Inconnu"
        result.append(e)
    
    return result

@admin_router.get("/users", response_model=List[UserResponse])
async def get_users(user: Dict = Depends(require_roles(UserRole.ADMIN))):
    users = await db.utilisateurs.find({}, {"_id": 0, "password_hash": 0}).to_list(1000)
    return [UserResponse(**u) for u in users]

@admin_router.put("/users/{user_id}/role")
async def update_user_role(
    user_id: str,
    role: str = Query(...),
    admin: Dict = Depends(require_roles(UserRole.ADMIN))
):
    if role not in [UserRole.ADMIN, UserRole.EMPLOYEE, UserRole.CLIENT]:
        raise HTTPException(status_code=400, detail="Rôle invalide")
    
    result = await db.utilisateurs.update_one(
        {"id": user_id},
        {"$set": {"role": role}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    
    return {"message": "Rôle mis à jour avec succès"}

@admin_router.put("/users/{user_id}/client")
async def assign_user_to_client(
    user_id: str,
    client_id: str = Query(...),
    admin: Dict = Depends(require_roles(UserRole.ADMIN))
):
    # Verify client exists
    client = await db.clients.find_one({"id": client_id}, {"_id": 0})
    if not client:
        raise HTTPException(status_code=404, detail="Client non trouvé")
    
    result = await db.utilisateurs.update_one(
        {"id": user_id},
        {"$set": {"client_id": client_id}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    
    return {"message": "Utilisateur assigné au client avec succès"}

@admin_router.post("/users/employee")
async def create_employee(
    employee_data: EmployeeCreate,
    admin: Dict = Depends(require_roles(UserRole.ADMIN))
):
    """Create a new employee user"""
    existing = await db.utilisateurs.find_one({"email": employee_data.email}, {"_id": 0})
    if existing:
        raise HTTPException(status_code=400, detail="Un compte avec ce courriel existe déjà")
    
    user_id = str(uuid.uuid4())
    user = {
        "id": user_id,
        "email": employee_data.email,
        "password_hash": hash_password(employee_data.password),
        "nom": employee_data.nom,
        "prenom": employee_data.prenom,
        "role": UserRole.EMPLOYEE,
        "client_id": None,
        "telephone": employee_data.telephone,
        "poste": employee_data.poste,
        "date_embauche": employee_data.date_embauche or datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "actif": True,
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    await db.utilisateurs.insert_one(user)
    
    # Create default availability
    await db.disponibilites.insert_one({
        "id": str(uuid.uuid4()),
        "user_id": user_id,
        "lundi": "09:00-17:00",
        "mardi": "09:00-17:00",
        "mercredi": "09:00-17:00",
        "jeudi": "09:00-17:00",
        "vendredi": "09:00-17:00",
        "notes": "",
        "updated_at": datetime.now(timezone.utc).isoformat()
    })
    
    return {"message": "Employé créé avec succès", "user_id": user_id}

@admin_router.put("/users/{user_id}")
async def update_user(
    user_id: str,
    user_data: UserUpdate,
    admin: Dict = Depends(require_roles(UserRole.ADMIN))
):
    """Update user details"""
    update_dict = {k: v for k, v in user_data.dict().items() if v is not None}
    if not update_dict:
        raise HTTPException(status_code=400, detail="Aucune donnée à mettre à jour")
    
    result = await db.utilisateurs.update_one(
        {"id": user_id},
        {"$set": update_dict}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    
    return {"message": "Utilisateur mis à jour avec succès"}

@admin_router.put("/users/{user_id}/toggle-active")
async def toggle_user_active(
    user_id: str,
    admin: Dict = Depends(require_roles(UserRole.ADMIN))
):
    """Toggle user active status"""
    user = await db.utilisateurs.find_one({"id": user_id}, {"_id": 0})
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    
    new_status = not user.get("actif", True)
    await db.utilisateurs.update_one(
        {"id": user_id},
        {"$set": {"actif": new_status}}
    )
    
    return {"message": f"Utilisateur {'activé' if new_status else 'désactivé'}", "actif": new_status}

@admin_router.get("/users/{user_id}")
async def get_user_details(
    user_id: str,
    admin: Dict = Depends(require_roles(UserRole.ADMIN))
):
    """Get detailed user information"""
    user = await db.utilisateurs.find_one({"id": user_id}, {"_id": 0, "password_hash": 0})
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    return user

# ==================== LEAVE REQUESTS ROUTES ====================

leave_router = APIRouter(prefix="/api/leave-requests", tags=["Congés"])

@leave_router.post("")
async def create_leave_request(
    leave_data: LeaveRequestCreate,
    user: Dict = Depends(get_current_user)
):
    """Create a new leave request"""
    leave_id = str(uuid.uuid4())
    leave = {
        "id": leave_id,
        "user_id": user["id"],
        "type_conge": leave_data.type_conge,
        "date_debut": leave_data.date_debut,
        "date_fin": leave_data.date_fin,
        "motif": leave_data.motif,
        "statut": LeaveStatus.PENDING,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "reviewed_by": None,
        "reviewed_at": None
    }
    await db.demandes_conges.insert_one(leave)
    return {"message": "Demande de congé créée", "id": leave_id}

@leave_router.get("")
async def get_leave_requests(
    user: Dict = Depends(get_current_user)
):
    """Get leave requests - employees see their own, admin sees all"""
    if user["role"] == UserRole.ADMIN:
        leaves = await db.demandes_conges.find({}, {"_id": 0}).sort("created_at", -1).to_list(100)
    else:
        leaves = await db.demandes_conges.find({"user_id": user["id"]}, {"_id": 0}).sort("created_at", -1).to_list(100)
    
    # Add user names
    for leave in leaves:
        leave_user = await db.utilisateurs.find_one({"id": leave["user_id"]}, {"_id": 0, "nom": 1, "prenom": 1})
        if leave_user:
            leave["user_name"] = f"{leave_user['prenom']} {leave_user['nom']}"
    
    return leaves

@leave_router.put("/{leave_id}/review")
async def review_leave_request(
    leave_id: str,
    status: str = Query(...),
    admin: Dict = Depends(require_roles(UserRole.ADMIN))
):
    """Approve or reject a leave request"""
    if status not in [LeaveStatus.APPROVED, LeaveStatus.REJECTED]:
        raise HTTPException(status_code=400, detail="Statut invalide")
    
    result = await db.demandes_conges.update_one(
        {"id": leave_id},
        {"$set": {
            "statut": status,
            "reviewed_by": admin["id"],
            "reviewed_at": datetime.now(timezone.utc).isoformat()
        }}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Demande non trouvée")
    
    return {"message": f"Demande {'approuvée' if status == LeaveStatus.APPROVED else 'refusée'}"}

# ==================== AVAILABILITY ROUTES ====================

availability_router = APIRouter(prefix="/api/availability", tags=["Disponibilités"])

@availability_router.get("")
async def get_my_availability(user: Dict = Depends(get_current_user)):
    """Get current user's availability"""
    availability = await db.disponibilites.find_one({"user_id": user["id"]}, {"_id": 0})
    if not availability:
        # Create default
        availability = {
            "id": str(uuid.uuid4()),
            "user_id": user["id"],
            "lundi": "09:00-17:00",
            "mardi": "09:00-17:00",
            "mercredi": "09:00-17:00",
            "jeudi": "09:00-17:00",
            "vendredi": "09:00-17:00",
            "notes": "",
            "updated_at": datetime.now(timezone.utc).isoformat()
        }
        await db.disponibilites.insert_one(availability)
    return availability

@availability_router.put("")
async def update_my_availability(
    data: AvailabilityUpdate,
    user: Dict = Depends(get_current_user)
):
    """Update current user's availability"""
    update_dict = {k: v for k, v in data.dict().items() if v is not None}
    update_dict["updated_at"] = datetime.now(timezone.utc).isoformat()
    
    result = await db.disponibilites.update_one(
        {"user_id": user["id"]},
        {"$set": update_dict},
        upsert=True
    )
    return {"message": "Disponibilités mises à jour"}

@availability_router.get("/all")
async def get_all_availability(admin: Dict = Depends(require_roles(UserRole.ADMIN))):
    """Get all employees' availability"""
    availabilities = await db.disponibilites.find({}, {"_id": 0}).to_list(100)
    
    # Add user info
    for avail in availabilities:
        user = await db.utilisateurs.find_one({"id": avail["user_id"]}, {"_id": 0, "nom": 1, "prenom": 1, "poste": 1})
        if user:
            avail["user_name"] = f"{user['prenom']} {user['nom']}"
            avail["poste"] = user.get("poste", "")
    
    return availabilities

# ==================== REQUIRED DOCUMENTS ROUTES ====================

@required_docs_router.post("", response_model=RequiredDocumentResponse)
@required_docs_router.post("/", response_model=RequiredDocumentResponse)
async def create_required_document(
    doc_data: RequiredDocumentCreate,
    background_tasks: BackgroundTasks,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    """Create a required document for a project"""
    # Verify project exists
    project = await db.projets.find_one({"id": doc_data.project_id}, {"_id": 0})
    if not project:
        raise HTTPException(status_code=404, detail="Projet non trouvé")
    
    doc_id = str(uuid.uuid4())
    doc = {
        "id": doc_id,
        "project_id": doc_data.project_id,
        "titre": doc_data.titre,
        "description": doc_data.description,
        "statut": "en_attente",
        "fichier_id": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "uploaded_at": None
    }
    await db.documents_requis.insert_one(doc)
    
    # Log event
    await log_file_event(
        doc_id, user["id"], EventType.REQUIRED_DOC_CREATED,
        {"titre": doc_data.titre, "projet": project["nom"]}
    )
    
    return RequiredDocumentResponse(**doc)

@required_docs_router.get("/project/{project_id}", response_model=List[RequiredDocumentResponse])
async def get_required_documents(
    project_id: str,
    user: Dict = Depends(get_current_user)
):
    """Get all required documents for a project"""
    if not await check_project_access(project_id, user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    docs = await db.documents_requis.find({"project_id": project_id}, {"_id": 0}).to_list(1000)
    return [RequiredDocumentResponse(**d) for d in docs]

@required_docs_router.post("/{doc_id}/upload", response_model=RequiredDocumentResponse)
async def upload_required_document(
    doc_id: str,
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    user: Dict = Depends(get_current_user)
):
    """Upload a file for a required document"""
    # Get the required document
    doc = await db.documents_requis.find_one({"id": doc_id}, {"_id": 0})
    if not doc:
        raise HTTPException(status_code=404, detail="Document requis non trouvé")
    
    # Check project access
    if not await check_project_access(doc["project_id"], user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    # Save file
    file_id = str(uuid.uuid4())
    file_ext = Path(file.filename).suffix
    storage_path = f"{doc['project_id']}/required/{file_id}{file_ext}"
    full_path = STORAGE_DIR / storage_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    
    content = await file.read()
    content_type = file.content_type or mimetypes.guess_type(file.filename)[0] or 'application/octet-stream'
    
    with open(full_path, "wb") as f:
        f.write(content)
    
    # Create file record
    now = datetime.now(timezone.utc).isoformat()
    file_record = {
        "id": file_id,
        "dossier_id": None,
        "project_id": doc["project_id"],
        "utilisateur_upload_id": user["id"],
        "nom_fichier_original": file.filename,
        "chemin_stockage": storage_path,
        "type_mime": content_type,
        "taille_octets": len(content),
        "numero_version": 1,
        "statut": FileStatus.RECEIVED,
        "created_at": now,
        "required_doc_id": doc_id
    }
    await db.fichiers.insert_one(file_record)
    
    # Update required document
    await db.documents_requis.update_one(
        {"id": doc_id},
        {"$set": {
            "statut": "recu",
            "fichier_id": file_id,
            "uploaded_at": now
        }}
    )
    
    # Log event
    project = await db.projets.find_one({"id": doc["project_id"]}, {"_id": 0})
    await log_file_event(
        file_id, user["id"], EventType.REQUIRED_DOC_UPLOADED,
        {"titre": doc["titre"], "fichier": file.filename, "projet": project["nom"] if project else ""}
    )
    
    # Notify staff if uploaded by client
    if user["role"] == UserRole.CLIENT:
        employees = await db.utilisateurs.find(
            {"role": {"$in": [UserRole.ADMIN, UserRole.EMPLOYEE]}},
            {"_id": 0}
        ).to_list(100)
        
        for emp in employees:
            await create_notification(
                emp["id"],
                "document_requis_recu",
                {
                    "document_titre": doc["titre"],
                    "fichier_nom": file.filename,
                    "projet_nom": project["nom"] if project else "Inconnu",
                    "utilisateur": f"{user['prenom']} {user['nom']}"
                }
            )
            
            if emp.get("email"):
                background_tasks.add_task(
                    send_notification_email,
                    emp["email"],
                    f"Document requis reçu - {doc['titre']}",
                    f"""
                    <div style="font-family: Arial, sans-serif; padding: 20px;">
                        <h2 style="color: #0F2942;">Document requis reçu</h2>
                        <p>Le document requis <strong>« {doc['titre']} »</strong> a été téléversé par <strong>{user['prenom']} {user['nom']}</strong>.</p>
                        <ul>
                            <li><strong>Fichier:</strong> {file.filename}</li>
                            <li><strong>Projet:</strong> {project['nom'] if project else 'Inconnu'}</li>
                        </ul>
                        <p>Connectez-vous au portail pour consulter ce fichier.</p>
                    </div>
                    """
                )
    
    # Return updated document
    updated_doc = await db.documents_requis.find_one({"id": doc_id}, {"_id": 0})
    return RequiredDocumentResponse(**updated_doc)

@required_docs_router.delete("/{doc_id}")
async def delete_required_document(
    doc_id: str,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    """Delete a required document"""
    doc = await db.documents_requis.find_one({"id": doc_id}, {"_id": 0})
    if not doc:
        raise HTTPException(status_code=404, detail="Document requis non trouvé")
    
    # Delete associated file if exists
    if doc.get("fichier_id"):
        file = await db.fichiers.find_one({"id": doc["fichier_id"]}, {"_id": 0})
        if file:
            full_path = STORAGE_DIR / file["chemin_stockage"]
            if full_path.exists():
                full_path.unlink()
            await db.fichiers.delete_one({"id": doc["fichier_id"]})
    
    await db.documents_requis.delete_one({"id": doc_id})
    return {"message": "Document requis supprimé avec succès"}

# ==================== PHASE 2: CLIENT PROFILE ROUTES ====================

@clients_router.get("/{client_id}/profile", response_model=ClientExtendedResponse)
async def get_client_profile(client_id: str, user: Dict = Depends(get_current_user)):
    """Get extended client profile with stats"""
    # Check access
    if user["role"] == UserRole.CLIENT and user.get("client_id") != client_id:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    client = await db.clients.find_one({"id": client_id}, {"_id": 0})
    if not client:
        raise HTTPException(status_code=404, detail="Client non trouvé")
    
    # Count projects and files
    projets_count = await db.projets.count_documents({"client_id": client_id, "archive": {"$ne": True}})
    
    # Get all project IDs for this client
    project_ids = [p["id"] async for p in db.projets.find({"client_id": client_id}, {"id": 1})]
    fichiers_count = await db.fichiers.count_documents({"project_id": {"$in": project_ids}, "archive": {"$ne": True}})
    
    return ClientExtendedResponse(
        id=client["id"],
        nom_entreprise=client["nom_entreprise"],
        adresse=client.get("adresse"),
        telephone=client.get("telephone"),
        email_contact=client.get("email_contact"),
        personne_contact=client.get("personne_contact"),
        created_at=client["created_at"],
        statut=client.get("statut", "actif"),
        projets_count=projets_count,
        fichiers_count=fichiers_count
    )

@clients_router.get("/{client_id}/projects")
async def get_client_projects(client_id: str, user: Dict = Depends(get_current_user)):
    """Get all projects for a client with stats"""
    if user["role"] == UserRole.CLIENT and user.get("client_id") != client_id:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    projects = await db.projets.find(
        {"client_id": client_id, "archive": {"$ne": True}}, {"_id": 0}
    ).to_list(1000)
    
    result = []
    for p in projects:
        # Count files
        files_count = await db.fichiers.count_documents({"project_id": p["id"], "archive": {"$ne": True}})
        
        # Get last activity
        last_event = await db.evenements_fichier.find_one(
            {"fichier_id": {"$in": [f["id"] async for f in db.fichiers.find({"project_id": p["id"]}, {"id": 1})]}},
            {"_id": 0},
            sort=[("created_at", -1)]
        )
        
        p["fichiers_count"] = files_count
        p["derniere_activite"] = last_event["created_at"] if last_event else p.get("updated_at")
        result.append(p)
    
    return result

@clients_router.get("/{client_id}/files")
async def get_client_all_files(
    client_id: str,
    project_id: Optional[str] = Query(None),
    statut: Optional[str] = Query(None),
    user: Dict = Depends(get_current_user)
):
    """Get all files across all projects for a client"""
    if user["role"] == UserRole.CLIENT and user.get("client_id") != client_id:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    # Get all project IDs for this client
    project_query = {"client_id": client_id}
    if project_id:
        project_query["id"] = project_id
    
    project_ids = [p["id"] async for p in db.projets.find(project_query, {"id": 1})]
    
    # Build file query
    file_query = {"project_id": {"$in": project_ids}, "archive": {"$ne": True}}
    if statut:
        file_query["statut"] = statut
    
    files = await db.fichiers.find(file_query, {"_id": 0}).sort("created_at", -1).to_list(1000)
    
    result = []
    for f in files:
        project = await db.projets.find_one({"id": f["project_id"]}, {"_id": 0, "nom": 1})
        uploader = await db.utilisateurs.find_one({"id": f["utilisateur_upload_id"]}, {"_id": 0})
        f["project_nom"] = project["nom"] if project else "Inconnu"
        f["uploaded_by_name"] = f"{uploader['prenom']} {uploader['nom']}" if uploader else "Inconnu"
        result.append(f)
    
    return result

@clients_router.get("/{client_id}/required-documents")
async def get_client_all_required_documents(client_id: str, user: Dict = Depends(get_current_user)):
    """Get all required documents across all projects for a client"""
    if user["role"] == UserRole.CLIENT and user.get("client_id") != client_id:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    # Get all project IDs for this client
    project_ids = [p["id"] async for p in db.projets.find({"client_id": client_id}, {"id": 1})]
    
    docs = await db.documents_requis.find(
        {"project_id": {"$in": project_ids}}, {"_id": 0}
    ).to_list(1000)
    
    result = []
    for d in docs:
        project = await db.projets.find_one({"id": d["project_id"]}, {"_id": 0, "nom": 1})
        d["project_nom"] = project["nom"] if project else "Inconnu"
        result.append(d)
    
    return result

@clients_router.put("/{client_id}/status")
async def update_client_status(
    client_id: str,
    statut: str = Query(...),
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    """Update client active/inactive status"""
    if statut not in ["actif", "inactif"]:
        raise HTTPException(status_code=400, detail="Statut invalide")
    
    result = await db.clients.update_one({"id": client_id}, {"$set": {"statut": statut}})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Client non trouvé")
    
    return {"message": f"Statut du client mis à jour: {statut}"}

# ==================== PHASE 2: MESSAGING ROUTES ====================

@messages_router.post("", response_model=MessageResponse)
@messages_router.post("/", response_model=MessageResponse)
async def send_message(
    message_data: MessageCreate,
    background_tasks: BackgroundTasks,
    user: Dict = Depends(get_current_user)
):
    """Send a message to/from a client"""
    # Verify client access
    if user["role"] == UserRole.CLIENT:
        if user.get("client_id") != message_data.client_id:
            raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    # Verify project access if project_id provided
    if message_data.project_id:
        project = await db.projets.find_one({"id": message_data.project_id}, {"_id": 0})
        if not project or project["client_id"] != message_data.client_id:
            raise HTTPException(status_code=404, detail="Projet non trouvé")
    
    message_id = str(uuid.uuid4())
    now = datetime.now(timezone.utc).isoformat()
    
    message = {
        "id": message_id,
        "client_id": message_data.client_id,
        "project_id": message_data.project_id,
        "sender_user_id": user["id"],
        "contenu": message_data.contenu,
        "created_at": now,
        "lu": False
    }
    await db.messages.insert_one(message)
    
    # Log event
    await log_file_event(
        message_id, user["id"], EventType.MESSAGE_SENT,
        {"client_id": message_data.client_id, "project_id": message_data.project_id}
    )
    
    # Notify recipients
    if user["role"] == UserRole.CLIENT:
        # Notify staff
        employees = await db.utilisateurs.find(
            {"role": {"$in": [UserRole.ADMIN, UserRole.EMPLOYEE]}}, {"_id": 0}
        ).to_list(100)
        
        project_name = ""
        if message_data.project_id:
            project = await db.projets.find_one({"id": message_data.project_id}, {"_id": 0})
            project_name = project["nom"] if project else ""
        
        for emp in employees:
            await create_notification(
                emp["id"], "nouveau_message",
                {
                    "expediteur": f"{user['prenom']} {user['nom']}",
                    "projet_nom": project_name,
                    "extrait": message_data.contenu[:100]
                }
            )
            if emp.get("email"):
                background_tasks.add_task(
                    send_notification_email,
                    emp["email"],
                    f"Nouveau message de {user['prenom']} {user['nom']}",
                    f"""
                    <div style="font-family: Arial, sans-serif; padding: 20px;">
                        <h2 style="color: #0F2942;">Nouveau message reçu</h2>
                        <p>Un nouveau message a été reçu de <strong>{user['prenom']} {user['nom']}</strong>.</p>
                        {f'<p><strong>Projet:</strong> {project_name}</p>' if project_name else ''}
                        <p><strong>Message:</strong></p>
                        <p style="background: #f5f5f5; padding: 15px; border-radius: 5px;">{message_data.contenu[:200]}...</p>
                        <p>Connectez-vous au portail pour répondre.</p>
                    </div>
                    """
                )
    else:
        # Notify client users
        client_users = await db.utilisateurs.find(
            {"client_id": message_data.client_id}, {"_id": 0}
        ).to_list(100)
        
        project_name = ""
        if message_data.project_id:
            project = await db.projets.find_one({"id": message_data.project_id}, {"_id": 0})
            project_name = project["nom"] if project else ""
        
        for client_user in client_users:
            await create_notification(
                client_user["id"], "nouveau_message",
                {
                    "expediteur": f"{user['prenom']} {user['nom']} (PEY Consultants)",
                    "projet_nom": project_name,
                    "extrait": message_data.contenu[:100]
                }
            )
            if client_user.get("email"):
                background_tasks.add_task(
                    send_notification_email,
                    client_user["email"],
                    f"Nouveau message de PEY Consultants" + (f" - {project_name}" if project_name else ""),
                    f"""
                    <div style="font-family: Arial, sans-serif; padding: 20px;">
                        <h2 style="color: #0F2942;">Nouveau message reçu</h2>
                        <p>Un nouveau message a été reçu concernant {f'le projet « {project_name} »' if project_name else 'votre dossier'}.</p>
                        <p><strong>Message:</strong></p>
                        <p style="background: #f5f5f5; padding: 15px; border-radius: 5px;">{message_data.contenu[:200]}...</p>
                        <p>Connectez-vous au portail pour consulter et répondre.</p>
                    </div>
                    """
                )
    
    return MessageResponse(
        **message,
        sender_nom=f"{user['prenom']} {user['nom']}",
        sender_role=user["role"],
        attachments=[]
    )

@messages_router.get("/client/{client_id}", response_model=List[MessageResponse])
async def get_client_messages(
    client_id: str,
    project_id: Optional[str] = Query(None),
    user: Dict = Depends(get_current_user)
):
    """Get all messages for a client"""
    if user["role"] == UserRole.CLIENT and user.get("client_id") != client_id:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    query = {"client_id": client_id}
    if project_id:
        query["project_id"] = project_id
    
    messages = await db.messages.find(query, {"_id": 0}).sort("created_at", -1).to_list(1000)
    
    result = []
    for m in messages:
        sender = await db.utilisateurs.find_one({"id": m["sender_user_id"]}, {"_id": 0})
        project = None
        if m.get("project_id"):
            project = await db.projets.find_one({"id": m["project_id"]}, {"_id": 0})
        
        # Get attachments
        attachments = await db.message_attachments.find({"message_id": m["id"]}, {"_id": 0}).to_list(100)
        attachment_files = []
        for att in attachments:
            file = await db.fichiers.find_one({"id": att["file_id"]}, {"_id": 0})
            if file:
                attachment_files.append({"id": file["id"], "nom": file["nom_fichier_original"]})
        
        result.append(MessageResponse(
            **m,
            sender_nom=f"{sender['prenom']} {sender['nom']}" if sender else "Inconnu",
            sender_role=sender["role"] if sender else None,
            attachments=attachment_files,
            project_nom=project["nom"] if project else None
        ))
    
    return result

@messages_router.post("/{message_id}/attachment")
async def add_message_attachment(
    message_id: str,
    file: UploadFile = File(...),
    user: Dict = Depends(get_current_user)
):
    """Add file attachment to a message"""
    message = await db.messages.find_one({"id": message_id}, {"_id": 0})
    if not message:
        raise HTTPException(status_code=404, detail="Message non trouvé")
    
    # Check access
    if user["role"] == UserRole.CLIENT and user.get("client_id") != message["client_id"]:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    # Save file
    file_id = str(uuid.uuid4())
    file_ext = Path(file.filename).suffix
    storage_path = f"messages/{message['client_id']}/{file_id}{file_ext}"
    full_path = STORAGE_DIR / storage_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    
    content = await file.read()
    content_type = file.content_type or mimetypes.guess_type(file.filename)[0] or 'application/octet-stream'
    
    with open(full_path, "wb") as f:
        f.write(content)
    
    # Create file record
    file_record = {
        "id": file_id,
        "dossier_id": None,
        "project_id": message.get("project_id"),
        "utilisateur_upload_id": user["id"],
        "nom_fichier_original": file.filename,
        "chemin_stockage": storage_path,
        "type_mime": content_type,
        "taille_octets": len(content),
        "numero_version": 1,
        "statut": FileStatus.RECEIVED,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "message_attachment": True
    }
    await db.fichiers.insert_one(file_record)
    
    # Link to message
    await db.message_attachments.insert_one({
        "id": str(uuid.uuid4()),
        "message_id": message_id,
        "file_id": file_id
    })
    
    return {"message": "Pièce jointe ajoutée", "file_id": file_id}

@messages_router.put("/{message_id}/read")
async def mark_message_read(message_id: str, user: Dict = Depends(get_current_user)):
    """Mark message as read"""
    message = await db.messages.find_one({"id": message_id}, {"_id": 0})
    if not message:
        raise HTTPException(status_code=404, detail="Message non trouvé")
    
    if user["role"] == UserRole.CLIENT and user.get("client_id") != message["client_id"]:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    await db.messages.update_one({"id": message_id}, {"$set": {"lu": True}})
    return {"message": "Message marqué comme lu"}

# ==================== PHASE 3: FILE COMMENTS ROUTES ====================

@comments_router.post("/file/{file_id}", response_model=FileCommentResponse)
async def add_file_comment(
    file_id: str,
    comment_data: FileCommentCreate,
    user: Dict = Depends(get_current_user)
):
    """Add a comment to a file"""
    file = await db.fichiers.find_one({"id": file_id}, {"_id": 0})
    if not file:
        raise HTTPException(status_code=404, detail="Fichier non trouvé")
    
    # Check project access
    if not await check_project_access(file["project_id"], user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    comment_id = str(uuid.uuid4())
    now = datetime.now(timezone.utc).isoformat()
    
    comment = {
        "id": comment_id,
        "file_id": file_id,
        "user_id": user["id"],
        "contenu": comment_data.contenu,
        "created_at": now
    }
    await db.file_comments.insert_one(comment)
    
    # Log event
    await log_file_event(
        file_id, user["id"], EventType.COMMENT_ADDED,
        {"fichier": file["nom_fichier_original"], "extrait": comment_data.contenu[:50]}
    )
    
    return FileCommentResponse(
        **comment,
        user_nom=f"{user['prenom']} {user['nom']}",
        user_role=user["role"]
    )

@comments_router.get("/file/{file_id}", response_model=List[FileCommentResponse])
async def get_file_comments(file_id: str, user: Dict = Depends(get_current_user)):
    """Get all comments for a file"""
    file = await db.fichiers.find_one({"id": file_id}, {"_id": 0})
    if not file:
        raise HTTPException(status_code=404, detail="Fichier non trouvé")
    
    if not await check_project_access(file["project_id"], user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    comments = await db.file_comments.find({"file_id": file_id}, {"_id": 0}).sort("created_at", 1).to_list(1000)
    
    result = []
    for c in comments:
        commenter = await db.utilisateurs.find_one({"id": c["user_id"]}, {"_id": 0})
        result.append(FileCommentResponse(
            **c,
            user_nom=f"{commenter['prenom']} {commenter['nom']}" if commenter else "Inconnu",
            user_role=commenter["role"] if commenter else None
        ))
    
    return result

# ==================== PHASE 3: FILE APPROVAL ROUTES ====================

@approvals_router.post("/file/{file_id}", response_model=FileApprovalResponse)
async def approve_or_reject_file(
    file_id: str,
    approval_data: FileApprovalCreate,
    background_tasks: BackgroundTasks,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    """Approve, reject, or request corrections for a file"""
    file = await db.fichiers.find_one({"id": file_id}, {"_id": 0})
    if not file:
        raise HTTPException(status_code=404, detail="Fichier non trouvé")
    
    if approval_data.status not in ["approuve", "refuse", "corrections_demandees"]:
        raise HTTPException(status_code=400, detail="Statut invalide")
    
    # Require comment for rejection or corrections
    if approval_data.status in ["refuse", "corrections_demandees"] and not approval_data.commentaire:
        raise HTTPException(status_code=400, detail="Un commentaire est requis pour refuser ou demander des corrections")
    
    approval_id = str(uuid.uuid4())
    now = datetime.now(timezone.utc).isoformat()
    
    approval = {
        "id": approval_id,
        "file_id": file_id,
        "status": approval_data.status,
        "reviewer_user_id": user["id"],
        "commentaire": approval_data.commentaire,
        "created_at": now
    }
    await db.file_approvals.insert_one(approval)
    
    # Update file status
    new_status = {
        "approuve": FileStatus.APPROVED,
        "refuse": FileStatus.REJECTED,
        "corrections_demandees": FileStatus.TO_COMPLETE
    }[approval_data.status]
    
    await db.fichiers.update_one({"id": file_id}, {"$set": {"statut": new_status}})
    
    # Log event
    event_type = {
        "approuve": EventType.APPROVAL_GRANTED,
        "refuse": EventType.APPROVAL_REJECTED,
        "corrections_demandees": EventType.CORRECTIONS_REQUESTED
    }[approval_data.status]
    
    await log_file_event(
        file_id, user["id"], event_type,
        {"fichier": file["nom_fichier_original"], "commentaire": approval_data.commentaire}
    )
    
    # Notify file uploader
    uploader = await db.utilisateurs.find_one({"id": file["utilisateur_upload_id"]}, {"_id": 0})
    if uploader and uploader["role"] == UserRole.CLIENT:
        project = await db.projets.find_one({"id": file["project_id"]}, {"_id": 0})
        
        status_labels = {
            "approuve": "approuvé",
            "refuse": "refusé",
            "corrections_demandees": "nécessite des corrections"
        }
        
        await create_notification(
            uploader["id"], "statut_fichier",
            {
                "fichier_nom": file["nom_fichier_original"],
                "projet_nom": project["nom"] if project else "Inconnu",
                "nouveau_statut": status_labels[approval_data.status],
                "commentaire": approval_data.commentaire
            }
        )
        
        if uploader.get("email"):
            background_tasks.add_task(
                send_notification_email,
                uploader["email"],
                f"Document {status_labels[approval_data.status]} - {file['nom_fichier_original']}",
                f"""
                <div style="font-family: Arial, sans-serif; padding: 20px;">
                    <h2 style="color: #0F2942;">Mise à jour de votre document</h2>
                    <p>Votre document <strong>« {file['nom_fichier_original']} »</strong> a été <strong>{status_labels[approval_data.status]}</strong>.</p>
                    {f'<p><strong>Projet:</strong> {project["nom"]}</p>' if project else ''}
                    {f'<p><strong>Commentaire:</strong> {approval_data.commentaire}</p>' if approval_data.commentaire else ''}
                    <p>Connectez-vous au portail pour plus de détails.</p>
                </div>
                """
            )
    
    return FileApprovalResponse(
        **approval,
        reviewer_nom=f"{user['prenom']} {user['nom']}"
    )

@approvals_router.get("/file/{file_id}", response_model=List[FileApprovalResponse])
async def get_file_approvals(file_id: str, user: Dict = Depends(get_current_user)):
    """Get approval history for a file"""
    file = await db.fichiers.find_one({"id": file_id}, {"_id": 0})
    if not file:
        raise HTTPException(status_code=404, detail="Fichier non trouvé")
    
    if not await check_project_access(file["project_id"], user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    approvals = await db.file_approvals.find({"file_id": file_id}, {"_id": 0}).sort("created_at", -1).to_list(100)
    
    result = []
    for a in approvals:
        reviewer = await db.utilisateurs.find_one({"id": a["reviewer_user_id"]}, {"_id": 0})
        result.append(FileApprovalResponse(
            **a,
            reviewer_nom=f"{reviewer['prenom']} {reviewer['nom']}" if reviewer else "Inconnu"
        ))
    
    return result

# ==================== PHASE 3: ARCHIVE ROUTES ====================

@archive_router.post("/project/{project_id}")
async def archive_project(
    project_id: str,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    """Archive a project (soft delete)"""
    project = await db.projets.find_one({"id": project_id}, {"_id": 0})
    if not project:
        raise HTTPException(status_code=404, detail="Projet non trouvé")
    
    await db.projets.update_one({"id": project_id}, {"$set": {"archive": True, "archive_date": datetime.now(timezone.utc).isoformat()}})
    
    # Log event
    await log_file_event(
        project_id, user["id"], EventType.PROJECT_ARCHIVED,
        {"projet": project["nom"]}
    )
    
    return {"message": "Projet archivé avec succès"}

@archive_router.post("/project/{project_id}/restore")
async def restore_project(
    project_id: str,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    """Restore an archived project"""
    result = await db.projets.update_one(
        {"id": project_id},
        {"$set": {"archive": False}, "$unset": {"archive_date": ""}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Projet non trouvé")
    
    project = await db.projets.find_one({"id": project_id}, {"_id": 0})
    await log_file_event(
        project_id, user["id"], EventType.PROJECT_RESTORED,
        {"projet": project["nom"] if project else "Inconnu"}
    )
    
    return {"message": "Projet restauré avec succès"}

@archive_router.post("/file/{file_id}")
async def archive_file(
    file_id: str,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    """Archive a file (soft delete)"""
    file = await db.fichiers.find_one({"id": file_id}, {"_id": 0})
    if not file:
        raise HTTPException(status_code=404, detail="Fichier non trouvé")
    
    await db.fichiers.update_one({"id": file_id}, {"$set": {"archive": True, "archive_date": datetime.now(timezone.utc).isoformat()}})
    
    await log_file_event(
        file_id, user["id"], EventType.FILE_ARCHIVED,
        {"fichier": file["nom_fichier_original"]}
    )
    
    return {"message": "Fichier archivé avec succès"}

@archive_router.post("/file/{file_id}/restore")
async def restore_file(
    file_id: str,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    """Restore an archived file"""
    result = await db.fichiers.update_one(
        {"id": file_id},
        {"$set": {"archive": False}, "$unset": {"archive_date": ""}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Fichier non trouvé")
    
    file = await db.fichiers.find_one({"id": file_id}, {"_id": 0})
    await log_file_event(
        file_id, user["id"], EventType.FILE_RESTORED,
        {"fichier": file["nom_fichier_original"] if file else "Inconnu"}
    )
    
    return {"message": "Fichier restauré avec succès"}

@archive_router.get("/projects")
async def get_archived_projects(user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))):
    """Get all archived projects"""
    projects = await db.projets.find({"archive": True}, {"_id": 0}).to_list(1000)
    
    result = []
    for p in projects:
        client = await db.clients.find_one({"id": p["client_id"]}, {"_id": 0})
        p["client_nom"] = client["nom_entreprise"] if client else None
        result.append(p)
    
    return result

@archive_router.get("/files")
async def get_archived_files(user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))):
    """Get all archived files"""
    files = await db.fichiers.find({"archive": True}, {"_id": 0}).to_list(1000)
    
    result = []
    for f in files:
        project = await db.projets.find_one({"id": f["project_id"]}, {"_id": 0})
        f["project_nom"] = project["nom"] if project else "Inconnu"
        result.append(f)
    
    return result

# ==================== PHASE 3: EXPORT ROUTES ====================

@export_router.get("/project/{project_id}")
async def export_project_zip(
    project_id: str,
    approved_only: bool = Query(False),
    user: Dict = Depends(get_current_user)
):
    """Export project files as ZIP"""
    import zipfile
    import io
    from fastapi.responses import StreamingResponse
    
    if not await check_project_access(project_id, user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    project = await db.projets.find_one({"id": project_id}, {"_id": 0})
    if not project:
        raise HTTPException(status_code=404, detail="Projet non trouvé")
    
    # Build file query
    file_query = {"project_id": project_id, "archive": {"$ne": True}}
    if approved_only:
        file_query["statut"] = FileStatus.APPROVED
    
    files = await db.fichiers.find(file_query, {"_id": 0}).to_list(1000)
    
    # Create ZIP in memory
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            file_path = STORAGE_DIR / f["chemin_stockage"]
            if file_path.exists():
                # Get folder name if exists
                folder_name = ""
                if f.get("dossier_id"):
                    folder = await db.dossiers.find_one({"id": f["dossier_id"]}, {"_id": 0})
                    if folder:
                        folder_name = folder["nom"] + "/"
                
                # Build archive path: Project/Folder/v1_filename
                archive_path = f"{project['nom']}/{folder_name}v{f['numero_version']}_{f['nom_fichier_original']}"
                zf.write(file_path, archive_path)
    
    zip_buffer.seek(0)
    
    # Sanitize filename
    safe_project_name = "".join(c if c.isalnum() or c in (' ', '-', '_') else '_' for c in project['nom'])
    filename = f"{safe_project_name}{'_approuves' if approved_only else ''}.zip"
    
    return StreamingResponse(
        zip_buffer,
        media_type="application/zip",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )

# ==================== ROOT ROUTE ====================

@api_router.get("/")
async def root():
    return {"message": "API PEY Consultants", "version": "1.0.0"}

@api_router.get("/health")
async def health():
    return {"status": "ok", "timestamp": datetime.now(timezone.utc).isoformat()}

# Include all routers
app.include_router(api_router)
app.include_router(auth_router)
app.include_router(clients_router)
app.include_router(projects_router)
app.include_router(folders_router)
app.include_router(files_router)
app.include_router(notifications_router)
app.include_router(contact_router)
app.include_router(admin_router)
app.include_router(required_docs_router)
app.include_router(messages_router)
app.include_router(comments_router)
app.include_router(approvals_router)
app.include_router(archive_router)
app.include_router(export_router)
app.include_router(leave_router)
app.include_router(availability_router)
app.include_router(invitations_router)

# CMS Routers
from routers.cms_router import cms_router, cms_public_router
app.include_router(cms_router)
app.include_router(cms_public_router)

# Search Router
from routers.search_router import search_router
app.include_router(search_router)

# Academy Routers
from routers.academy_router import academy_router, academy_public_router
app.include_router(academy_router)
app.include_router(academy_public_router)

# Serve uploaded CMS media files
os.makedirs("/app/uploads/cms", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="/app/uploads"), name="uploads")

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    # Create indexes
    await db.utilisateurs.create_index("email", unique=True)
    await db.utilisateurs.create_index("id", unique=True)
    await db.clients.create_index("id", unique=True)
    await db.projets.create_index("id", unique=True)
    await db.dossiers.create_index("id", unique=True)
    await db.fichiers.create_index("id", unique=True)
    await db.fichiers.create_index([("nom_fichier_original", "text")])
    await db.notifications.create_index("id", unique=True)
    await db.notifications.create_index([("user_id", 1), ("lu", 1)])
    await db.evenements_fichier.create_index("id", unique=True)
    await db.soumissions_contact.create_index("id", unique=True)
    await db.membres_projet.create_index("id", unique=True)
    await db.documents_requis.create_index("id", unique=True)
    await db.documents_requis.create_index("project_id")
    await db.invitations.create_index("id", unique=True)
    await db.invitations.create_index("token", unique=True)
    await db.invitations.create_index("email")
    # Phase 2 & 3 indexes
    await db.messages.create_index("id", unique=True)
    await db.messages.create_index([("client_id", 1), ("created_at", -1)])
    await db.message_attachments.create_index("message_id")
    await db.file_comments.create_index("id", unique=True)
    await db.file_comments.create_index("file_id")
    await db.file_approvals.create_index("id", unique=True)
    await db.file_approvals.create_index("file_id")
    
    # CMS indexes
    await db.cms_pages.create_index("slug", unique=True)
    await db.cms_services.create_index("slug", unique=True)
    await db.cms_services.create_index("order")
    await db.cms_formations.create_index("slug", unique=True)
    await db.cms_formations.create_index("order")
    await db.cms_team.create_index("slug", unique=True)
    await db.cms_team.create_index("order")
    await db.cms_projects.create_index("slug", unique=True)
    await db.cms_projects.create_index("order")
    await db.cms_partners.create_index("order")
    
    # Create default admin if not exists
    admin = await db.utilisateurs.find_one({"email": "admin@peyconsultants.ca"}, {"_id": 0})
    if not admin:
        admin_user = {
            "id": str(uuid.uuid4()),
            "email": "admin@peyconsultants.ca",
            "password_hash": hash_password("Admin123!"),
            "nom": "Administrateur",
            "prenom": "PEY",
            "role": UserRole.ADMIN,
            "client_id": None,
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        await db.utilisateurs.insert_one(admin_user)
        logger.info("Admin user created: admin@peyconsultants.ca / Admin123!")

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
