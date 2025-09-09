import requests
from datetime import datetime
from config import Config


class TelegramBot:
    def __init__(self):
        self.bot_token = Config.TELEGRAM_BOT_TOKEN
        self.chat_id = Config.TELEGRAM_CHAT_ID
        self.base_url = f"https://api.telegram.org/bot{self.bot_token}"

    def send_message(self, text, parse_mode='HTML'):
        try:
            url = f"{self.base_url}/sendMessage"
            payload = {
                'chat_id': self.chat_id,
                'text': text,
                'parse_mode': parse_mode,
                'disable_web_page_preview': True
            }

            response = requests.post(url, json=payload)
            return response.status_code == 200

        except Exception as e:
            print(f"Telegram send error: {e}")
            return False

    def send_notification_alert(self, notification_data):
        message = "🔔 <b>Новое уведомление OneSignal</b>\n\n"

        if 'headings' in notification_data:
            message += f"📋 Заголовок: <b>{notification_data['headings'].get('en', 'No title')}</b>\n"

        if 'contents' in notification_data:
            message += f"📝 Содержание: {notification_data['contents'].get('en', 'No content')}\n"

        if 'successful' in notification_data:
            message += f"✅ Успешно отправлено: <b>{notification_data['successful']:,}</b>\n"

        if 'failed' in notification_data:
            message += f"❌ Не удалось отправить: <b>{notification_data['failed']:,}</b>\n"

        message += f"⏰ Время: <b>{datetime.now().strftime('%Y-%m-%d %H:%M')}</b>"

        return self.send_message(message)