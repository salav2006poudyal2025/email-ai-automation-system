# AI Email Automation System - System Design

## 1. Introduction
This document provides a high-level overview of the architectural choices, technology stack, and flow of data in the "AI Email Sorting + Smart Reply Assistant".

## 2. Technology Stack (100% Free)
- **Frontend**: Next.js (React), Tailwind CSS
- **Backend**: FastAPI (Python), Uvicorn
- **Database**: MongoDB Community (Local)
- **AI Models**: Groq API (LLaMA 3 Free Tier)
- **Integrations**: Gmail API, Slack Incoming Webhooks

## 3. System Architecture
1. **Cron Job / Scheduler (APScheduler)**:
   - Polls the Gmail API every 2 minutes for UNREAD emails.
2. **FastAPI Backend**:
   - Parses email data (Base64 decoded).
   - Sends the email subject, sender, and body to the Groq API.
3. **Groq API**:
   - Uses a tailored master prompt to analyze the email.
   - Outputs strict JSON containing classification, priority, sentiment, and a drafted reply.
4. **MongoDB**:
   - Stores the full structured payload.
5. **Next.js Frontend**:
   - Fetches emails via REST endpoints.
   - Provides a Dashboard for Analytics.
   - Allows users to review, edit, and send the AI's drafted reply.
6. **Slack Integration**:
   - If an email is classified as `HIGH` priority, an immediate HTTP POST request is sent to a Slack Webhook.

## 4. Edge Cases Handled
- **No API Key**: Graceful fallback and error reporting.
- **Empty Emails**: Ignored by parser.
- **Rate Limits**: Groq limits can be managed using simple sleep timers if handling batch emails.

## 5. Security & Privacy
- Credentials are not hardcoded.
- Uses `token.json` and `.env` securely.
- No auto-reply enabled. The human-in-the-loop requirement guarantees that no AI hallucinations are ever sent directly to clients.
