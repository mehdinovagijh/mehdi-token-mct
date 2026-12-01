
import requests
import time
import random

TOKEN = "YOUR_BOT_TOKEN"

URL = f"https://api.telegram.org/bot{TOKEN}/"

def send_message(chat_id, text):
    requests.post(URL + "sendMessage", data={
        "chat_id": chat_id,
        "text": text
    })

def main():
    offset = 0

    while True:
        try:
            data = requests.get(
                URL + "getUpdates",
                params={"offset": offset, "timeout": 30}
            ).json()

            for update in data.get("result", []):
                offset = update["update_id"] + 1
                message = update.get("message", {})
                chat_id = message.get("chat", {}).get("id")
                text = message.get("text", "")

                if not chat_id:
                    continue

                if text == "/start":
                    send_message(
                        chat_id,
                        "سلام! به ربات شخصی MCT خوش آمدی 🌹\n"
                        "/signal - دریافت سیگنال آزمایشی\n"
                        "/help - راهنما"
                    )

                elif text == "/signal":
                    number = round(random.uniform(1.2, 2.0), 2)
                    send_message(
                        chat_id,
                        f"سیگنال آزمایشی MCT 🎯\n"
                        f"عدد تصادفی: {number}x\n"
                        "توجه: این عدد پیش‌بینی واقعی نیست."
                    )

                elif text == "/help":
                    send_message(
                        chat_id,
                        "دستورات ربات:\n"
                        "/start\n/signal\n/help"
                    )

        except Exception as error:
            print(error)
            time.sleep(5)

if __name__ == "__main__":
    main()
