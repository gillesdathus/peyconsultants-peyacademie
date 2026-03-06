"""
PEY Consultants - Notification Services
"""
import uuid
import asyncio
import logging
from datetime import datetime, timezone
from typing import Dict
import resend
from config import RESEND_API_KEY, SENDER_EMAIL
from database import db

logger = logging.getLogger("pey-api")

# Configure Resend
resend.api_key = RESEND_API_KEY

async def send_notification_email(to_email: str, subject: str, html_content: str):
    """Send email notification using Resend"""
    if not resend.api_key:
        logger.warning("Resend API key not configured, skipping email")
        return
    
    try:
        params = {
            "from": SENDER_EMAIL,
            "to": [to_email],
            "subject": subject,
            "html": html_content
        }
        await asyncio.to_thread(resend.Emails.send, params)
        logger.info(f"Email sent to {to_email}")
    except Exception as e:
        logger.error(f"Failed to send email: {e}")

async def create_notification(user_id: str, notif_type: str, payload: Dict):
    """Create in-app notification"""
    notification = {
        "id": str(uuid.uuid4()),
        "user_id": user_id,
        "type": notif_type,
        "payload": payload,
        "lu": False,
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    await db.notifications.insert_one(notification)
    return notification

async def log_file_event(fichier_id: str, acteur_id: str, type_evenement: str, metadata: Dict):
    """Log file event for audit trail"""
    event = {
        "id": str(uuid.uuid4()),
        "fichier_id": fichier_id,
        "acteur_user_id": acteur_id,
        "type_evenement": type_evenement,
        "metadata": metadata,
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    await db.evenements_fichier.insert_one(event)
    return event
