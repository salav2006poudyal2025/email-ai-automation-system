# AI Email Sorting + Smart Reply Assistant - Implementation Plan

This document outlines the detailed steps to build the full-stack AI Email Assistant project from scratch.

## User Review Required

> [!IMPORTANT]
> Since this project relies on external APIs (Gmail, Groq, Slack), you will need to manually obtain API keys and authenticate via a browser window at least once. I will scaffold the code to use these keys from environment variables.
>
> You will also need to have **MongoDB Community Server** installed and running locally for the database to connect successfully. I will set up the code to assume it's running on the default local port. 

## Proposed Changes

### 1. Project Scaffolding
- **Initialize** the root directory structure as outlined in the initial design.
- **Create** the folder hierarchy for the backend, frontend, prompts, and scripts.

### 2. Backend Implementation (FastAPI)
- **`backend/requirements.txt`**: Add dependencies (`fastapi`, `uvicorn`, `pymongo`, `groq`, `google-auth`, `apscheduler`, etc.)
- **`backend/.env.example`**: Create a template for your environment variables.
- **`backend/app/main.py`**: FastAPI entry point, background scheduler initialization, and CORS configuration.
- **`backend/app/core/database.py`**: MongoDB connection and collection utilities.
- **`backend/app/models/schemas.py`**: Pydantic models for request/response validation.
- **`backend/app/services/ai_service.py`**: Integration with the Groq API (LLaMA 3) for email analysis, utilizing the master prompt.
- **`backend/app/services/gmail_service.py`**: Wrapper for the Gmail API using OAuth credentials.
- **`backend/app/services/slack_service.py`**: Webhook POST logic for urgent alerts.
- **`backend/app/api/`**: REST endpoints (`routes_email.py`, `routes_ai.py`, `routes_dashboard.py`) for the frontend to consume.
- **`backend/app/scheduler/email_checker.py`**: APScheduler job for background email polling.
- **`prompts/master_prompt.txt`**: The core AI instructions for generating structured JSON responses.

### 3. Frontend Implementation (Next.js)
- **`frontend/`**: Generate a new Next.js application (using Pages router for simplicity) configured with Tailwind CSS.
- **`frontend/services/api.js`**: Axios utility to manage API calls to the backend running on port 8000.
- **`frontend/components/`**: Create reusable UI components (`Navbar.js`, `EmailCard.js`, `ReplyEditor.js`, `StatsCard.js`).
- **`frontend/pages/`**: Create the main views:
    - `index.js` (Landing / Inbox view)
    - `dashboard.js` (Analytics view)
    - `thread.js` (Conversation view)

### 4. Scripts & Documentation
- **`scripts/setup_and_run.ps1`**: A handy PowerShell script to install dependencies and start both the backend and frontend servers.
- **`docs/system_design.md`**: Basic architecture documentation for your project viva.

## Verification Plan

### Manual Verification
1. I will write and run the code to scaffold the directories and generate all the files.
2. I will attempt to run the Next.js setup commands via the terminal to initialize the frontend properly.
3. You will need to review the `.env.example` file, create your own `.env` file, and populate it with your actual Groq API key, Slack webhook URL, and Gmail credentials.
4. You will verify that the dashboard loads locally at `http://localhost:3000` and the API serves at `http://localhost:8000`.
