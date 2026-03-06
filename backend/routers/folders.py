"""
PEY Consultants - Folders Router
"""
import uuid
from datetime import datetime, timezone
from typing import Dict, List
from fastapi import APIRouter, HTTPException, Depends
from database import db
from models import UserRole, FolderCreate, FolderResponse
from utils import get_current_user, require_roles, check_project_access

router = APIRouter(prefix="/api/folders", tags=["Dossiers"])

@router.post("/", response_model=FolderResponse)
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
        "dossier_parent_id": folder_data.parent_id,
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    await db.dossiers.insert_one(folder)
    return FolderResponse(**folder)

@router.get("/project/{project_id}", response_model=List[FolderResponse])
async def get_project_folders(
    project_id: str,
    user: Dict = Depends(get_current_user)
):
    if not await check_project_access(project_id, user):
        raise HTTPException(status_code=403, detail="Accès non autorisé")
    
    folders = await db.dossiers.find({"project_id": project_id}, {"_id": 0}).to_list(1000)
    return [FolderResponse(**f) for f in folders]

@router.delete("/{folder_id}")
async def delete_folder(
    folder_id: str,
    user: Dict = Depends(require_roles(UserRole.ADMIN, UserRole.EMPLOYEE))
):
    folder = await db.dossiers.find_one({"id": folder_id}, {"_id": 0})
    if not folder:
        raise HTTPException(status_code=404, detail="Dossier non trouvé")
    
    await db.dossiers.delete_one({"id": folder_id})
    await db.fichiers.delete_many({"dossier_id": folder_id})
    await db.dossiers.delete_many({"dossier_parent_id": folder_id})
    
    return {"message": "Dossier supprimé avec succès"}
