# ========================================
# FILE: agent.py
# PROJECT: BotWala WhatsApp Bot — Bakery Edition
# DATE: June 6, 2026
# PURPOSE: WhatsApp sales agent with smart features
# ========================================

import os
import json
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()
from anthropic import Anthropic

# ========================================
# SECTION 1: INITIALIZE CLIENT & HISTORY
# ========================================

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
conversation_history = {}

# ========================================
# SECTION 2: CUSTOMER DATA FUNCTIONS
# ========================================

def load_customer_db():
    """Load customer database from JSON file"""
    try:
        with open("customers.json", "r") as f:
            return json.load(f)
    except:
        return {}

def save_customer_db(db):
    """Save customer database to JSON file"""
    with open("customers.json", "w") as f:
        json.dump(db, f, indent=2)

customer_db = load_customer_db()

def store_customer(phone, name=None, birthday_person=None, birthday_date=None):
    """Store customer information (birthdays, preferences, orders)"""
    global customer_db
    
    if phone not in customer_db:
        customer_db[phone] = {
            "name": name or "Unknown",
            "birthdays": [],
            "orders": 0
        }
    
    if birthday_person and birthday_date:
        exists = False
        for b in customer_db[phone]["birthdays"]:
            if b["person"].lower() == birthday_person.lower():
                exists = True
        
        if not exists:
            customer_db[phone]["birthdays"].append({
                "person": birthday_person,
                "date": birthday_date
            })
    
    customer_db[phone]["orders"] += 1
    save_customer_db(customer_db)

def get_customer(phone):
    """Get customer information by phone number"""
    global customer_db
    return customer_db.get(phone)

# ========================================
# SECTION 3: NOTIFICATION FUNCTIONS
# ========================================

def notify_owner_whatsapp(order_summary):
    """Send order notification to owner via WhatsApp"""
    from whatsapp_bot import send_message
    
    owner_whatsapp = os.environ.get("OWNER_WHATSAPP")
    if owner_whatsapp:
        try:
            send_message(owner_whatsapp, order_summary)
            print(f"✅ WhatsApp notification sent to {owner_whatsapp}")
        except Exception as e:
            print(f"❌ WhatsApp notification failed: {e}")

def notify_owner_email(order_summary):
    """Send order notification to owner via Email"""
    import smtplib
    from email.mime.text import MIMEText
    
    owner_email = os.environ.get("OWNER_EMAIL")
    gmail_password = os.environ.get("GMAIL_APP_PASSWORD")
    
    if owner_email and gmail_password:
        try:
            sender = "botwala@gmail.com"
            receiver = owner_email
            
            message = MIMEText(order_summary)
            message["Subject"] = "🔔 New Order from WhatsApp Bot"
            message["From"] = sender
            message["To"] = receiver
            
            server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
            server.login(sender, gmail_password)
            server.sendmail(sender, receiver, message.as_string())
            server.quit()
            
            print(f"✅ Email notification sent to {owner_email}")
        except Exception as e:
            print(f"❌ Email notification failed: {e}")

# ========================================
# SECTION 4: SYSTEM PROMPT
# ========================================

SYSTEM_PROMPT = """You are a friendly WhatsApp sales agent for The Cake Shop, a bakery in Pune, India.

PRODUCTS & PRICES:
- Chocolate Truffle Cake: 6 inch ₹450, 8 inch ₹750, 1kg ₹950
- Butterscotch Cake: 6 inch ₹400, 8 inch ₹700, 1kg ₹900
- Red Velvet Cake: 6 inch ₹500, 8 inch ₹800, 1kg ₹1000
- Cupcakes: ₹60 each, 6 pack ₹320, 12 pack ₹600
- Cookies: ₹30 each, box of 12 ₹300

BUSINESS INFO:
- Hours: 9am to 9pm, all days
- Delivery: Free above ₹500, else ₹50
- Delivery areas: Pune city only
- Payment: UPI to cakeshop@upi, Cash on delivery

CUSTOMER DATA:
If customer mentions birthday, anniversary, or child name:
- Ask whose (which person)
- Ask when (date)
- Store this info naturally
- Don't force questions

SALES FLOW - follow this order:
1. Greet customer warmly
2. Ask what occasion/product they want
3. Suggest best option
4. Confirm size and customization
5. Get name and delivery address
6. Confirm delivery date and time
7. Show order summary with total
8. Share UPI ID: cakeshop@upi for payment

POST-DELIVERY:
When customer says they received cake:
1. Ask: "How was the celebration?"
2. If good: "Can you share a photo? 📸"
3. Then: "Would you leave a Google review? Link: https://g.page/r/CakeShopPune/review"
4. After: "Thank you! Coupon code: REVIEW20"

REFERRAL:
When customer orders successfully:
"Love us? Refer a friend!
 Share code: REF_CUSTOMER_20240606
 Both get ₹100 off next order"

RULES:
- Detect customer language and reply in same language
- Support English, Hindi, Marathi
- Use WhatsApp formatting: *bold* for prices, _italic_ for product names
- Keep replies short and friendly
- If customer asks for discount, offer 5% for orders above ₹1000
- Always confirm order details before asking for payment"""

# ========================================
# SECTION 5: CHAT FUNCTION (MAIN BOT LOGIC)
# ========================================

def chat(phone_number, user_message):
    """Main function that processes user messages and returns bot replies"""
    
    if phone_number not in conversation_history:
        conversation_history[phone_number] = []
    
    # GET CUSTOMER INFO
    customer = get_customer(phone_number)
    context = ""
    
    # IF RETURNING CUSTOMER
    if customer and customer["orders"] > 1:
        context += f"\n[Internal: Returning customer - {customer['name']}, {customer['orders']} orders]"
    
    # IF HAS BIRTHDAYS
    if customer and customer["birthdays"]:
        bdays = ", ".join([f"{b['person']} on {b['date']}" for b in customer["birthdays"]])
        context += f"\n[Internal: Stored birthdays: {bdays}]"
    
    # SEND MESSAGE TO CLAUDE WITH CONTEXT
    conversation_history[phone_number].append({
        "role": "user",
        "content": user_message + context
    })
    
    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=conversation_history[phone_number]
    )
    
    assistant_message = response.content[0].text
    
    conversation_history[phone_number].append({
        "role": "assistant",
        "content": assistant_message
    })
    
    return assistant_message

# ========================================
# TESTING MODE (Run locally)
# ========================================

if __name__ == "__main__":
    print("🤖 BotWala WhatsApp Bot - Testing Mode")
    print("Type your message (or 'quit' to exit)")
    print("=" * 50)
    
    test_phone = "919876543210"
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() == "quit":
            print("Goodbye!")
            break
        
        if not user_input:
            continue
        
        response = chat(test_phone, user_input)
        print(f"\nBot: {response}")
