"""
Search Router - Recherche globale dans le portail et le CMS
"""
from fastapi import APIRouter, Query, Depends
from typing import Optional
from database import db
from utils import get_current_user

search_router = APIRouter(prefix="/api/search", tags=["Recherche"])


@search_router.get("")
async def global_search(
    q: str = Query(..., min_length=1),
    current_user: dict = Depends(get_current_user)
):
    """Recherche globale dans projets, fichiers, messages et contenu CMS"""
    regex = {"$regex": q, "$options": "i"}
    results = {"projets": [], "fichiers": [], "messages": [], "services": [], "formations": []}

    # Search projects
    if current_user["role"] in ["administrateur", "employe"]:
        projets = await db.projets.find(
            {"$or": [{"nom": regex}, {"description": regex}]},
            {"_id": 0}
        ).limit(10).to_list(10)
    else:
        projets = await db.projets.find(
            {"client_id": current_user.get("client_id"), "$or": [{"nom": regex}, {"description": regex}]},
            {"_id": 0}
        ).limit(10).to_list(10)
    for p in projets:
        client = await db.clients.find_one({"id": p["client_id"]}, {"_id": 0, "nom_entreprise": 1})
        results["projets"].append({
            "id": p["id"],
            "nom": p["nom"],
            "description": p.get("description", ""),
            "statut": p.get("statut", ""),
            "client_nom": client["nom_entreprise"] if client else "",
        })

    # Search files
    file_query = {"nom_fichier_original": regex}
    if current_user["role"] == "client":
        accessible = await db.projets.find(
            {"client_id": current_user.get("client_id")}, {"_id": 0, "id": 1}
        ).to_list(1000)
        file_query["project_id"] = {"$in": [p["id"] for p in accessible]}

    fichiers = await db.fichiers.find(file_query, {"_id": 0}).limit(10).to_list(10)
    for f in fichiers:
        project = await db.projets.find_one({"id": f["project_id"]}, {"_id": 0, "nom": 1})
        results["fichiers"].append({
            "id": f["id"],
            "nom_fichier": f["nom_fichier_original"],
            "project_id": f["project_id"],
            "project_nom": project["nom"] if project else "",
            "statut": f.get("statut", ""),
        })

    # Search messages
    msg_query = {"contenu": regex}
    if current_user["role"] == "client":
        msg_query["client_id"] = current_user.get("client_id")
    messages = await db.messages.find(msg_query, {"_id": 0}).limit(10).to_list(10)
    for m in messages:
        sender = await db.utilisateurs.find_one({"id": m["sender_user_id"]}, {"_id": 0, "nom": 1, "prenom": 1})
        results["messages"].append({
            "id": m["id"],
            "contenu": m["contenu"][:100],
            "sender_nom": f"{sender['prenom']} {sender['nom']}" if sender else "",
            "created_at": m.get("created_at", ""),
        })

    # Search CMS services (public content)
    services = await db.cms_services.find(
        {"$or": [{"title": regex}, {"short_description": regex}], "status": "publie"},
    ).limit(5).to_list(5)
    for s in services:
        results["services"].append({
            "id": str(s["_id"]),
            "title": s["title"],
            "slug": s["slug"],
            "short_description": s.get("short_description", ""),
        })

    # Search CMS formations (public content)
    formations = await db.cms_formations.find(
        {"$or": [{"title": regex}, {"short_intro": regex}], "status": "publie"},
    ).limit(5).to_list(5)
    for f in formations:
        results["formations"].append({
            "id": str(f["_id"]),
            "title": f["title"],
            "slug": f["slug"],
            "short_intro": f.get("short_intro", ""),
        })

    total = sum(len(v) for v in results.values())
    return {"query": q, "total": total, "results": results}
