#!/bin/bash
#
# Quick deploy script - Run this after uploading files to server
# Usage: bash quick_deploy.sh
#

echo "🐟 Koi Grade Classifier - Quick Deploy"
echo "======================================"

# Update code
echo "📥 Pulling latest changes..."
git pull origin main

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Update dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Restart service
echo "🔄 Restarting service..."
sudo systemctl restart koi-grade

# Check status
echo "✅ Checking status..."
sleep 2
sudo systemctl status koi-grade --no-pager

echo ""
echo "✨ Deployment complete!"
echo "View logs: sudo journalctl -u koi-grade -f"
