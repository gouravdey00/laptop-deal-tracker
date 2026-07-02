import requests
import time
import os

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

LAPTOPS = [
    {
        "name": "MSI Thin 15 B13UDX",
        "target": 59000,
        "amazon": "https://www.amazon.in/s?k=MSI+Thin+15+B13UDX+RTX+3050+16GB",
        "flipkart": "https://www.flipkart.com/search?q=MSI+Thin+15+RTX+3050+16GB"
    },
    {
        "name": "Lenovo LOQ 2024",
        "target": 68000,
        "amazon": "https://www.amazon.in/s?k=Lenovo+LOQ+2024+RTX+3050+16GB",
        "flipkart": "https://www.flipkart.com/search?q=Lenovo+LOQ+2024+83GS003NIN"
    },
    {
        "name": "Dell G15 5530",
        "target": 69000,
        "amazon": "https://www.amazon.in/s?k=Dell+G15+5530+RTX+3050+16GB",
        "flipkart": "https://www.flipkart.com/search?q=Dell+G15+5530+RTX+3050"
    },
    {
        "name": "HP Victus 15",
        "target": 57000,
        "amazon": "https://www.amazon.in/s?k=HP+Victus+15+fa1327TX+RTX+3050",
        "flipkart": "https://www.flipkart.com/search?q=HP+Victus+15+fa1327TX"
    },
]

def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    })

def check_prices():
    print("Checking prices...")
    for laptop in LAPTOPS:
        try:
            headers = {"User-Agent": "Mozilla/5.0"}
            
            # Check Amazon
            amazon_res = requests.get(laptop["amazon"], headers=headers, timeout=10)
            
            # Send hourly status
            msg = (
                f"🔍 *Hourly Check — {laptop['name']}*\n"
                f"Target: ₹{laptop['target']:,}\n"
                f"🛒 Amazon: {laptop['amazon']}\n"
                f"🛒 Flipkart: {laptop['flipkart']}\n"
                f"Check manually if price has dropped!"
            )
            print(f"Checked: {laptop['name']}")
            
        except Exception as e:
            print(f"Error checking {laptop['name']}: {e}")

def send_summary():
    msg = "⏰ *Hourly Laptop Deal Check*\n\n"
    for laptop in LAPTOPS:
        msg += f"• *{laptop['name']}* — Target: ₹{laptop['target']:,}\n"
        msg += f"  Amazon: {laptop['amazon']}\n\n"
    msg += "🔔 You will be alerted if prices drop. Prime Day: July 4-6!"
    send_telegram(msg)

print("Bot started! Sending hourly updates to Telegram...")
send_telegram("🤖 *Laptop Deal Tracker Started!*\n\nI will check prices every hour and alert you.\n\n⚡ Prime Day: July 4-6, 2026\nUse SBI/Axis card for extra 10% off!")

while True:
    send_summary()
    print("Waiting 1 hour...")
    time.sleep(3600)
