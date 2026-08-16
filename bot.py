import os

import requests


def send_telegram_message(bot_token, chat_id, text):
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    response = requests.post(
        url,
        data={
            "chat_id": chat_id,
            "text": text,
        },
        timeout=30,
    )

    response.raise_for_status()

    result = response.json()

    if not result.get("ok"):
        raise RuntimeError(f"Telegram API error: {result}")

    return result


def main():
    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")

    if not bot_token or not chat_id:
        print("Local validation mode: Telegram secrets are not configured.")
        print("Telegram delivery will run through GitHub Actions.")
        return

    print("Telegram Bot starting...")

    send_telegram_message(
        bot_token,
        chat_id,
        "Telegram Bot Template test successful.",
    )

    print("Telegram delivery: PASS")
    print("Telegram Bot completed successfully.")


if __name__ == "__main__":
    main()
