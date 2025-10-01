# Deployment Guide - Ubuntu Server

## Panduan Deploy Aplikasi Koi Fish Grade Classifier ke Ubuntu Server

Panduan ini menjelaskan cara deploy aplikasi Streamlit ke Ubuntu server (20.04/22.04/24.04).

---

## 📋 Prerequisites

- Ubuntu Server 20.04 LTS atau lebih baru
- Akses SSH ke server
- User dengan sudo privileges
- Domain (opsional, untuk HTTPS)

---

## 🚀 Deployment Steps

### 1. Update System dan Install Dependencies

```bash
# Update package list
sudo apt update && sudo apt upgrade -y

# Install Python dan tools
sudo apt install -y python3 python3-pip python3-venv git nginx

# Install build dependencies untuk OpenCV
sudo apt install -y build-essential libssl-dev libffi-dev python3-dev
sudo apt install -y libgl1-mesa-glx libglib2.0-0
```

### 2. Create User untuk Aplikasi (Opsional, Best Practice)

```bash
# Buat user khusus aplikasi
sudo adduser --system --group --home /opt/koi-grade koi-app

# Switch ke user baru
sudo su - koi-app
```

### 3. Clone atau Upload Project

**Opsi A: Clone dari Git Repository**
```bash
cd /opt/koi-grade
git clone https://github.com/yourusername/koi-grade.git .
```

**Opsi B: Upload Manual**
```bash
# Di komputer lokal
scp -r /path/to/koi-grade user@your-server:/opt/koi-grade/

# Di server, set ownership
sudo chown -R koi-app:koi-app /opt/koi-grade
```

**Opsi C: Gunakan SFTP atau SCP**
```bash
# Compress project
tar -czf koi-grade.tar.gz koi-grade/

# Upload
scp koi-grade.tar.gz user@server-ip:/tmp/

# Di server, extract
cd /opt
sudo tar -xzf /tmp/koi-grade.tar.gz
sudo chown -R koi-app:koi-app /opt/koi-grade
```

### 4. Setup Virtual Environment

```bash
cd /opt/koi-grade

# Buat virtual environment
python3 -m venv venv

# Aktifkan virtual environment
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

**Catatan:** Jika ada error saat install opencv-python, gunakan:
```bash
pip install opencv-python-headless
```

### 5. Test Aplikasi

```bash
# Jalankan aplikasi untuk testing
streamlit run app.py --server.port 8501 --server.address 0.0.0.0

# Akses via browser: http://server-ip:8501
# Tekan Ctrl+C untuk stop
```

### 6. Setup Systemd Service (Auto-Start)

Buat file service untuk menjalankan aplikasi otomatis:

```bash
sudo nano /etc/systemd/system/koi-grade.service
```

Copy konfigurasi berikut:

```ini
[Unit]
Description=Koi Fish Grade Classifier Streamlit App
After=network.target

[Service]
Type=simple
User=koi-app
Group=koi-app
WorkingDirectory=/opt/koi-grade
Environment="PATH=/opt/koi-grade/venv/bin"
ExecStart=/opt/koi-grade/venv/bin/streamlit run app.py \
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
```

Aktifkan dan start service:

```bash
# Reload systemd
sudo systemctl daemon-reload

# Enable service (auto-start saat boot)
sudo systemctl enable koi-grade

# Start service
sudo systemctl start koi-grade

# Check status
sudo systemctl status koi-grade

# View logs
sudo journalctl -u koi-grade -f
```

### 7. Setup Nginx sebagai Reverse Proxy

Buat konfigurasi Nginx:

```bash
sudo nano /etc/nginx/sites-available/koi-grade
```

Copy konfigurasi berikut:

```nginx
server {
    listen 80;
    server_name your-domain.com;  # Ganti dengan domain Anda

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 86400;
    }

    # Streamlit WebSocket
    location /_stcore/stream {
        proxy_pass http://localhost:8501/_stcore/stream;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_read_timeout 86400;
    }
}
```

Aktifkan konfigurasi:

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/koi-grade /etc/nginx/sites-enabled/

# Test konfigurasi
sudo nginx -t

# Restart Nginx
sudo systemctl restart nginx
```

### 8. Setup Firewall (UFW)

```bash
# Allow SSH (PENTING!)
sudo ufw allow ssh

# Allow HTTP
sudo ufw allow 80/tcp

# Allow HTTPS (untuk SSL nanti)
sudo ufw allow 443/tcp

# Enable firewall
sudo ufw enable

# Check status
sudo ufw status
```

### 9. Setup SSL dengan Let's Encrypt (HTTPS) - Opsional

```bash
# Install Certbot
sudo apt install -y certbot python3-certbot-nginx

# Dapatkan SSL certificate
sudo certbot --nginx -d your-domain.com

# Auto-renewal sudah disetup otomatis
# Test renewal
sudo certbot renew --dry-run
```

