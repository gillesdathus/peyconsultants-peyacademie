"""
PEY Consultants - Authentication Router
"""
import uuid
from datetime import datetime, timezone
from typing import Dict
from fastapi import APIRouter, HTTPException, Depends
from database import db
from models import UserCreate, UserLogin, UserResponse, TokenResponse
from utils import hash_password, verify_password, create_token, get_current_user

router = APIRouter(prefix="/api/auth", tags=["Authentification"])

@router.post("/register", response_model=TokenResponse)
async def register(user_data: UserCreate):
    existing = await db.utilisateurs.find_one({"email": user_data.email}, {"_id": 0})
    if existing:
        raise HTTPException(status_code=400, detail="Un compte avec ce courriel existe déjà")
    
    user_id = str(uuid.uuid4())
    user = {
        "id": user_id,
        "email": user_data.email,
        "password_hash": hash_password(user_data.password),
        "nom": user_data.nom,
        "prenom": user_data.prenom,
        "role": user_data.role,
        "client_id": None,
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

@router.post("/login", response_model=TokenResponse)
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

@router.get("/me", response_model=UserResponse)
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
