# AI Email Automation System Walkthrough

I have successfully scaffolded and implemented the entire source code for your final year project based on the requirements!

## What was built

### 1. Project Infrastructure
- Created the main directory structure including `backend`, `frontend`, `prompts`, `docs`, and `scripts`.
- Wrote a convenient startup script `setup_and_run.ps1` to automatically install dependencies and launch both servers.

### 2. Backend (FastAPI + MongoDB)
- **`app/main.py`**: The main entry point configuring CORS and starting the background scheduler.
- **`app/core/database.py`**: Connects to your local MongoDB instance.
- **`app/services/gmail_service.py`**: Implements OAuth fetching and decoding of emails from the Gmail API.
- **`app/services/ai_service.py`**: Connects to the **Groq API** (LLaMA 3) injecting your custom prompt to categorize emails, analyze sentiment, detect priority, and draft replies.
- **`app/services/slack_service.py`**: Automatically triggers HTTP requests to your Slack Webhook URL when an email is flagged as `HIGH` priority.
- **`app/api/`**: REST endpoints mapped out for the Next.js frontend to grab inbox data and dashboard analytics.

### 3. Frontend (Next.js + Tailwind)
- Initialized a modern Next.js project with Tailwind CSS styling to ensure the interface looks premium and professional.
- **`services/api.js`**: Built Axios utilities to seamlessly communicate with the FastAPI backend.
- **`pages/index.js` (Priority Inbox)**: Displays incoming emails.
- **`components/EmailCard.js`**: A dynamic UI card showing the sender, subject, AI-generated summary, priority badge, and sentiment.
- **`components/ReplyEditor.js`**: A human-in-the-loop component. It presents the AI's drafted reply, allowing you to edit it manually before clicking "Approve & Send".
- **`pages/dashboard.js`**: An analytics page displaying total emails processed, pending tasks, and urgent alerts.

### 4. AI Prompting & Documentation
- **`master_prompt.txt`**: The core instructions for the LLaMA 3 model to strictly output structured JSON.
- **`system_design.md`**: Architecture documentation explaining the data flow, perfect for your project viva.

## How to test the system

1. **Prerequisites**: Make sure you have MongoDB Community Server installed and running locally on port `27017`.
2. **API Keys**:
   - Go to `backend/.env.example` and rename it to `.env`.
   - Paste your `GROQ_API_KEY` and `SLACK_WEBHOOK_URL`.
3. **Gmail Credentials**: 
   - Ensure you download `credentials.json` from the Google Cloud Console and place it in the `backend/` directory. The first time the backend runs, it will open your browser to log into Google and generate a `token.json` file.
4. **Run the Script**:
   - Open PowerShell as Administrator (or ensure script execution is allowed).
   - Navigate to the project folder and run:
   ```powershell
   .\scripts\setup_and_run.ps1
   ```

This will activate both the frontend at `http://localhost:3000` and the backend at `http://localhost:8000`. You can now access your customized Priority Inbox!
