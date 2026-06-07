# 🚀 DEPLOYMENT GUIDE

**Time Required:** 30-45 minutes
**Difficulty:** Easy to Medium

---

## STEP 1: PREPARE YOUR CREDENTIALS

Gather these before starting:

```
✅ ANTHROPIC_API_KEY — https://console.anthropic.com
✅ WHATSAPP_TOKEN — From Meta Developers (permanent token)
✅ PHONE_NUMBER_ID — From Meta WhatsApp Business setup
✅ VERIFY_TOKEN — You create this (any string, e.g., bakerybot123)
✅ OWNER_WHATSAPP — Your WhatsApp number (91xxxxxxxxxx)
✅ OWNER_EMAIL — Your email address
✅ GMAIL_APP_PASSWORD — From https://myaccount.google.com/apppasswords
```

---

## STEP 2: SET UP YOUR VPS

### Option A: Hostinger VPS (Recommended for India)

1. **Create VPS**
   - Go to hostinger.com
   - Select VPS → KVM 1 (₹399/month)
   - Choose Ubuntu 22.04 LTS
   - Get IP address (e.g., 187.127.135.126)

2. **Connect to VPS**
   ```bash
   ssh root@YOUR_VPS_IP
   # Enter password
   ```

3. **Update System**
   ```bash
   apt update && apt upgrade -y
   ```

4. **Install Python & Dependencies**
   ```bash
   apt install python3 python3-pip python3-venv git -y
   pip install --upgrade pip
   ```

---

## STEP 3: CLONE & SETUP BOT

### On Your VPS:

```bash
# Create project folder
mkdir -p /root/whatsapp-bakery-agent
cd /root/whatsapp-bakery-agent

# Clone this repo (or copy files)
git clone https://github.com/YOUR_USERNAME/whatsapp-automation-bot-bakery.git .

# Create .env file
cp .env.example .env

# Edit .env with your credentials
nano .env
```

**In nano editor:**
- Press Ctrl+O to save
- Press Ctrl+X to exit

---

## STEP 4: INSTALL DEPENDENCIES

```bash
pip install -r requirements.txt
```

---

## STEP 5: TEST LOCALLY

```bash
python3 agent.py
```

**Try these commands:**
```
You: hi
You: menu
You: I want cake for my son's birthday
```

If bot replies → ✅ Success!

Press Ctrl+C to exit.

---

## STEP 6: SET UP DOMAIN & SSL

### Get Domain
- Buy from GoDaddy, Namecheap, etc. (₹99-499/year)
- Point to your VPS IP

### Get SSL Certificate
```bash
apt install certbot python3-certbot-nginx -y

# Generate certificate
certbot certonly --standalone -d yourdomain.com
```

---

## STEP 7: CONFIGURE NGINX

```bash
apt install nginx -y

# Create config file
nano /etc/nginx/sites-available/default
```

**Paste this config:**
```nginx
server {
    listen 80;
    server_name yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl;
    server_name yourdomain.com;
    
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;
    
    location /webhook {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

```bash
# Test and reload
nginx -t
systemctl reload nginx
```

---

## STEP 8: CREATE SYSTEMD SERVICE

```bash
sudo nano /etc/systemd/system/bakerybot.service
```

**Paste this:**
```
[Unit]
Description=Bakery WhatsApp Bot
After=network.target

[Service]
WorkingDirectory=/root/whatsapp-bakery-agent
ExecStart=/usr/bin/python3 run.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start
systemctl daemon-reload
systemctl enable bakerybot
systemctl start bakerybot

# Check status
systemctl status bakerybot
```

---

## STEP 9: CONFIGURE WEBHOOK ON META

1. Go to Meta Developers
2. Your App → WhatsApp → Configuration
3. **Callback URL:** `https://yourdomain.com/webhook`
4. **Verify Token:** Match your .env VERIFY_TOKEN
5. Click "Verify and Save"

---

## STEP 10: TEST ON WHATSAPP

Send message to your bot WhatsApp number from your phone.

Bot should reply in 1-2 seconds.

---

## STEP 11: MONITOR & TROUBLESHOOT

```bash
# Check bot is running
systemctl status bakerybot

# View logs
journalctl -u bakerybot -f

# Restart if needed
systemctl restart bakerybot
```

---

## TROUBLESHOOTING

### Bot Not Replying

```bash
# Check if service is running
systemctl status bakerybot

# Check for errors
journalctl -u bakerybot -n 50

# Check if port 8000 is listening
netstat -tlnp | grep 8000

# Restart
systemctl restart bakerybot
```

### Webhook Verification Failed

- Check VERIFY_TOKEN matches in .env and Meta
- Check domain/SSL certificate is valid
- Check Nginx is forwarding correctly: `curl https://yourdomain.com/webhook`

### Email Notifications Not Working

- Check Gmail App Password is correct (16 chars, spaces removed)
- Check OWNER_EMAIL is valid
- Check GMAIL_APP_PASSWORD in .env

---

## PRODUCTION CHECKLIST

- [ ] Domain purchased and pointed to VPS
- [ ] SSL certificate installed
- [ ] .env file created with all credentials
- [ ] Bot tested locally (python3 agent.py)
- [ ] systemd service created and running
- [ ] Nginx configured and forwarding
- [ ] Webhook verified on Meta
- [ ] WhatsApp message tested
- [ ] Owner notifications tested (WhatsApp + Email)
- [ ] Logs being monitored

---

## UPDATING THE BOT

When you make changes to agent.py:

```bash
# Download new version
cd /root/whatsapp-bakery-agent
git pull

# Restart service
systemctl restart bakerybot

# Verify
systemctl status bakerybot
```

---

## BACKUP

Keep backups of:
- `.env` file (credentials)
- `customers.json` (customer data)
- `agent.py` (your customizations)

---

## MONTHLY COSTS

- VPS: ₹399/month
- Domain: ₹8-40/month
- SMS Notifications: ₹0 (free for test phase)
- **Total: ₹407-439/month**

---

## NEXT STEPS

1. Deploy to VPS
2. Test with first client
3. Collect testimonial
4. List on Instagram
5. Sell to next client (3x faster deployment)

---

**Questions? Check REFERENCE/ folder for detailed documentation.**

