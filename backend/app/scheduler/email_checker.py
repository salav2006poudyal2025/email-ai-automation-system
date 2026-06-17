from apscheduler.schedulers.background import BackgroundScheduler
from app.services.gmail_service import fetch_and_process_emails

def start_scheduler():
    scheduler = BackgroundScheduler()
    # Check emails every 2 minutes
    scheduler.add_job(fetch_and_process_emails, 'interval', minutes=2)
    scheduler.start()
    print("Background scheduler started. Polling for emails every 2 minutes.")
