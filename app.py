from flask import Flask, request, jsonify
from datetime import datetime
from onesignal_client import OneSignalClient
from telegram_bot import TelegramBot
from config import Config
import threading
import time

app = Flask(__name__)
onesignal = OneSignalClient()
telegram_bot = TelegramBot()

# Хранилище для последних уведомлений
last_notifications = set()


def check_onesignal_stats():
    """Периодическая проверка статистики"""
    while True:
        try:
            stats = onesignal.get_app_stats()
            if stats:
                message = "📊 <b>OneSignal Статистика</b>\n\n"
                message += f"👥 Подписчики: <b>{stats.get('players', 0):,}</b>\n"
                message += f"🎯 Активные: <b>{stats.get('active_players', 0):,}</b>\n"
                telegram_bot.send_message(message)

            # Проверяем новые уведомления
            notifications = onesignal.get_notifications()
            for notification in notifications:
                notification_id = notification.get('id')
                if notification_id and notification_id not in last_notifications:
                    last_notifications.add(notification_id)
                    telegram_bot.send_notification_alert(notification)

        except Exception as e:
            print(f"Stats check error: {e}")

        time.sleep(300)  # 5 минут


@app.route('/')
def home():
    return jsonify({'status': 'online', 'service': 'OneSignal Telegram Bot'})


@app.route('/webhook/onesignal', methods=['POST'])
def onesignal_webhook():
    """Webhook для OneSignal"""
    try:
        secret = request.headers.get('X-Webhook-Secret')
        if secret != Config.WEBHOOK_SECRET:
            return jsonify({'error': 'Invalid secret'}), 403

        data = request.json
        event_type = data.get('type')

        if event_type == 'notification_sent':
            telegram_bot.send_notification_alert(data)
        elif event_type == 'subscription_create':
            message = f"🎉 Новый подписчик!\nID: {data.get('user_id', 'Unknown')}"
            telegram_bot.send_message(message)

        return jsonify({'status': 'success'})

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/stats')
def get_stats():
    """Получить текущую статистику"""
    stats = onesignal.get_app_stats()
    return jsonify({'status': 'success', 'data': stats})


def start_background_tasks():
    """Запуск фоновых задач"""
    thread = threading.Thread(target=check_onesignal_stats)
    thread.daemon = True
    thread.start()


if __name__ == '__main__':
    start_background_tasks()
    telegram_bot.send_message("🤖 Бот запущен и готов к работе!")
    app.run(host=Config.HOST, port=Config.PORT, debug=False)