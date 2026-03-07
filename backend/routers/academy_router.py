"""
PEY aCADemie - Backend API Router
Handles all CRUD operations for the academy module
"""
from fastapi import APIRouter, HTTPException, Depends, Query, Request
from typing import List, Optional
from datetime import datetime, timezone
from bson import ObjectId
import os
import logging

from database import db
from models.academy_models import (
    CategoryCreate, CategoryUpdate, CategoryResponse,
    InstructorCreate, InstructorUpdate, InstructorResponse,
    TrainingCreate, TrainingUpdate, TrainingResponse, TrainingStatus,
    RegistrationCreate, RegistrationUpdate, RegistrationResponse, RegistrationStatus,
    AcademySettingsUpdate, AcademySettingsResponse, StripeSettings,
    PaymentStatus,
)
from utils import get_current_user

logger = logging.getLogger("pey-api.academy")

# Routers
academy_router = APIRouter(prefix="/api/academy", tags=["Academy Admin"])
academy_public_router = APIRouter(prefix="/api/public/academy", tags=["Academy Public"])

ACADEMY_ALLOWED_ROLES = {"administrateur", "employe"}

def check_academy_access(current_user: dict):
    if current_user.get("role") not in ACADEMY_ALLOWED_ROLES:
        raise HTTPException(status_code=403, detail="Acces non autorise")

def serialize_doc(doc):
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc

def serialize_docs(docs):
    return [serialize_doc(d) for d in docs]

now = lambda: datetime.now(timezone.utc)


# ==================== CATEGORIES ====================