### 10. Monitoring dan Maintenance

**Check Status Service:**
```bash
sudo systemctl status koi-grade
```

**View Logs:**
```bash
# Realtime logs
sudo journalctl -u koi-grade -f

# Last 100 lines
sudo journalctl -u koi-grade -n 100

# Logs hari ini
sudo journalctl -u koi-grade --since today
```

**Restart Service:**
```bash
sudo systemctl restart koi-grade
```

**Stop Service:**
```bash
sudo systemctl stop koi-grade
```

---

## 🔧 Troubleshooting

### Aplikasi tidak bisa diakses

1. Check service status:
```bash
sudo systemctl status koi-grade
```

2. Check logs:
```bash
sudo journalctl -u koi-grade -n 50
```

3. Check port:
```bash
sudo netstat -tulpn | grep 8501
```

4. Check firewall:
```bash
sudo ufw status
```

### Permission Errors

```bash
# Fix ownership
sudo chown -R koi-app:koi-app /opt/koi-grade

# Fix permissions
sudo chmod -R 755 /opt/koi-grade
```

### Memory Issues

Jika server kehabisan memory:

```bash
# Check memory
free -h

# Tambah swap
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile

# Make permanent
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

### Dependencies Error

```bash
# Reinstall dependencies
cd /opt/koi-grade
source venv/bin/activate
pip install --force-reinstall -r requirements.txt
```

---

## 📊 Performance Optimization

### 1. Adjust Streamlit Config

Create `.streamlit/config.toml`:

```bash
mkdir -p /opt/koi-grade/.streamlit
nano /opt/koi-grade/.streamlit/config.toml
```

```toml
[server]
maxUploadSize = 200
maxMessageSize = 200

[browser]
gatherUsageStats = false

[theme]
primaryColor = "#FF6B6B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
```

### 2. Setup Log Rotation

```bash
sudo nano /etc/logrotate.d/koi-grade
```

```
/var/log/koi-grade/*.log {
    daily
    missingok
    rotate 14
    compress
    delaycompress
    notifempty
    create 0640 koi-app koi-app
}
```

---

## 🔒 Security Best Practices

1. **Change default SSH port**
2. **Disable root login**
3. **Setup fail2ban**
4. **Regular updates**
5. **Strong passwords**
6. **Setup monitoring (Prometheus, Grafana)**

---

## 📈 Monitoring dengan PM2 (Alternative to Systemd)

Jika prefer menggunakan PM2:

```bash
# Install PM2
sudo npm install -g pm2

# Start aplikasi
cd /opt/koi-grade
source venv/bin/activate
pm2 start "streamlit run app.py" --name koi-grade

# Auto-start on boot
pm2 startup systemd
pm2 save

# Monitoring
pm2 monit
pm2 logs koi-grade
```

---

## 🌐 Domain Configuration

### Setup DNS

Di DNS provider Anda (Cloudflare, Namecheap, dll):

```
Type: A Record
Name: @ atau subdomain
Value: Your-Server-IP
TTL: Auto atau 300
```

---

## 📦 Update Aplikasi

```bash
# Pull changes
cd /opt/koi-grade
git pull origin main

# Update dependencies jika ada perubahan
source venv/bin/activate
pip install -r requirements.txt

# Restart service
sudo systemctl restart koi-grade
```

---

## 💾 Backup

```bash
# Backup script
sudo nano /opt/backup-koi-grade.sh
```

```bash
#!/bin/bash
BACKUP_DIR="/opt/backups"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR
tar -czf $BACKUP_DIR/koi-grade-$DATE.tar.gz /opt/koi-grade

# Keep only last 7 backups
ls -t $BACKUP_DIR/koi-grade-*.tar.gz | tail -n +8 | xargs rm -f
```

```bash
# Make executable
sudo chmod +x /opt/backup-koi-grade.sh

# Add to crontab (daily backup at 2 AM)
sudo crontab -e
```

Add line:
```
0 2 * * * /opt/backup-koi-grade.sh
```

---

## ✅ Deployment Checklist

- [ ] Server setup dan update
- [ ] Python dan dependencies installed
- [ ] Project uploaded ke server
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Aplikasi tested
- [ ] Systemd service configured
- [ ] Nginx reverse proxy setup
- [ ] Firewall configured
- [ ] SSL certificate installed (opsional)
- [ ] Monitoring setup
- [ ] Backup configured
- [ ] Documentation updated

---

## 📞 Support

Jika mengalami masalah:
1. Check logs: `sudo journalctl -u koi-grade -f`
2. Check nginx: `sudo nginx -t`
3. Check firewall: `sudo ufw status`
4. Restart services

---

**Deployment Guide Version:** 1.0  
**Last Updated:** Oktober 2025  
**Tested on:** Ubuntu 22.04 LTS
