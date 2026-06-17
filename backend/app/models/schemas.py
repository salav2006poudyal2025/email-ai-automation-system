from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any

class EmailBase(BaseModel):
    subject: str
    sender: str
    body: str
    threadId: Optional[str] = None
    timestamp: Optional[str] = None

class EmailCreate(EmailBase):
    pass

class EmailDB(EmailBase):
    id: str = Field(alias="_id")
    category: Optional[str] = None
    priority: Optional[str] = None
    sentiment: Optional[str] = None
    summary: Optional[str] = None
    reply_draft: Optional[str] = None
    action: Optional[str] = None
    status: str = "pending" # pending, reviewed, sent

class ThreadDB(BaseModel):
    threadId: str
    messages: List[Dict[str, Any]]
    summary: Optional[str] = None

class ReplyUpdate(BaseModel):
    reply_draft: str
    status: str = "reviewed"
