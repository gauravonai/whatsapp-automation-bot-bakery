# 🤖 WhatsApp Automation Bot — Bakery Edition

**Project:** BotWala WhatsApp AI Sales Agent for Bakeries
**Status:** ✅ Production Ready
**Last Updated:** June 6, 2026

---

## 📋 What This Bot Does

A fully autonomous AI-powered WhatsApp sales agent that:

- ✅ Greets customers warmly
- ✅ Shows full product menu
- ✅ Handles complete sales flow (product → size → customization → address → payment)
- ✅ Detects customer language (English/Hindi/Marathi)
- ✅ Remembers customer birthdays
- ✅ Collects post-delivery reviews
- ✅ Generates referral codes
- ✅ Recognizes returning customers
- ✅ Sends order notifications to owner (WhatsApp + Email)
- ✅ Processes payments via UPI
- ✅ Runs 24/7 with zero human intervention

---

## 🏗️ Project Structure

```
whatsapp-automation-bot-bakery/
├── agent.py                          # Main bot logic with Claude AI
├── whatsapp_bot.py                   # Flask webhook for WhatsApp messages
├── run.py                            # Launcher script
├── requirements.txt                  # Python dependencies
├── .env.example                      # Template for environment variables
├── .env                              # Your credentials (NOT shared)
├── README.md                         # This file
├── DEPLOYMENT.md                     # Step-by-step deployment guide
├── ARCHITECTURE.md                   # How everything works
│
├── REFERENCE/                        # Reference documentation
│   ├── REFERENCE_BAKERY_AGENT.py     # Complete agent.py example
│   ├── REFERENCE_4_FEATURES_EXPLAINED.md
│   └── REFERENCE_FLASK_WEBHOOK.md
│
└── docs/                             # Additional documentation
    ├── SETUP_GUIDE.md
    ├── TROUBLESHOOTING.md
    └── CUSTOMIZATION.md
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- Meta WhatsApp Business API account
- Anthropic API key (Claude)
- Hostinger VPS (or any Linux server)
- Domain with SSL certificate

### Installation (30 minutes)

1. **Clone/Download this repo**
   ```bash
   git clone https://github.com/YOUR_USERNAME/whatsapp-automation-bot-bakery.git
   cd whatsapp-automation-bot-bakery
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up .env file**
   ```bash
   cp .env.example .env
   # Edit .env with your credentials
   nano .env
   ```

4. **Test locally**
   ```bash
   python3 agent.py
   # Try: "hi" → should get welcome message
   # Try: "menu" → should show products
   ```

5. **Deploy to VPS**
   - See `DEPLOYMENT.md` for full instructions
   - Takes ~15 minutes to deploy

---

## 📊 Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| AI Brain | Claude Opus 4.5 (Anthropic) | Conversation logic |
| Messaging | Meta WhatsApp Business API | Customer interface |
| Server | Flask (Python) | Webhook server |
| Hosting | Hostinger VPS | 24/7 uptime |
| Database | JSON (customers.json) | Customer data |
| Notifications | WhatsApp + Email SMTP | Owner alerts |

---

## 🎯 Features Explained

### 1. Birthday Memory
- Automatically asks for birthday (if customer mentions it)
- Stores in `customers.json`
- Suggests related products next time

### 2. Review Collection
- Asks "How was the celebration?" after delivery
- Requests Google review
- Provides discount code (REVIEW20)

### 3. Referral System
- Generates unique referral codes
- Tracks who refers whom
- Offers ₹100 discount for both parties

### 4. Customer Recognition
- Remembers repeat customers
- Tracks number of orders
- Personalizes greetings ("Welcome back, Rahul!")

### 5. Order Notifications
- Sends WhatsApp message to owner instantly
- Sends email backup notification
- Shows complete order details (customer, items, delivery time)

---

## 📱 How It Works

