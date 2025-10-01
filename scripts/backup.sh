#!/bin/bash
#
# Backup script for Koi Grade Classifier
# Add to crontab for automatic backups
#

BACKUP_DIR="/opt/backups/koi-grade"
SOURCE_DIR="/opt/koi-grade"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="koi-grade-backup-$DATE.tar.gz"

# Create backup directory
mkdir -p $BACKUP_DIR

# Create backup
echo "Creating backup..."
tar -czf $BACKUP_DIR/$BACKUP_FILE \
    --exclude='venv' \
    --exclude='__pycache__' \
    --exclude='*.pyc' \
    --exclude='.git' \
    $SOURCE_DIR

# Keep only last 7 backups
echo "Cleaning old backups..."
ls -t $BACKUP_DIR/koi-grade-backup-*.tar.gz | tail -n +8 | xargs rm -f

echo "Backup completed: $BACKUP_FILE"
echo "Location: $BACKUP_DIR"
