import requests
from app.core.config import settings

def send_urgent_slack_alert(subject: str, sender: str, summary: str, action: str):
    if not settings.SLACK_WEBHOOK_URL:
        print("Slack Webhook URL not configured.")
        return False
        
    message = {
        "text": (
            f"🚨 *URGENT EMAIL ALERT*\n"
            f"*From:* {sender}\n"
            f"*Subject:* {subject}\n"
            f"*Summary:* {summary}\n"
            f"*Action Required:* {action}"
        )
    }
    
    try:
        response = requests.post(settings.SLACK_WEBHOOK_URL, json=message)
        return response.status_code == 200
    except Exception as e:
        print(f"Failed to send Slack alert: {e}")
        return False
