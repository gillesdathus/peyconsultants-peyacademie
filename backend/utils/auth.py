"""
PEY Consultants - Authentication Utilities
"""
import bcrypt
import jwt
from datetime import datetime, timezone, timedelta
from typing import Dict
from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from config import JWT_SECRET, JWT_ALGORITHM, JWT_EXPIRATION_HOURS
from database import db
from models import UserRole

security = HTTPBearer()

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode(), hashed.encode())

def create_token(user_id: str, email: str, role: str) -> str:
    payload = {
        "user_id": user_id,
        "email": email,
        "role": role,
        "exp": datetime.now(timezone.utc) + timedelta(hours=JWT_EXPIRATION_HOURS)
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

def decode_token(token: str) -> Dict:
    try:
        return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Le jeton a expiré")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Jeton invalide")

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> Dict:
    payload = decode_token(credentials.credentials)
    user = await db.utilisateurs.find_one({"id": payload["user_id"]}, {"_id": 0})
    if not user:
        raise HTTPException(status_code=401, detail="Utilisateur non trouvé")
    return user

def require_roles(*roles):
    async def role_checker(user: Dict = Depends(get_current_user)):
        if user["role"] not in roles:
            raise HTTPException(status_code=403, detail="Accès non autorisé")
        return user
    return role_checker

async def check_project_access(project_id: str, user: Dict) -> bool:
    """Check if user has access to a project"""
    if user["role"] in [UserRole.ADMIN, UserRole.EMPLOYEE]:
        return True
    
    project = await db.projets.find_one({"id": project_id}, {"_id": 0})
    if not project:
        return False
    
    if user.get("client_id") == project.get("client_id"):
        return True
    
    member = await db.membres_projet.find_one({
        "project_id": project_id,
        "user_id": user["id"]
    }, {"_id": 0})
    
    return member is not None
