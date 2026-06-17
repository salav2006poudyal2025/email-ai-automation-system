import os
import base64
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from app.services.ai_service import process_email_with_ai
from app.services.slack_service import send_urgent_slack_alert
from app.core.database import get_database

SCOPES = ['https://www.googleapis.com/auth/gmail.modify']
db = get_database()

def get_gmail_service():
    creds = None
    token_path = 'token.json'
    credentials_path = 'credentials.json'

    if os.path.exists(token_path):
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(credentials_path):
                print(f"Missing {credentials_path}. Cannot authenticate Gmail.")
                return None
            flow = InstalledAppFlow.from_client_secrets_file(credentials_path, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(token_path, 'w') as token:
            token.write(creds.to_json())

    service = build('gmail', 'v1', credentials=creds)
    return service

def fetch_and_process_emails():
    service = get_gmail_service()
    if not service:
        return
    
    results = service.users().messages().list(userId='me', labelIds=['UNREAD'], maxResults=10).execute()
    messages = results.get('messages', [])

    if not messages:
        print('No new messages found.')
        return

    for message in messages:
        msg_id = message['id']
        thread_id = message['threadId']
        msg = service.users().messages().get(userId='me', id=msg_id, format='full').execute()
        
        headers = msg['payload'].get('headers', [])
        subject = next((header['value'] for header in headers if header['name'] == 'Subject'), 'No Subject')
        sender = next((header['value'] for header in headers if header['name'] == 'From'), 'Unknown Sender')
        
        # Simple extraction (handles mostly text)
        body = ""
        if 'parts' in msg['payload']:
            for part in msg['payload']['parts']:
                if part['mimeType'] == 'text/plain':
                    data = part['body'].get('data')
                    if data:
                        body = base64.urlsafe_b64decode(data).decode('utf-8')
                        break
        else:
            data = msg['payload']['body'].get('data')
            if data:
                body = base64.urlsafe_b64decode(data).decode('utf-8')

        print(f"Processing Email: {subject}")
        
        # Process with AI
        ai_result = process_email_with_ai(subject, sender, body)
        
        email_data = {
            "email_id": msg_id,
            "threadId": thread_id,
            "subject": subject,
            "sender": sender,
            "body": body,
            "category": ai_result.get('category'),
            "priority": ai_result.get('priority'),
            "sentiment": ai_result.get('sentiment'),
            "summary": ai_result.get('summary'),
            "reply_draft": ai_result.get('reply_draft'),
            "action": ai_result.get('action'),
            "status": "pending"
        }
        
        # Store in DB
        db.emails.update_one({"email_id": msg_id}, {"$set": email_data}, upsert=True)
        
        # Alert if HIGH priority
        if email_data['priority'] == 'HIGH':
            send_urgent_slack_alert(subject, sender, email_data['summary'], email_data['action'])
            
        # Mark as read
        service.users().messages().modify(userId='me', id=msg_id, body={'removeLabelIds': ['UNREAD']}).execute()
        print(f"Processed and stored {msg_id}")
