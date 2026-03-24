import requests

TOKEN = "8769522763:AAF8uZBP_36h67uyImhbqIyEhgaH55XpFzU"
CHAT_ID = "6234115420"

def send_alert(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    try:
        response = requests.post(url, data={
            "chat_id": CHAT_ID,
            "text": message
        })

        print("Telegram response:", response.text)

    except Exception as e:
        print("Error sending alert:", e)