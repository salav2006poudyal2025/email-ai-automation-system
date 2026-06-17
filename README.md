# AI Email Sorting + Smart Reply Assistant (Business Inbox Agent)

Welcome to the comprehensive development guide for your final year project. This document serves as your master blueprint to build the complete, 100% free-stack AI Email Automation System from scratch.

---

## 🎯 Project Phases Overview

- **Phase 0:** Environment & Prerequisites Setup
- **Phase 1:** API Keys & Database Configuration
- **Phase 2:** Backend Architecture (FastAPI & Python)
- **Phase 3:** AI Integration (Groq & Prompts)
- **Phase 4:** Frontend Development (Next.js & Tailwind)
- **Phase 5:** Automation & Notifications (Scheduler & Slack)
- **Phase 6:** Final Integration & Viva Preparation

---

## ⚙️ Phase 0: Prerequisites & Initial Setup

Before writing any code, ensure your local development environment has the necessary tools installed.

### 1. Install Required Software
- **Python (3.9+)**: Backend framework execution. [Download Python](https://www.python.org/downloads/)
- **Node.js (18+)**: Frontend framework execution. [Download Node.js](https://nodejs.org/)
- **MongoDB Community Server**: Free local database. [Download MongoDB](https://www.mongodb.com/try/download/community)
- **MongoDB Compass**: GUI to view your local database. (Usually installs with MongoDB Community).
- **Git**: For version control. [Download Git](https://git-scm.com/)
- **VS Code**: Recommended IDE.

### 2. Scaffold the Project Structure
Open your terminal and create the base folder structure:

```bash
mkdir email-ai-automation-system
cd email-ai-automation-system

# Create the main directories
mkdir backend frontend database docs prompts scripts

# Create backend sub-directories
cd backend
mkdir -p app/core app/api app/services app/models app/ai app/scheduler app/utils
cd ..

# Your structure should now match the layout planned in your initial design.
```

---

## 🔑 Phase 1: API Keys & Credentials Setup

You need to obtain API keys for the external services. **Keep these secret and never commit them to public repositories.**

### 1. Google Cloud Console (Gmail API)
1. Go to [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project named "AI Email Assistant".
3. Navigate to **APIs & Services > Library** and enable the **Gmail API**.
4. Go to **OAuth consent screen** and configure it for "External" (add your own email as a test user).
5. Go to **Credentials**, click **Create Credentials -> OAuth client ID** (Application type: Desktop App or Web App).
6. Download the `credentials.json` file. You will place this in your backend folder later.

### 2. Groq API (LLaMA 3 Free Tier)
1. Go to [Groq Console](https://console.groq.com/).
2. Sign up and navigate to API Keys.
3. Generate a new API Key and save it securely.

### 3. Slack Webhook (Alerts)
1. Go to [Slack API](https://api.slack.com/messaging/webhooks).
2. Create a new App in your Slack workspace.
3. Enable Incoming Webhooks and create a Webhook URL for a specific channel (e.g., `#urgent-emails`).
4. Save the Webhook URL.

---

## 🐍 Phase 2: Backend Architecture (FastAPI)

Let's build the core engine that fetches emails, connects to AI, and serves data to the frontend.

### 1. Initialize Python Environment
```bash
cd backend
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

### 2. Install Dependencies
Create a `requirements.txt` file in `backend/` and add:
```txt
fastapi
uvicorn
pymongo
google-api-python-client
google-auth-httplib2
google-auth-oauthlib
groq
apscheduler
python-dotenv
beautifulsoup4
```
Run `pip install -r requirements.txt`.

### 3. Create Environment Variables
Create a `.env` file in the `backend/` folder:
```env
MONGO_URI=mongodb://localhost:27017
DATABASE_NAME=email_ai_system
GROQ_API_KEY=your_groq_api_key_here
SLACK_WEBHOOK_URL=your_slack_webhook_here
```

### 4. Step-by-Step Implementation Guide
1. **Database Setup (`app/core/database.py`)**: Use `pymongo` to connect to `MONGO_URI`.
2. **Gmail Service (`app/services/gmail_service.py`)**: Write functions to authenticate using `credentials.json` and fetch unread emails using the `users().messages().list()` API.
3. **API Endpoints (`app/main.py` & `app/api/`)**: Set up FastAPI routes. For example, `GET /api/emails` to retrieve emails from the database for the frontend.

---

## 🧠 Phase 3: AI Engine Integration

This is the brain of your project.

### 1. Define the Prompts (`prompts/master_prompt.txt`)
Create the master prompt based on your design. It must instruct the LLM to output strict JSON containing `category`, `priority`, `sentiment`, `summary`, `reply_draft`, and `action`.

### 2. AI Service (`app/services/ai_service.py`)
Write a Python class that:
1. Takes the email subject and body.
2. Injects them into the master prompt.
3. Sends the prompt to the Groq API (using the `groq` Python library).
4. Parses the returned JSON.

*Pro-tip:* If the AI returns malformed JSON, ensure you have basic error handling/fallback logic.

---

## ⚛️ Phase 4: Frontend Development (Next.js)

Now, let's build the dashboard for the human-in-the-loop review system.

### 1. Initialize Next.js
Open a new terminal and navigate to your project root.
```bash
npx create-next-app@latest frontend
# Follow the prompts:
# TypeScript: No (or Yes if you prefer)
# ESLint: Yes
# Tailwind CSS: Yes
# src/ directory: No (or Yes)
# App Router: No (Use Pages router for simplicity as per your design, or App router if familiar)
```

### 2. Install Additional Frontend Packages
```bash
cd frontend
npm install axios react-icons moment
```

### 3. Develop Components
Referencing your planned structure:
1. **Navbar**: Navigation between Inbox, Thread view, and Analytics.
2. **Dashboard**: High-level stats (Total emails, High priority alerts).
3. **EmailCard**: A UI component that shows the Sender, Subject, Priority Badge (Red for High, Yellow for Med, Green for Low), and Category.
4. **ReplyEditor**: A text area populated with the `reply_draft` generated by the AI, allowing the user to edit it before clicking "Approve & Send".

---

## ⏳ Phase 5: Automation & Notifications

### 1. APScheduler (`app/scheduler/`)
You need the system to fetch emails automatically without user intervention.
1. In `email_checker.py`, initialize a BackgroundScheduler.
2. Add a job that runs every 5 minutes: fetches new emails -> passes to AI Service -> saves to MongoDB.

### 2. Slack Service (`app/services/slack_service.py`)
If the parsed AI JSON has `priority == "HIGH"`, trigger a POST request using the Python `requests` library to your Slack Webhook URL.

### 3. Daily Report Scheduler (`app/scheduler/daily_report.py`)
Create a job scheduled at a specific time (e.g., 5:00 PM). It queries MongoDB for emails received today, counts categories/priorities, sends a summarized prompt to Groq, and emails/slacks the final report to the administrator.

---

## 🚀 Phase 6: Final Integration & Viva Preparation

### 1. Test the Full Workflow
1. Start MongoDB (`mongod` terminal command or via services).
2. Start the Backend (`uvicorn app.main:app --reload` from `backend/`).
3. Start the Frontend (`npm run dev` from `frontend/`).
4. Send an email to your connected Gmail account from a different address (simulate a complaint or an inquiry).
5. Watch the backend logs fetch the email, process it with Groq, and store it.
6. Verify the Slack notification arrives if it's urgent.
7. Open the Next.js dashboard, edit the suggested reply, and click send.

### 2. Documentation for Viva
Keep your `docs/` folder updated:
- **Architecture Diagram**: Draw this on draw.io or lucidchart. It visually explains the data flow from Gmail -> FastAPI -> Groq -> DB -> Next.js.
- **System Design Document**: Highlight that you specifically chose a **100% Free Tier Stack**. This is a major selling point for business viability!
- **Edge Cases Document**: Note what happens if the Groq API goes down, or if the email is purely images.

---

## 💡 Troubleshooting Guide

- **Gmail API Token Expiry**: The `token.json` might expire. Your backend must handle the refresh seamlessly using `google-auth`.
- **CORS Errors**: Next.js (port 3000) communicating with FastAPI (port 8000) will throw CORS errors. Ensure you add `CORSMiddleware` in `fastapi/main.py`.
- **Groq Rate Limits**: Groq's free tier is fast but has rate limits. If processing 50+ emails at once, implement slight delays (e.g., `time.sleep(1)`) between requests.

---

**Good luck with your final year project! You've designed an extremely practical, industry-ready application.**
