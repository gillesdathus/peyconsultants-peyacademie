"""
PEY aCADemie - Backend API Router
Handles all CRUD operations for the academy module
Including: Categories, Instructors, Trainings, Sessions, Registrations, Certificates, Payments, Settings
"""
from fastapi import APIRouter, HTTPException, Depends, Query, Request
from fastapi.responses import FileResponse
from pydantic import BaseModel as PydanticBaseModel
from typing import List, Optional
from datetime import datetime, timezone
from bson import ObjectId
import os
import logging
import uuid

from database import db
from models.academy_models import (
    CategoryCreate, CategoryUpdate, CategoryResponse,
    InstructorCreate, InstructorUpdate, InstructorResponse,
    TrainingCreate, TrainingUpdate, TrainingResponse, TrainingStatus,
    SessionCreate, SessionUpdate, SessionResponse, SessionStatus,
    RegistrationCreate, RegistrationUpdate, RegistrationResponse, RegistrationStatus,
    CertificateResponse,
    AcademySettingsUpdate, AcademySettingsResponse, StripeSettings,
    PaymentStatus, PaymentMethod,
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

def now():
    return datetime.now(timezone.utc)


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

class SignatureUpload(PydanticBaseModel):
    data_url: str  # base64 data URL from canvas

@academy_router.post("/instructors/{inst_id}/signature")
async def upload_instructor_signature(inst_id: str, payload: SignatureUpload, current_user: dict = Depends(get_current_user)):
    """Upload instructor signature from canvas drawing (base64 data URL)"""
    check_academy_access(current_user)
    import base64
    doc = await db.academy_instructors.find_one({"_id": ObjectId(inst_id)})
    if not doc:
        raise HTTPException(404, "Instructeur non trouve")

    # Parse base64 data URL
    try:
        header, b64data = payload.data_url.split(",", 1)
        ext = "png"
        img_bytes = base64.b64decode(b64data)
    except Exception:
        raise HTTPException(400, "Format de signature invalide")

    # Save signature file
    sig_dir = "/app/uploads/cms/signatures"
    os.makedirs(sig_dir, exist_ok=True)
    sig_filename = f"signature_{inst_id}.{ext}"
    sig_path = os.path.join(sig_dir, sig_filename)
    with open(sig_path, "wb") as f:
        f.write(img_bytes)

    sig_url = f"/api/public/media/file/signatures/{sig_filename}"
    await db.academy_instructors.update_one({"_id": ObjectId(inst_id)}, {"$set": {"signature_url": sig_url}})
    return {"signature_url": sig_url}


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


# ==================== SESSIONS ====================

@academy_router.get("/sessions")
async def list_sessions(course_id: Optional[str] = None, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    query = {}
    if course_id:
        query["course_id"] = course_id
    docs = await db.academy_sessions.find(query).sort("start_date", 1).to_list(500)
    results = []
    for d in docs:
        d = serialize_doc(d)
        training = await db.academy_trainings.find_one({"_id": ObjectId(d["course_id"])}) if d.get("course_id") else None
        d["course_title"] = training["title"] if training else None
        reg_count = await db.academy_registrations.count_documents({"session_id": d["id"], "status": {"$nin": ["cancelled"]}})
        d["registered_count"] = reg_count
        results.append(d)
    return results

@academy_router.post("/sessions")
async def create_session(data: SessionCreate, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    training = await db.academy_trainings.find_one({"_id": ObjectId(data.course_id)})
    if not training:
        raise HTTPException(404, "Formation non trouvee")
    doc = data.dict()
    doc["created_at"] = now()
    result = await db.academy_sessions.insert_one(doc)
    doc["id"] = str(result.inserted_id)
    del doc["_id"]
    doc["course_title"] = training["title"]
    doc["registered_count"] = 0
    return doc

@academy_router.put("/sessions/{session_id}")
async def update_session(session_id: str, data: SessionUpdate, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    update = {k: v for k, v in data.dict(exclude_unset=True).items()}
    if not update:
        raise HTTPException(400, "Aucune donnee")
    await db.academy_sessions.update_one({"_id": ObjectId(session_id)}, {"$set": update})
    doc = await db.academy_sessions.find_one({"_id": ObjectId(session_id)})
    if not doc:
        raise HTTPException(404, "Session non trouvee")
    doc = serialize_doc(doc)
    training = await db.academy_trainings.find_one({"_id": ObjectId(doc["course_id"])}) if doc.get("course_id") else None
    doc["course_title"] = training["title"] if training else None
    reg_count = await db.academy_registrations.count_documents({"session_id": doc["id"], "status": {"$nin": ["cancelled"]}})
    doc["registered_count"] = reg_count
    return doc

@academy_router.delete("/sessions/{session_id}")
async def delete_session(session_id: str, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    result = await db.academy_sessions.delete_one({"_id": ObjectId(session_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Session non trouvee")
    return {"message": "Session supprimee"}


# ==================== REGISTRATIONS ====================

@academy_router.get("/registrations")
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
        if d.get("session_id"):
            session = await db.academy_sessions.find_one({"_id": ObjectId(d["session_id"])})
            d["session_title"] = session.get("session_title") or session.get("start_date") if session else None
        else:
            d["session_title"] = None
        # Backcompat: ensure first_name/last_name exist
        if "first_name" not in d and "name" in d:
            parts = d["name"].split(" ", 1)
            d["first_name"] = parts[0]
            d["last_name"] = parts[1] if len(parts) > 1 else ""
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


# ==================== CERTIFICATES ====================

@academy_router.get("/certificates")
async def list_certificates(current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    docs = await db.academy_certificates.find().sort("issued_at", -1).to_list(500)
    return serialize_docs(docs)

@academy_router.post("/certificates/generate/{reg_id}")
async def generate_certificate(reg_id: str, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    reg = await db.academy_registrations.find_one({"_id": ObjectId(reg_id)})
    if not reg:
        raise HTTPException(404, "Inscription non trouvee")

    training = await db.academy_trainings.find_one({"_id": ObjectId(reg["training_id"])})
    if not training:
        raise HTTPException(404, "Formation non trouvee")

    # Get instructor name
    instructor_name = "PEY Consultants"
    instructor_signature_url = None
    if training.get("instructor_ids"):
        inst = await db.academy_instructors.find_one({"_id": ObjectId(training["instructor_ids"][0])})
        if inst:
            instructor_name = inst["name"]
            if inst.get("title"):
                instructor_name = f"{inst['name']}, {inst['title']}"
            instructor_signature_url = inst.get("signature_url")

    participant_name = f"{reg.get('first_name', '')} {reg.get('last_name', '')}".strip()
    if not participant_name:
        participant_name = reg.get("name", "Participant")

    session_date = None
    if reg.get("session_id"):
        session = await db.academy_sessions.find_one({"_id": ObjectId(reg["session_id"])})
        if session:
            session_date = session.get("start_date")

    # Generate PDF
    cert_id = str(uuid.uuid4())
    filename = f"certificat_{cert_id}.pdf"
    filepath = f"/app/uploads/cms/certificates/{filename}"
    os.makedirs("/app/uploads/cms/certificates", exist_ok=True)

    _generate_certificate_pdf(
        filepath,
        participant_name=participant_name,
        course_title=training["title"],
        instructor_name=instructor_name,
        duration_hours=training.get("duration_hours", 7),
        session_date=session_date or now().strftime("%Y-%m-%d"),
        instructor_signature_url=instructor_signature_url,
    )

    cert_url = f"/api/public/media/file/certificates/{filename}"

    cert_doc = {
        "registration_id": reg_id,
        "participant_name": participant_name,
        "course_title": training["title"],
        "instructor_name": instructor_name,
        "duration_hours": training.get("duration_hours", 7),
        "session_date": session_date or now().strftime("%Y-%m-%d"),
        "certificate_url": cert_url,
        "issued_at": now(),
    }
    result = await db.academy_certificates.insert_one(cert_doc)

    # Mark registration as certificate generated
    await db.academy_registrations.update_one(
        {"_id": ObjectId(reg_id)},
        {"$set": {"certificate_generated": True, "status": RegistrationStatus.COMPLETED.value, "updated_at": now()}}
    )

    cert_doc["id"] = str(result.inserted_id)
    del cert_doc["_id"]
    return cert_doc

@academy_router.delete("/certificates/{cert_id}")
async def delete_certificate(cert_id: str, current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    result = await db.academy_certificates.delete_one({"_id": ObjectId(cert_id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Certificat non trouve")
    return {"message": "Certificat supprime"}


def _generate_certificate_pdf(filepath, participant_name, course_title, instructor_name, duration_hours, session_date, instructor_signature_url=None):
    """Generate a professional PEY certificate PDF matching website branding"""
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.lib.units import cm
    from reportlab.pdfgen import canvas
    from reportlab.lib.colors import HexColor
    from reportlab.lib.utils import ImageReader

    width, height = landscape(A4)
    c = canvas.Canvas(filepath, pagesize=landscape(A4))

    gold = HexColor("#F9B438")
    dark = HexColor("#1D1D1B")
    white = HexColor("#FFFFFF")
    grey = HexColor("#666666")
    light_bg = HexColor("#FAFAFA")

    # ── White page background ──
    c.setFillColor(white)
    c.rect(0, 0, width, height, fill=1, stroke=0)

    # ── Dark header band (#1D1D1B) ──
    header_h = 5.2 * cm
    c.setFillColor(dark)
    c.rect(0, height - header_h, width, header_h, fill=1, stroke=0)

    # Gold accent line at bottom of header
    c.setFillColor(gold)
    c.rect(0, height - header_h - 0.15*cm, width, 0.15*cm, fill=1, stroke=0)

    # ── Logo on dark header (white PEY text is now visible) ──
    logo_path = "/app/frontend/public/logo-pey.png"
    try:
        logo = ImageReader(logo_path)
        logo_w = 5.5 * cm
        logo_h = logo_w * 379 / 1048
        logo_y = height - header_h/2 - logo_h/2 + 0.4*cm
        c.drawImage(logo, width/2 - logo_w/2, logo_y, width=logo_w, height=logo_h, mask='auto')
    except Exception:
        c.setFont("Helvetica-Bold", 30)
        c.setFillColor(white)
        c.drawCentredString(width/2, height - 2.8*cm, "PEY Consultants")

    # Tagline on dark header
    c.setFont("Helvetica", 10)
    c.setFillColor(HexColor("#AAAAAA"))
    c.drawCentredString(width/2, height - header_h + 0.6*cm, "Ingenierie civile  |  Hydrologie  |  Hydraulique urbaine")

    # ── Gold outer border (body area only) ──
    c.setStrokeColor(gold)
    c.setLineWidth(2)
    margin = 1.2 * cm
    c.rect(margin, margin, width - 2*margin, height - header_h - 0.15*cm - margin - 0.3*cm, fill=0, stroke=1)

    # ── Title section ──
    body_top = height - header_h - 0.15*cm
    c.setFont("Helvetica-Bold", 24)
    c.setFillColor(dark)
    c.drawCentredString(width/2, body_top - 2*cm, "ATTESTATION DE PARTICIPATION")

    # Gold underline beneath title
    title_w = c.stringWidth("ATTESTATION DE PARTICIPATION", "Helvetica-Bold", 24)
    c.setStrokeColor(gold)
    c.setLineWidth(2)
    c.line(width/2 - title_w/2, body_top - 2.35*cm, width/2 + title_w/2, body_top - 2.35*cm)

    # Subtitle
    c.setFont("Helvetica", 11)
    c.setFillColor(grey)
    c.drawCentredString(width/2, body_top - 3.1*cm, "Formation continue - Ordre des ingenieurs du Quebec (OIQ)")

    # "Certifie que"
    c.setFont("Helvetica", 12)
    c.setFillColor(dark)
    c.drawCentredString(width/2, body_top - 4.4*cm, "Certifie que")

    # ── Participant name ──
    c.setFont("Helvetica-Bold", 26)
    c.setFillColor(dark)
    c.drawCentredString(width/2, body_top - 5.5*cm, participant_name)

    # Gold underline for name
    name_w = c.stringWidth(participant_name, "Helvetica-Bold", 26)
    c.setStrokeColor(gold)
    c.setLineWidth(1.5)
    c.line(width/2 - name_w/2 - 0.5*cm, body_top - 5.85*cm, width/2 + name_w/2 + 0.5*cm, body_top - 5.85*cm)

    # "a complete avec succes la formation"
    c.setFont("Helvetica", 12)
    c.setFillColor(dark)
    c.drawCentredString(width/2, body_top - 6.7*cm, "a complete avec succes la formation")

    # ── Course title ──
    c.setFont("Helvetica-Bold", 15)
    c.setFillColor(gold)
    if len(course_title) > 65:
        words = course_title.split()
        lines, line = [], ""
        for w in words:
            if len(line + " " + w) > 60:
                lines.append(line.strip())
                line = w
            else:
                line = line + " " + w if line else w
        if line:
            lines.append(line.strip())
        y = body_top - 7.8*cm
        for ln in lines:
            c.drawCentredString(width/2, y, ln)
            y -= 0.55*cm
    else:
        c.drawCentredString(width/2, body_top - 7.8*cm, course_title)

    # ── Details row ──
    c.setFont("Helvetica", 10)
    c.setFillColor(grey)
    c.drawCentredString(width/2, body_top - 9.2*cm, f"Duree : {duration_hours} heures   |   Date : {session_date}   |   Mode : Microsoft Teams")

    # ── Signature section ──
    sig_y = 2.8 * cm
    line_len = 7 * cm

    # Left: Instructor
    left_cx = width * 0.28
    c.setStrokeColor(dark)
    c.setLineWidth(0.5)
    c.line(left_cx - line_len/2, sig_y + 0.8*cm, left_cx + line_len/2, sig_y + 0.8*cm)

    # Draw instructor signature image if available
    if instructor_signature_url:
        try:
            sig_path = instructor_signature_url.replace("/api/public/media/file/", "/app/uploads/cms/")
            if os.path.exists(sig_path):
                sig_img = ImageReader(sig_path)
                sig_w_orig, sig_h_orig = sig_img.getSize()
                sig_max_w = 5 * cm
                sig_max_h = 2 * cm
                scale = min(sig_max_w / sig_w_orig, sig_max_h / sig_h_orig)
                sig_w = sig_w_orig * scale
                sig_h = sig_h_orig * scale
                c.drawImage(sig_img, left_cx - sig_w/2, sig_y + 0.9*cm, width=sig_w, height=sig_h, mask='auto')
        except Exception:
            pass

    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(dark)
    c.drawCentredString(left_cx, sig_y + 0.2*cm, instructor_name)
    c.setFont("Helvetica", 8)
    c.setFillColor(grey)
    c.drawCentredString(left_cx, sig_y - 0.25*cm, "Formateur")

    # Right: PEY Consultants
    right_cx = width * 0.72
    c.setStrokeColor(dark)
    c.line(right_cx - line_len/2, sig_y + 0.8*cm, right_cx + line_len/2, sig_y + 0.8*cm)
    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(dark)
    c.drawCentredString(right_cx, sig_y + 0.2*cm, "PEY Consultants inc.")
    c.setFont("Helvetica", 8)
    c.setFillColor(grey)
    c.drawCentredString(right_cx, sig_y - 0.25*cm, "Organisme de formation")

    c.save()


# ==================== PAYMENTS ====================

@academy_router.get("/payments")
async def list_payments(current_user: dict = Depends(get_current_user)):
    check_academy_access(current_user)
    docs = await db.payment_transactions.find({"source": "academy"}).sort("created_at", -1).to_list(500)
    return serialize_docs(docs)


# ==================== ANALYTICS ====================

@academy_router.get("/analytics")
async def get_analytics(current_user: dict = Depends(get_current_user)):
    """Dashboard analytics: revenue, registrations trends, session fill rates"""
    check_academy_access(current_user)

    trainings = await db.academy_trainings.find({}, {"_id": 1, "title": 1, "price": 1, "promo_price": 1, "slug": 1}).to_list(500)
    training_map = {str(t["_id"]): t for t in trainings}

    registrations = await db.academy_registrations.find().to_list(5000)
    sessions = await db.academy_sessions.find().to_list(500)
    certificates = await db.academy_certificates.find().to_list(5000)

    # Revenue per training
    revenue_by_training = {}
    for t in trainings:
        tid = str(t["_id"])
        revenue_by_training[tid] = {"title": t["title"][:35], "slug": t.get("slug", ""), "revenue": 0.0, "registrations": 0, "paid": 0}
    for r in registrations:
        tid = r.get("training_id")
        if tid in revenue_by_training:
            revenue_by_training[tid]["registrations"] += 1
            if r.get("payment_status") == "paid":
                revenue_by_training[tid]["paid"] += 1
                revenue_by_training[tid]["revenue"] += float(r.get("amount_paid", 0))
            elif r.get("payment_status") == "invoice":
                t = training_map.get(tid, {})
                price = float(t.get("promo_price") or t.get("price", 0))
                revenue_by_training[tid]["revenue"] += price * int(r.get("num_participants", 1))

    revenue_chart = sorted(revenue_by_training.values(), key=lambda x: -x["revenue"])

    # Registrations over time (last 12 months)
    from collections import defaultdict
    monthly = defaultdict(lambda: {"count": 0, "revenue": 0.0})
    for r in registrations:
        dt = r.get("created_at")
        if dt:
            key = dt.strftime("%Y-%m") if hasattr(dt, 'strftime') else str(dt)[:7]
            monthly[key]["count"] += 1
            if r.get("payment_status") in ("paid", "invoice"):
                t = training_map.get(r.get("training_id"), {})
                price = float(r.get("amount_paid", 0)) or (float(t.get("promo_price") or t.get("price", 0)) * int(r.get("num_participants", 1)))
                monthly[key]["revenue"] += price

    monthly_chart = [{"month": k, "inscriptions": v["count"], "revenus": round(v["revenue"], 2)} for k, v in sorted(monthly.items())]

    # Session fill rates
    session_fill = []
    for s in sessions:
        sid = str(s["_id"])
        max_p = s.get("max_participants", 20)
        reg_count = sum(1 for r in registrations if r.get("session_id") == sid and r.get("status") != "cancelled")
        t = training_map.get(s.get("course_id"), {})
        session_fill.append({
            "title": s.get("session_title") or t.get("title", "")[:30],
            "date": s.get("start_date", ""),
            "registered": reg_count,
            "max": max_p,
            "fill_rate": round((reg_count / max_p * 100) if max_p > 0 else 0, 1),
            "status": s.get("status", "open"),
        })

    # Status distribution
    status_dist = defaultdict(int)
    payment_dist = defaultdict(int)
    for r in registrations:
        status_dist[r.get("status", "pending")] += 1
        payment_dist[r.get("payment_method", "stripe")] += 1

    # Summary stats
    total_revenue = sum(t["revenue"] for t in revenue_chart)
    total_regs = len(registrations)
    active_regs = sum(1 for r in registrations if r.get("status") not in ("cancelled",))
    total_certs = len(certificates)
    total_sessions = len(sessions)
    open_sessions = sum(1 for s in sessions if s.get("status") in ("open", "upcoming"))

    return {
        "summary": {
            "total_revenue": round(total_revenue, 2),
            "total_registrations": total_regs,
            "active_registrations": active_regs,
            "total_certificates": total_certs,
            "total_sessions": total_sessions,
            "open_sessions": open_sessions,
            "total_trainings": len(trainings),
        },
        "revenue_by_training": revenue_chart,
        "monthly_trends": monthly_chart,
        "session_fill_rates": session_fill,
        "status_distribution": dict(status_dist),
        "payment_distribution": dict(payment_dist),
    }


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
        "intro_text": "Academie PEY Consultants offre des formations professionnelles en hydrologie, hydraulique urbaine et gestion des eaux pluviales.\n\nNos formations sont structurees pour repondre aux exigences de l'article 5 du Reglement sur la formation continue obligatoire des ingenieurs de l'Ordre des ingenieurs du Quebec (OIQ).\n\nUne attestation de participation est remise a la fin de chaque formation.",
        "hero_image_url": None,
        "hero_subtitle": "Formation professionnelle en ingenierie - OIQ",
        "cta_text": "Explorer les formations",
        "cta_url": "/academie#catalogue",
        "enterprise_section_title": "Formations pour entreprises",
        "enterprise_section_text": "PEY aCADemie offre des programmes sur mesure pour les entreprises et municipalites souhaitant former leurs equipes aux meilleures pratiques en hydrologie et gestion des eaux pluviales.",
        "notification_email": "academie@peyconsultants.ca",
        "stripe_settings": {"publishable_key": "", "secret_key": "", "webhook_secret": "", "mode": "test"},
        "allow_invoice_payment": True,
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
        # Include upcoming sessions count
        session_count = await db.academy_sessions.count_documents({"course_id": r["id"], "status": {"$in": ["open", "upcoming"]}})
        r["upcoming_sessions"] = session_count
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
    # Include upcoming sessions
    sessions = await db.academy_sessions.find({"course_id": result["id"], "status": {"$in": ["open", "upcoming"]}}).sort("start_date", 1).to_list(50)
    result["sessions"] = []
    for s in sessions:
        s = serialize_doc(s)
        reg_count = await db.academy_registrations.count_documents({"session_id": s["id"], "status": {"$nin": ["cancelled"]}})
        s["registered_count"] = reg_count
        result["sessions"].append(s)
    return result

@academy_public_router.get("/settings")
async def public_settings():
    doc = await db.academy_settings.find_one({"_id": "main"})
    if not doc:
        doc = _default_settings()
        await db.academy_settings.insert_one(doc)
    safe = {
        "intro_title": doc.get("intro_title"),
        "intro_text": doc.get("intro_text"),
        "hero_image_url": doc.get("hero_image_url"),
        "hero_subtitle": doc.get("hero_subtitle"),
        "cta_text": doc.get("cta_text"),
        "cta_url": doc.get("cta_url"),
        "enterprise_section_title": doc.get("enterprise_section_title"),
        "enterprise_section_text": doc.get("enterprise_section_text"),
        "allow_invoice_payment": doc.get("allow_invoice_payment", True),
    }
    return safe


# ==================== REGISTRATION + PAYMENT (PUBLIC) ====================

@academy_public_router.post("/register")
async def register_for_training(data: RegistrationCreate, request: Request):
    """Public endpoint - register with Stripe or invoice payment"""
    training = await db.academy_trainings.find_one({"_id": ObjectId(data.training_id), "status": "publie"})
    if not training:
        raise HTTPException(404, "Formation non trouvee")

    price = training.get("promo_price") or training.get("price", 0)
    total = float(price) * data.num_participants

    reg = data.dict()
    reg["status"] = RegistrationStatus.PENDING.value
    reg["payment_status"] = PaymentStatus.PENDING.value
    reg["amount_paid"] = 0.0
    reg["payment_session_id"] = None
    reg["certificate_generated"] = False
    reg["created_at"] = now()
    reg["updated_at"] = now()
    result = await db.academy_registrations.insert_one(reg)
    reg_id = str(result.inserted_id)

    # Invoice payment mode
    if data.payment_method == PaymentMethod.INVOICE:
        await db.academy_registrations.update_one(
            {"_id": ObjectId(reg_id)},
            {"$set": {"status": RegistrationStatus.REGISTERED.value, "payment_status": PaymentStatus.INVOICE.value}}
        )
        return {"registration_id": reg_id, "status": "registered", "payment_method": "invoice", "message": "Inscription enregistree. Vous recevrez une facture par courriel."}

    if total <= 0:
        await db.academy_registrations.update_one(
            {"_id": ObjectId(reg_id)},
            {"$set": {"status": RegistrationStatus.REGISTERED.value}}
        )
        return {"registration_id": reg_id, "status": "registered", "message": "Inscription enregistree."}

    # Stripe payment
    try:
        from emergentintegrations.payments.stripe.checkout import StripeCheckout, CheckoutSessionRequest

        settings = await db.academy_settings.find_one({"_id": "main"})
        stripe_key = None
        if settings and settings.get("stripe_settings", {}).get("secret_key"):
            stripe_key = settings["stripe_settings"]["secret_key"]
        if not stripe_key:
            stripe_key = os.environ.get("STRIPE_API_KEY")
        if not stripe_key:
            # Fallback to invoice if no stripe key
            await db.academy_registrations.update_one(
                {"_id": ObjectId(reg_id)},
                {"$set": {"status": RegistrationStatus.REGISTERED.value, "payment_status": PaymentStatus.INVOICE.value}}
            )
            return {"registration_id": reg_id, "status": "registered", "payment_method": "invoice", "message": "Paiement en ligne non disponible. Vous recevrez une facture."}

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

        await db.academy_registrations.update_one(
            {"_id": ObjectId(reg_id)},
            {"$set": {"payment_session_id": session.session_id}}
        )

        return {"registration_id": reg_id, "checkout_url": session.url, "session_id": session.session_id}

    except ImportError:
        logger.error("emergentintegrations not installed")
    except Exception as e:
        logger.error(f"Stripe error: {e}")

    # Fallback to invoice
    await db.academy_registrations.update_one(
        {"_id": ObjectId(reg_id)},
        {"$set": {"status": RegistrationStatus.REGISTERED.value, "payment_status": PaymentStatus.INVOICE.value}}
    )
    return {"registration_id": reg_id, "status": "registered", "payment_method": "invoice", "message": "Inscription enregistree. Vous recevrez une facture."}


@academy_public_router.get("/checkout-status/{session_id}")
async def checkout_status(session_id: str):
    tx = await db.payment_transactions.find_one({"session_id": session_id})
    if not tx:
        raise HTTPException(404, "Transaction non trouvee")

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
                    {"$set": {"status": RegistrationStatus.PAID.value, "payment_status": PaymentStatus.PAID.value, "amount_paid": float(status.amount_total) / 100.0, "updated_at": now()}}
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

# Public sessions for a specific training
@academy_public_router.get("/sessions/{course_id}")
async def public_sessions(course_id: str):
    sessions = await db.academy_sessions.find({"course_id": course_id, "status": {"$in": ["open", "upcoming"]}}).sort("start_date", 1).to_list(50)
    results = []
    for s in sessions:
        s = serialize_doc(s)
        reg_count = await db.academy_registrations.count_documents({"session_id": s["id"], "status": {"$nin": ["cancelled"]}})
        s["registered_count"] = reg_count
        results.append(s)
    return results
