#!/bin/bash
# ===========================================
# PEY Consultants - Backup Script
# ===========================================
# Usage: ./scripts/backup.sh
# Recommended: Run daily via cron
# 0 2 * * * /path/to/pey-consultants/scripts/backup.sh >> /var/log/pey-backup.log 2>&1

set -e

# Configuration
BACKUP_DIR="${BACKUP_DIR:-/backups/pey-consultants}"
RETENTION_DAYS="${RETENTION_DAYS:-30}"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_NAME="pey_backup_${DATE}"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

log_info() {
    echo -e "${GREEN}[INFO]${NC} $(date '+%Y-%m-%d %H:%M:%S') - $1"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $(date '+%Y-%m-%d %H:%M:%S') - $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $(date '+%Y-%m-%d %H:%M:%S') - $1"
}

# Check if running from project root
if [ ! -f "docker-compose.yml" ]; then
    log_error "Please run this script from the project root directory"
    exit 1
fi

# Load environment variables
if [ -f ".env" ]; then
    source .env
else
    log_error ".env file not found"
    exit 1
fi

# Create backup directory
mkdir -p "${BACKUP_DIR}"
CURRENT_BACKUP="${BACKUP_DIR}/${BACKUP_NAME}"
mkdir -p "${CURRENT_BACKUP}"

log_info "Starting backup: ${BACKUP_NAME}"

# ===========================================
# 1. MongoDB Backup
# ===========================================
log_info "Backing up MongoDB database..."

docker exec pey-mongodb mongodump \
    --username "${MONGO_ROOT_USER}" \
    --password "${MONGO_ROOT_PASSWORD}" \
    --authenticationDatabase admin \
    --db "${MONGO_DB_NAME}" \
    --out /tmp/mongodump

# Copy dump from container
docker cp pey-mongodb:/tmp/mongodump/${MONGO_DB_NAME} "${CURRENT_BACKUP}/mongodb"

# Cleanup container
docker exec pey-mongodb rm -rf /tmp/mongodump

log_info "MongoDB backup completed"

# ===========================================
# 2. Uploads/Storage Backup
# ===========================================
log_info "Backing up uploaded files..."

# Get the volume mount point
UPLOADS_VOLUME=$(docker volume inspect pey-consultants_uploads_data --format '{{ .Mountpoint }}' 2>/dev/null || echo "")

if [ -n "${UPLOADS_VOLUME}" ] && [ -d "${UPLOADS_VOLUME}" ]; then
    cp -r "${UPLOADS_VOLUME}" "${CURRENT_BACKUP}/storage"
    log_info "Storage backup completed"
else
    log_warn "Storage volume not found, skipping file backup"
fi

# ===========================================
# 3. Environment & Config Backup
# ===========================================
log_info "Backing up configuration files..."

mkdir -p "${CURRENT_BACKUP}/config"
cp .env "${CURRENT_BACKUP}/config/.env.backup" 2>/dev/null || true
cp docker-compose.yml "${CURRENT_BACKUP}/config/" 2>/dev/null || true
cp -r nginx "${CURRENT_BACKUP}/config/" 2>/dev/null || true

log_info "Configuration backup completed"

# ===========================================
# 4. Compress Backup
# ===========================================
log_info "Compressing backup..."

cd "${BACKUP_DIR}"
tar -czf "${BACKUP_NAME}.tar.gz" "${BACKUP_NAME}"
rm -rf "${BACKUP_NAME}"

BACKUP_SIZE=$(du -h "${BACKUP_NAME}.tar.gz" | cut -f1)
log_info "Backup compressed: ${BACKUP_NAME}.tar.gz (${BACKUP_SIZE})"

# ===========================================
# 5. Cleanup Old Backups
# ===========================================
log_info "Cleaning up backups older than ${RETENTION_DAYS} days..."

find "${BACKUP_DIR}" -name "pey_backup_*.tar.gz" -type f -mtime +${RETENTION_DAYS} -delete

BACKUP_COUNT=$(ls -1 "${BACKUP_DIR}"/pey_backup_*.tar.gz 2>/dev/null | wc -l)
log_info "Backup cleanup completed. Current backups: ${BACKUP_COUNT}"

# ===========================================
# Summary
# ===========================================
echo ""
log_info "========================================="
log_info "Backup completed successfully!"
log_info "Location: ${BACKUP_DIR}/${BACKUP_NAME}.tar.gz"
log_info "Size: ${BACKUP_SIZE}"
log_info "========================================="
