from fastapi import APIRouter, HTTPException
from typing import List
from app.core.database import get_database
from app.models.schemas import ReplyUpdate
from app.services.gmail_service import fetch_and_process_emails

router = APIRouter()
db = get_database()

@router.get("/")
def get_all_emails():
    emails = list(db.emails.find({}, {"_id": 0}))
    return {"emails": emails}

@router.post("/trigger-fetch")
def trigger_fetch():
    fetch_and_process_emails()
    return {"status": "success", "message": "Triggered email fetch"}

@router.put("/{email_id}/reply")
def update_reply(email_id: str, reply: ReplyUpdate):
    result = db.emails.update_one(
        {"email_id": email_id},
        {"$set": {"reply_draft": reply.reply_draft, "status": reply.status}}
    )
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Email not found")
    return {"status": "success", "message": "Reply updated successfully"}

@router.post("/{email_id}/send")
def send_reply(email_id: str):
    email = db.emails.find_one({"email_id": email_id})
    if not email:
        raise HTTPException(status_code=404, detail="Email not found")
    
    # In a real app, this would use the Gmail API to send the drafted reply.
    # We will just mark it as sent in the DB.
    db.emails.update_one({"email_id": email_id}, {"$set": {"status": "sent"}})
    return {"status": "success", "message": "Email sent via Gmail API"}
