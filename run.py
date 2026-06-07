# ========================================
# FILE: run.py
# PURPOSE: Launcher script for the bot
# ========================================

from dotenv import load_dotenv
load_dotenv()

from whatsapp_bot import app

if __name__ == "__main__":
    print("🤖 Starting BotWala WhatsApp Bot...")
    print("Running on port 8000")
    app.run(port=8000, host="0.0.0.0", debug=False)
