import requests
from config import Config


class OneSignalClient:
    def __init__(self):
        self.app_id = Config.ONESIGNAL_APP_ID
        self.api_key = Config.ONESIGNAL_API_KEY
        self.base_url = Config.ONESIGNAL_APPS_URL
        self.headers = {
            'Authorization': f'Basic {self.api_key}',
            'Content-Type': 'application/json'
        }

    def get_app_stats(self):
        try:
            url = f"{self.base_url}/{self.app_id}"
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()

            data = response.json()
            return {
                'players': data.get('players', 0),
                'active_players': data.get('active_players', 0),
                'last_notification': data.get('last_notification_sent_at')
            }

        except Exception as e:
            print(f"OneSignal API error: {e}")
            return None

    def get_notifications(self, limit=5):
        try:
            url = f"{self.base_url}/{self.app_id}/notifications"
            params = {'limit': limit, 'offset': 0}

            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()

            return response.json().get('notifications', [])

        except Exception as e:
            print(f"OneSignal notifications error: {e}")
            return []