```
Customer sends message on WhatsApp
              ↓
Meta WhatsApp Cloud API receives it
              ↓
Sends POST request to your webhook (whatsapp_bot.py)
              ↓
Flask extracts: phone number + message text
              ↓
Calls chat() function in agent.py
              ↓
Claude AI processes message
              ↓
Returns intelligent response
              ↓
Flask sends response back via WhatsApp API
              ↓
Customer receives message on WhatsApp
              ↓
(Optional) Owner gets WhatsApp + Email notification
```

---

## 🔧 Configuration

### .env File

```env
# Anthropic API
ANTHROPIC_API_KEY=sk-ant-xxxxx

# WhatsApp
WHATSAPP_TOKEN=your_permanent_token
PHONE_NUMBER_ID=920153541191443
VERIFY_TOKEN=bakerybot123

# Owner Notifications
OWNER_WHATSAPP=919876543210
OWNER_EMAIL=your-email@gmail.com
GMAIL_APP_PASSWORD=xxxx xxxx xxxx xxxx
```

### SYSTEM_PROMPT Customization

Edit the `SYSTEM_PROMPT` in `agent.py`:

- Update business name (The Cake Shop → Your Bakery)
- Update products and prices
- Update delivery areas
- Update contact info
- Update Google review link

---

## 📦 Deployment Options

### Option 1: Hostinger VPS (Recommended)
- ✅ Cheap (₹399/month)
- ✅ Full control
- ✅ Good for India
- Takes 15 minutes to deploy

### Option 2: Railway.app
- ✅ Easy deployment
- ✅ Free tier available
- Takes 5 minutes

### Option 3: Render.com
- ✅ Simple interface
- ✅ Free tier available
- Takes 10 minutes

See `DEPLOYMENT.md` for detailed instructions.

---

## 🧪 Testing

### Test Locally

```bash
python3 agent.py
# Interactive chat mode
# Type: "hi" → bot should reply
# Type: "menu" → bot should show products
```

### Test on WhatsApp

1. Start bot: `python3 run.py`
2. Set up webhook on Meta
3. Send WhatsApp message to bot number
4. Bot should reply

See `DEPLOYMENT.md` for webhook setup.

---

## 📊 Database Structure

### customers.json

```json
{
  "919876543210": {
    "name": "Rahul",
    "birthdays": [
      {
        "person": "Aarav",
        "date": "15 August"
      }
    ],
    "orders": 3
  }
}
```

Auto-created when first customer messages bot.

---

## 🔐 Security

✅ **Environment variables** → Credentials in .env (not in code)
✅ **HTTPS required** → All communication encrypted
✅ **Verify token** → Only Meta can trigger webhook
✅ **Input validation** → Claude handles user input safely

**Important:** Never commit `.env` to GitHub!

---

## 📞 Support & Troubleshooting

See `docs/TROUBLESHOOTING.md` for:
- Bot not replying
- Webhook verification fails
- Payment issues
- Language detection problems

---

## 🎓 Learning Resources

- `REFERENCE_BAKERY_AGENT.py` — Complete working code
- `REFERENCE_4_FEATURES_EXPLAINED.md` — How 4 features work
- `REFERENCE_FLASK_WEBHOOK.md` — How webhook works
- `DEPLOYMENT.md` — Complete setup guide
- `ARCHITECTURE.md` — System design

---

## 💡 For Dental Clinic

This same bot can be adapted for:
- Appointment booking
- Service selection
- Patient reminders
- Review collection
- Referral discounts

Just update `SYSTEM_PROMPT` and database field names. Code stays 85% same!

---

## 📈 Scaling for Multiple Clients

Each client gets:
- Separate folder: `/root/client-name-agent/`
- Separate `.env` with their credentials
- Separate systemd service
- Separate database
- Same code (95% reusable)

Setup time per client: 30 minutes

---

## 📝 License

This project is created for BotWala agency.

---

## 👨‍💼 Author

**Gaurav Shelke**
- Instagram: @gauravon.ai
- Agency: BotWala
- Location: Pune, India

---

## 🚀 Ready to Deploy?

1. Edit `.env` with your credentials
2. Follow `DEPLOYMENT.md` step-by-step
3. Test on WhatsApp
4. Tell your first client!

**Happy bot building!** 🎉

