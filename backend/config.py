"""
PEY Consultants - Configuration
"""
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB
MONGO_URL = os.environ['MONGO_URL']
DB_NAME = os.environ['DB_NAME']

# JWT
JWT_SECRET = os.environ.get('JWT_SECRET', 'pey-consultants-secret-key-change-in-production')
JWT_ALGORITHM = "HS256"
JWT_EXPIRATION_HOURS = 24

# Email (Resend)
RESEND_API_KEY = os.environ.get('RESEND_API_KEY', '')
SENDER_EMAIL = os.environ.get('SENDER_EMAIL', 'onboarding@resend.dev')

# Storage
STORAGE_DIR = Path(os.environ.get('STORAGE_PATH', str(ROOT_DIR / 'storage')))
STORAGE_DIR.mkdir(parents=True, exist_ok=True)

# Logging
LOG_LEVEL = os.environ.get('LOG_LEVEL', 'info').upper()

# CORS
CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '*').split(',')
