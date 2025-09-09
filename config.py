import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # Telegram
    TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')

    # OneSignal
    ONESIGNAL_APP_ID = os.getenv('ONESIGNAL_APP_ID')
    ONESIGNAL_API_KEY = os.getenv('ONESIGNAL_API_KEY')

    # Server
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))
    WEBHOOK_SECRET = os.getenv('WEBHOOK_SECRET', 'default_secret')

    # OneSignal API
    ONESIGNAL_API_URL = "https://api.onesignal.com"
    ONESIGNAL_APPS_URL = f"{ONESIGNAL_API_URL}/apps"