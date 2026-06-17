from fastapi import APIRouter
from app.core.database import get_database

router = APIRouter()
db = get_database()

@router.get("/stats")
def get_dashboard_stats():
    total_emails = db.emails.count_documents({})
    high_priority = db.emails.count_documents({"priority": "HIGH"})
    pending_replies = db.emails.count_documents({"status": "pending"})
    
    return {
        "total_emails": total_emails,
        "high_priority": high_priority,
        "pending_replies": pending_replies
    }