@academy_router.get("/categories", response_model=List[CategoryResponse])
async def list_categories(current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    cats = await db.academy_categories.find().sort("order", 1).to_list(500)
    return serialize_docs(cats)

@academy_router.post("/categories", response_model=CategoryResponse)
async def create_category(data: CategoryCreate, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    doc = data.dict()
    doc["created_at"] = now()
    result = await db.academy_categories.insert_one(doc)
    doc["id"] = str(result.inserted_id)
    del doc["_id"]
    return doc

@academy_router.put("/categories/{cat_id}", response_model=CategoryResponse)
async def update_category(cat_id: str, data: CategoryUpdate, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    update = {k: v for k, v in data.dict().items() if v is not None}
    if not update:
        raise HTTPException(400, "Aucune donnee a mettre a jour")
    await db.academy_categories.update_one({"_id": ObjectId(cat_id)}, {"$set": update})
    doc = await db.academy_categories.find_one({"_id": ObjectId(cat_id)})
    if not doc:
        raise HTTPException(404, "Categorie non trouvee")
    return serialize_doc(doc)

@academy_router.delete("/categories/{cat_id}")
async def delete_category(cat_id: str, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    result = await db.academy_categories.delete_one({"_id": ObjectId(cat_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Categorie non trouvee")
    return {"message": "Categorie supprimee"}


# ==================== INSTRUCTORS ====================

@academy_router.get("/instructors", response_model=List[InstructorResponse])
async def list_instructors(current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    docs = await db.academy_instructors.find().sort("order", 1).to_list(500)
    return serialize_docs(docs)

@academy_router.post("/instructors", response_model=InstructorResponse)
async def create_instructor(data: InstructorCreate, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    doc = data.dict()
    doc["created_at"] = now()
    result = await db.academy_instructors.insert_one(doc)
    doc["id"] = str(result.inserted_id)
    del doc["_id"]
    return doc

@academy_router.put("/instructors/{inst_id}", response_model=InstructorResponse)
async def update_instructor(inst_id: str, data: InstructorUpdate, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    update = {k: v for k, v in data.dict().items() if v is not None}
    if not update:
        raise HTTPException(400, "Aucune donnee a mettre a jour")
    await db.academy_instructors.update_one({"_id": ObjectId(inst_id)}, {"$set": update})
    doc = await db.academy_instructors.find_one({"_id": ObjectId(inst_id)})
    if not doc:
        raise HTTPException(404, "Instructeur non trouve")
    return serialize_doc(doc)

@academy_router.delete("/instructors/{inst_id}")
async def delete_instructor(inst_id: str, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    result = await db.academy_instructors.delete_one({"_id": ObjectId(inst_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Instructeur non trouve")
    return {"message": "Instructeur supprime"}


# ==================== TRAININGS ====================

@academy_router.get("/trainings", response_model=List[TrainingResponse])
async def list_trainings(current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    docs = await db.academy_trainings.find().sort("order", 1).to_list(500)
    return serialize_docs(docs)

@academy_router.get("/trainings/{training_id}", response_model=TrainingResponse)
async def get_training(training_id: str, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    doc = await db.academy_trainings.find_one({"_id": ObjectId(training_id)})
    if not doc:
        raise HTTPException(404, "Formation non trouvee")
    return serialize_doc(doc)

@academy_router.post("/trainings", response_model=TrainingResponse)
async def create_training(data: TrainingCreate, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    doc = data.dict()
    doc["created_at"] = now()
    doc["updated_at"] = now()
    result = await db.academy_trainings.insert_one(doc)
    doc["id"] = str(result.inserted_id)
    del doc["_id"]
    return doc

@academy_router.put("/trainings/{training_id}", response_model=TrainingResponse)
async def update_training(training_id: str, data: TrainingUpdate, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    update = {k: v for k, v in data.dict(exclude_unset=True).items()}
    if not update:
        raise HTTPException(400, "Aucune donnee")
    update["updated_at"] = now()
    await db.academy_trainings.update_one({"_id": ObjectId(training_id)}, {"$set": update})
    doc = await db.academy_trainings.find_one({"_id": ObjectId(training_id)})
    if not doc:
        raise HTTPException(404, "Formation non trouvee")
    return serialize_doc(doc)

@academy_router.delete("/trainings/{training_id}")
async def delete_training(training_id: str, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    result = await db.academy_trainings.delete_one({"_id": ObjectId(training_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Formation non trouvee")
    return {"message": "Formation supprimee"}


# ==================== REGISTRATIONS ====================

@academy_router.get("/registrations", response_model=List[RegistrationResponse])
async def list_registrations(
    status: Optional[str] = None,
    current_user: dict = Depends(get_current_user)
):
    check_academy_access(current_user)
    query = {}
    if status:
        query["status"] = status
    docs = await db.academy_registrations.find(query).sort("created_at", -1).to_list(500)
    results = []
    for d in docs:
        d = serialize_doc(d)
        training = await db.academy_trainings.find_one({"_id": ObjectId(d["training_id"])}) if d.get("training_id") else None
        d["training_title"] = training["title"] if training else None
        results.append(d)
    return results

@academy_router.put("/registrations/{reg_id}")
async def update_registration(reg_id: str, data: RegistrationUpdate, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    update = {k: v for k, v in data.dict(exclude_unset=True).items()}
    update["updated_at"] = now()
    await db.academy_registrations.update_one({"_id": ObjectId(reg_id)}, {"$set": update})
    doc = await db.academy_registrations.find_one({"_id": ObjectId(reg_id)})
    if not doc:
        raise HTTPException(404, "Inscription non trouvee")
    return serialize_doc(doc)

@academy_router.delete("/registrations/{reg_id}")
async def delete_registration(reg_id: str, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    result = await db.academy_registrations.delete_one({"_id": ObjectId(reg_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Inscription non trouvee")
    return {"message": "Inscription supprimee"}


# ==================== PAYMENTS ====================

@academy_router.get("/payments")
async def list_payments(current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    docs = await db.payment_transactions.find({"source": "academy"}).sort("created_at", -1).to_list(500)
    return serialize_docs(docs)


# ==================== SETTINGS ====================

@academy_router.get("/settings", response_model=AcademySettingsResponse)
async def get_settings(current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    doc = await db.academy_settings.find_one({"_id": "main"})
    if not doc:
        doc = _default_settings()
        await db.academy_settings.insert_one(doc)
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc

@academy_router.put("/settings", response_model=AcademySettingsResponse)
async def update_settings(data: AcademySettingsUpdate, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    update = {k: v for k, v in data.dict(exclude_unset=True).items()}
    if "stripe_settings" in update and update["stripe_settings"] is not None:
        update["stripe_settings"] = update["stripe_settings"] if isinstance(update["stripe_settings"], dict) else update["stripe_settings"].dict()
    update["updated_at"] = now()
    await db.academy_settings.update_one({"_id": "main"}, {"$set": update}, upsert=True)
    doc = await db.academy_settings.find_one({"_id": "main"})
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc

def _default_settings():
    return {
        "_id": "main",
        "intro_title": "PEY aCADemie",
        "intro_text": "Bienvenue a PEY aCADemie, la plateforme de formation professionnelle developpee par PEY Consultants pour les ingenieurs, techniciens et entreprises industrielles.\n\nLe nom aCADemie met en evidence le terme CAD, une reference au Computer-Aided Design, largement utilise dans les domaines de l'ingenierie et de la conception technique.\n\nPEY aCADemie vise a transmettre l'expertise technique et l'experience industrielle de PEY Consultants a travers des formations structurees offertes en presentiel, a distance et, a terme, via une plateforme d'apprentissage en ligne.",
        "hero_image_url": None,
        "hero_subtitle": "La plateforme de formation professionnelle de PEY Consultants",
        "cta_text": "Explorer les formations",
        "cta_url": "/academie#catalogue",
        "enterprise_section_title": "Formations pour entreprises",
        "enterprise_section_text": "PEY aCADemie offre des programmes sur mesure pour les entreprises industrielles souhaitant former leurs equipes aux meilleures pratiques en ingenierie et en conception technique.",
        "notification_email": "academie@peyconsultants.ca",
        "stripe_settings": {"publishable_key": "", "secret_key": "", "webhook_secret": "", "mode": "test"},
        "updated_at": now(),
    }


# ==================== PUBLIC ENDPOINTS ====================

@academy_public_router.get("/categories")
async def public_categories():
    cats = await db.academy_categories.find({"is_active": True}).sort("order", 1).to_list(500)
    return serialize_docs(cats)

@academy_public_router.get("/instructors")
async def public_instructors():
    docs = await db.academy_instructors.find({"is_active": True}).sort("order", 1).to_list(500)
    return serialize_docs(docs)

@academy_public_router.get("/trainings")
async def public_trainings(
    category: Optional[str] = None,
    featured_only: bool = False,
):
    query = {"status": "publie"}
    if category:
        query["category_id"] = category
    if featured_only:
        query["is_featured"] = True
    docs = await db.academy_trainings.find(query).sort("order", 1).to_list(500)
    results = serialize_docs(docs)
    # Enrich with category and instructor names
    for r in results:
        if r.get("category_id"):
            try:
                cat = await db.academy_categories.find_one({"_id": ObjectId(r["category_id"])})
                r["category_name"] = cat["name"] if cat else None
            except Exception:
                r["category_name"] = None
        if r.get("instructor_ids"):
            instructors = []
            for iid in r["instructor_ids"]:
                try:
                    inst = await db.academy_instructors.find_one({"_id": ObjectId(iid)})
                    if inst:
                        instructors.append({"id": str(inst["_id"]), "name": inst["name"], "title": inst.get("title"), "photo_url": inst.get("photo_url")})
                except Exception:
                    pass
            r["instructors"] = instructors
    return results

@academy_public_router.get("/trainings/{slug}")
async def public_training_by_slug(slug: str):
    doc = await db.academy_trainings.find_one({"slug": slug, "status": "publie"})
    if not doc:
        raise HTTPException(404, "Formation non trouvee")
    result = serialize_doc(doc)
    if result.get("category_id"):
        try:
            cat = await db.academy_categories.find_one({"_id": ObjectId(result["category_id"])})
            result["category_name"] = cat["name"] if cat else None
        except Exception:
            result["category_name"] = None
    if result.get("instructor_ids"):
        instructors = []
        for iid in result["instructor_ids"]:
            try:
                inst = await db.academy_instructors.find_one({"_id": ObjectId(iid)})
                if inst:
                    instructors.append(serialize_doc(inst))
            except Exception:
                pass
        result["instructors"] = instructors
    return result

@academy_public_router.get("/settings")
async def public_settings():
    doc = await db.academy_settings.find_one({"_id": "main"})
    if not doc:
        doc = _default_settings()
        await db.academy_settings.insert_one(doc)
    # Remove sensitive stripe keys from public response
    safe = {
        "intro_title": doc.get("intro_title"),
        "intro_text": doc.get("intro_text"),
        "hero_image_url": doc.get("hero_image_url"),
        "hero_subtitle": doc.get("hero_subtitle"),
        "cta_text": doc.get("cta_text"),
        "cta_url": doc.get("cta_url"),
        "enterprise_section_title": doc.get("enterprise_section_title"),
        "enterprise_section_text": doc.get("enterprise_section_text"),
    }
    return safe


# ==================== REGISTRATION + PAYMENT (PUBLIC) ====================

@academy_public_router.post("/register")
async def register_for_training(data: RegistrationCreate, request: Request):
    """Public endpoint - register and create Stripe checkout"""
    training = await db.academy_trainings.find_one({"_id": ObjectId(data.training_id), "status": "publie"})
    if not training:
        raise HTTPException(404, "Formation non trouvee")

    # Get price from server (never from frontend)
    price = training.get("promo_price") or training.get("price", 0)
    total = float(price) * data.num_participants

    # Create registration record
    reg = data.dict()
    reg["status"] = RegistrationStatus.PENDING.value
    reg["amount_paid"] = 0.0
    reg["payment_session_id"] = None
    reg["created_at"] = now()
    reg["updated_at"] = now()
    result = await db.academy_registrations.insert_one(reg)
    reg_id = str(result.inserted_id)

    if total <= 0:
        # Free training
        await db.academy_registrations.update_one(
            {"_id": ObjectId(reg_id)},
            {"$set": {"status": RegistrationStatus.AWAITING_CONTACT.value}}
        )
        return {"registration_id": reg_id, "status": "awaiting_contact", "message": "Inscription enregistree. Nous vous contacterons bientot."}

    # Create Stripe checkout session
    try:
        from emergentintegrations.payments.stripe.checkout import StripeCheckout, CheckoutSessionRequest

        # Get stripe key: first from academy settings, then from env
        settings = await db.academy_settings.find_one({"_id": "main"})
        stripe_key = None
        if settings and settings.get("stripe_settings", {}).get("secret_key"):
            stripe_key = settings["stripe_settings"]["secret_key"]
        if not stripe_key:
            stripe_key = os.environ.get("STRIPE_API_KEY")
        if not stripe_key:
            raise HTTPException(500, "Cle Stripe non configuree")

        host_url = str(request.base_url).rstrip("/")
        webhook_url = f"{host_url}/api/webhook/stripe"
        stripe_checkout = StripeCheckout(api_key=stripe_key, webhook_url=webhook_url)

        origin_url = request.headers.get("X-Origin-URL") or request.headers.get("Origin") or str(request.base_url).rstrip("/")
        success_url = f"{origin_url}/academie/confirmation?session_id={{CHECKOUT_SESSION_ID}}"
        cancel_url = f"{origin_url}/academie/formation/{training['slug']}"

        checkout_req = CheckoutSessionRequest(
            amount=total,
            currency="cad",
            success_url=success_url,
            cancel_url=cancel_url,
            metadata={
                "registration_id": reg_id,
                "training_id": data.training_id,
                "training_title": training["title"],
                "email": data.email,
                "source": "academy",
            }
        )
        session = await stripe_checkout.create_checkout_session(checkout_req)

        # Create payment transaction record
        await db.payment_transactions.insert_one({
            "session_id": session.session_id,
            "registration_id": reg_id,
            "training_id": data.training_id,
            "email": data.email,
            "amount": total,
            "currency": "cad",
            "payment_status": PaymentStatus.INITIATED.value,
            "source": "academy",
            "metadata": {"training_title": training["title"], "num_participants": data.num_participants},
            "created_at": now(),
            "updated_at": now(),
        })

        # Update registration with session ID
        await db.academy_registrations.update_one(
            {"_id": ObjectId(reg_id)},
            {"$set": {"payment_session_id": session.session_id}}
        )

        return {"registration_id": reg_id, "checkout_url": session.url, "session_id": session.session_id}

    except ImportError:
        logger.error("emergentintegrations not installed")
        raise HTTPException(500, "Module de paiement non disponible")
    except Exception as e:
        logger.error(f"Stripe error: {e}")
        # Fallback - register without payment
        await db.academy_registrations.update_one(
            {"_id": ObjectId(reg_id)},
            {"$set": {"status": RegistrationStatus.AWAITING_CONTACT.value}}
        )
        return {"registration_id": reg_id, "status": "awaiting_contact", "message": "Inscription enregistree. Le paiement sera traite manuellement."}


@academy_public_router.get("/checkout-status/{session_id}")
async def checkout_status(session_id: str):
    """Poll payment status"""
    tx = await db.payment_transactions.find_one({"session_id": session_id})
    if not tx:
        raise HTTPException(404, "Transaction non trouvee")

    # If already paid, return immediately
    if tx.get("payment_status") == "paid":
        return {"status": "complete", "payment_status": "paid", "registration_id": tx.get("registration_id")}

    try:
        from emergentintegrations.payments.stripe.checkout import StripeCheckout

        settings = await db.academy_settings.find_one({"_id": "main"})
        stripe_key = None
        if settings and settings.get("stripe_settings", {}).get("secret_key"):
            stripe_key = settings["stripe_settings"]["secret_key"]
        if not stripe_key:
            stripe_key = os.environ.get("STRIPE_API_KEY")

        host_url = os.environ.get("REACT_APP_BACKEND_URL", "http://localhost:8001")
        stripe_checkout = StripeCheckout(api_key=stripe_key, webhook_url=f"{host_url}/api/webhook/stripe")
        status = await stripe_checkout.get_checkout_status(session_id)

        if status.payment_status == "paid" and tx.get("payment_status") != "paid":
            await db.payment_transactions.update_one(
                {"session_id": session_id},
                {"$set": {"payment_status": "paid", "updated_at": now()}}
            )
            if tx.get("registration_id"):
                await db.academy_registrations.update_one(
                    {"_id": ObjectId(tx["registration_id"])},
                    {"$set": {"status": RegistrationStatus.PAID.value, "amount_paid": float(status.amount_total) / 100.0, "updated_at": now()}}
                )
            return {"status": "complete", "payment_status": "paid", "registration_id": tx.get("registration_id")}

        if status.status == "expired":
            await db.payment_transactions.update_one(
                {"session_id": session_id},
                {"$set": {"payment_status": "expired", "updated_at": now()}}
            )
            return {"status": "expired", "payment_status": "expired"}

        return {"status": status.status, "payment_status": status.payment_status}

    except Exception as e:
        logger.error(f"Status check error: {e}")
        return {"status": "pending", "payment_status": tx.get("payment_status", "pending")}
