#!/bin/bash
#
# Automated deployment script for Koi Fish Grade Classifier
# Usage: bash deploy.sh
#

set -e  # Exit on error

echo "=========================================="
echo "Koi Fish Grade Classifier - Deployment"
echo "=========================================="
echo ""

# Configuration
APP_NAME="koi-grade"
APP_USER="koi-app"
APP_DIR="/opt/$APP_NAME"
PYTHON_VERSION="python3"
VENV_DIR="$APP_DIR/venv"
SERVICE_NAME="koi-grade.service"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Functions
print_step() {
    echo -e "${GREEN}[STEP]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

check_root() {
    if [ "$EUID" -ne 0 ]; then 
        print_error "Please run as root (use sudo)"
        exit 1
    fi
}

# Main deployment
main() {
    print_step "Starting deployment..."
    
    # 1. Update system
    print_step "Updating system packages..."
    apt update && apt upgrade -y
    
    # 2. Install dependencies
    print_step "Installing system dependencies..."
    apt install -y $PYTHON_VERSION $PYTHON_VERSION-pip $PYTHON_VERSION-venv \
                   git nginx build-essential libssl-dev libffi-dev \
                   python3-dev libgl1-mesa-glx libglib2.0-0
    
    # 3. Create application user
    print_step "Creating application user..."
    if ! id "$APP_USER" &>/dev/null; then
        adduser --system --group --home $APP_DIR $APP_USER
        print_step "User $APP_USER created"
    else
        print_warning "User $APP_USER already exists"
    fi
    
    # 4. Setup application directory
    print_step "Setting up application directory..."
    if [ ! -d "$APP_DIR" ]; then
        mkdir -p $APP_DIR
    fi
    
    # Copy files (assuming script is run from project directory)
    if [ -f "app.py" ]; then
        print_step "Copying application files..."
        cp -r . $APP_DIR/
        chown -R $APP_USER:$APP_USER $APP_DIR
    else
        print_warning "app.py not found. Please copy files manually to $APP_DIR"
    fi
    
    # 5. Setup virtual environment
    print_step "Creating virtual environment..."
    sudo -u $APP_USER $PYTHON_VERSION -m venv $VENV_DIR
    
    # 6. Install Python dependencies
    print_step "Installing Python dependencies..."
    sudo -u $APP_USER $VENV_DIR/bin/pip install --upgrade pip
    if [ -f "$APP_DIR/requirements.txt" ]; then
        sudo -u $APP_USER $VENV_DIR/bin/pip install -r $APP_DIR/requirements.txt
    else
        print_error "requirements.txt not found!"
        exit 1
    fi
    
    # 7. Create systemd service
    print_step "Creating systemd service..."
    cat > /etc/systemd/system/$SERVICE_NAME <<EOF
[Unit]
Description=Koi Fish Grade Classifier Streamlit App
After=network.target

[Service]
Type=simple
User=$APP_USER
Group=$APP_USER
WorkingDirectory=$APP_DIR
Environment="PATH=$VENV_DIR/bin"
ExecStart=$VENV_DIR/bin/streamlit run app.py \
    --server.port 8501 \
    --server.address 0.0.0.0 \
    --server.headless true \
    --browser.serverAddress localhost \
    --server.enableCORS false \
    --server.enableXsrfProtection false

Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF
    
    # 8. Setup Nginx
    print_step "Configuring Nginx..."
    cat > /etc/nginx/sites-available/$APP_NAME <<EOF
server {
    listen 80;
    server_name _;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade \$http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
        proxy_read_timeout 86400;
    }

    location /_stcore/stream {
        proxy_pass http://localhost:8501/_stcore/stream;
        proxy_http_version 1.1;
        proxy_set_header Upgrade \$http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host \$host;
        proxy_read_timeout 86400;
    }
}
EOF
    
    # Enable nginx site
    ln -sf /etc/nginx/sites-available/$APP_NAME /etc/nginx/sites-enabled/
    
    # Remove default site
    rm -f /etc/nginx/sites-enabled/default
    
    # Test nginx config
    nginx -t
    
    # 9. Setup firewall
    print_step "Configuring firewall..."
    ufw allow ssh
    ufw allow 80/tcp
    ufw allow 443/tcp
    ufw --force enable
    
    # 10. Start services
    print_step "Starting services..."
    systemctl daemon-reload
    systemctl enable $SERVICE_NAME
    systemctl start $SERVICE_NAME
    systemctl restart nginx
    
    # 11. Check status
    sleep 3
    print_step "Checking service status..."
    if systemctl is-active --quiet $SERVICE_NAME; then
        print_step "${GREEN}Service is running!${NC}"
    else
        print_error "Service failed to start. Check logs with: journalctl -u $SERVICE_NAME"
        exit 1
    fi
    
    # Get server IP
    SERVER_IP=$(hostname -I | awk '{print $1}')
    
    echo ""
    echo "=========================================="
    echo -e "${GREEN}Deployment Complete!${NC}"
    echo "=========================================="
    echo ""
    echo "Application is running at:"
    echo "  - http://$SERVER_IP"
    echo "  - http://localhost (from server)"
    echo ""
    echo "Useful commands:"
    echo "  - Check status: sudo systemctl status $SERVICE_NAME"
    echo "  - View logs: sudo journalctl -u $SERVICE_NAME -f"
    echo "  - Restart: sudo systemctl restart $SERVICE_NAME"
    echo "  - Stop: sudo systemctl stop $SERVICE_NAME"
    echo ""
    echo "Next steps:"
    echo "  1. Point your domain to $SERVER_IP"
    echo "  2. Update server_name in /etc/nginx/sites-available/$APP_NAME"
    echo "  3. Setup SSL: sudo certbot --nginx -d yourdomain.com"
    echo ""
}

# Run deployment
check_root
main
