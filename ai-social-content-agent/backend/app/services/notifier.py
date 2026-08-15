import httpx
from app.core.config import settings

def send_notification(message: str) -> bool:
    if settings.slack_webhook_url:
        print(f"Sending Slack notification: {message}")
        try:
            httpx.post(settings.slack_webhook_url, json={"text": message})
        except Exception as e:
            print(f"Slack error: {e}")
            
    if settings.resend_api_key:
        print(f"Sending Email notification via Resend: {message}")
        try:
            # You can change the 'to' email address to your actual email
            httpx.post(
                "https://api.resend.com/emails",
                headers={"Authorization": f"Bearer {settings.resend_api_key}"},
                json={
                    "from": "AI Agent <onboarding@resend.dev>",
                    "to": ["kashifkhan09001@gmail.com"], # Replace with your email!
                    "subject": "Your Social Posts are Live!",
                    "text": message
                }
            )
        except Exception as e:
            print(f"Resend email error: {e}")
            
    if not settings.slack_webhook_url and not settings.resend_api_key:
        print(f"Notification (console): {message}")
        
    return True
