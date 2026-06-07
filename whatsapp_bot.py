# ========================================
# FILE: whatsapp_bot.py
# PROJECT: BotWala WhatsApp Bot
# PURPOSE: Flask webhook for WhatsApp messages
# ========================================

from flask import Flask, request
import os
import requests
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)

from agent import chat

WHATSAPP_TOKEN = os.environ.get("WHATSAPP_TOKEN")
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN")
PHONE_NUMBER_ID = os.environ.get("PHONE_NUMBER_ID")

# ========================================
# WEBHOOK VERIFICATION (GET)
# ========================================

@app.route("/webhook", methods=["GET"])
def verify_webhook():
    """Verify webhook ownership with Meta"""
    mode = request.args.get("hub.mode")
    challenge = request.args.get("hub.challenge")
    verify_token = request.args.get("hub.verify_token")
    
    if mode == "subscribe" and verify_token == VERIFY_TOKEN:
        return challenge
    else:
        return "Forbidden", 403

# ========================================
# MESSAGE HANDLING (POST)
# ========================================

@app.route("/webhook", methods=["POST"])
def handle_message():
    """Receive and process WhatsApp messages"""
    try:
        data = request.get_json()
        
        if "entry" in data:
            for entry in data["entry"]:
                if "changes" in entry:
                    for change in entry["changes"]:
                        if "value" in change:
                            value = change["value"]
                            
                            if "messages" in value:
                                for message in value["messages"]:
                                    phone_number = message.get("from")
                                    
                                    if "text" in message:
                                        user_message = message["text"]["body"]
                                        
                                        # Call bot
                                        bot_response = chat(phone_number, user_message)
                                        
                                        # Send response
                                        send_message(phone_number, bot_response)
        
        return "ok", 200
        
    except Exception as e:
        print(f"Error: {e}")
        return "ok", 200

# ========================================
# SEND MESSAGE TO CUSTOMER
# ========================================

def send_message(phone_number, message_text):
    """Send message via WhatsApp API"""
    url = f"https://graph.instagram.com/v25.0/{PHONE_NUMBER_ID}/messages"
    
    payload = {
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "to": phone_number,
        "type": "text",
        "text": {
            "body": message_text
        }
    }
    
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }
    
    response = requests.post(url, json=payload, headers=headers)
    print(f"WhatsApp Response: {response.status_code}")
    
    return response

# ========================================
# RUN SERVER
# ========================================

if __name__ == "__main__":
    app.run(port=8000, host="0.0.0.0", debug=False)
