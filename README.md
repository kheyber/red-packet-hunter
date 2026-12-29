
import os
import json
import urllib.request

TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

def send_message(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    data = {
        "chat_id": CHAT_ID,
        "text": message
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode(),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(request, timeout=20) as response:
        print(response.read().decode())

if __name__ == "__main__":
    send_message(
        "🤖 Red Packet Hunter aktivdir!\n\n"
        "Telegram bağlantısı uğurla yoxlanılır.\n"
        "Növbəti mərhələ: Red Packet axtarışı."
    )
