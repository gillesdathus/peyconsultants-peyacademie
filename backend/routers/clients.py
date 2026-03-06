"""
PEY Consultants - Clients Router
"""
import uuid
from datetime import datetime, timezone
from typing import Dict, List
from fastapi import APIRouter, HTTPException, Depends
from database import db
from models import UserRole, ClientCreate, ClientResponse
from utils import get_current_user, require_roles

router = APIRouter(prefix="/api/clients", tags=["Clients"])

@router.post("", response_model=ClientResponse)
@router.post("/", response_model=ClientResponse)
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

@router.get("", response_model=List[ClientResponse])
@router.get("/", response_model=List[ClientResponse])
async def get_clients(user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))):
    clients = await db.clients.find({}, {"_id": 0}).to_list(1000)
    return [ClientResponse(**c) for c in clients]

@router.get("/{client_id}", response_model=ClientResponse)
async def get_client(client_id: str, user: Dict = Depends(get_current_user)):
    if user["role"] == UserRole.CLIENT and user.get("client_id") != client_id:
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    client = await db.clients.find_one({"id": client_id}, {"_id": 0})
    if not client:
        raise HTTPException(status_code=404, detail="Client non trouvé")
    return ClientResponse(**client)

@router.put("/{client_id}", response_model=ClientResponse)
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

@router.delete("/{client_id}")
async def delete_client(
    client_id: str,
    user: Dict = Depends(require_roles(UserRole.ADMIN))
):
    result = await db.clients.delete_one({"id": client_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Client non trouvé")
    return {"message": "Client supprimé avec succès"}
