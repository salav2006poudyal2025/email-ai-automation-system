# Setup and Run Script for AI Email Automation System

echo "========================================="
echo "Starting AI Email Automation System..."
echo "========================================="

# 1. Check if Python is installed
if (!(Get-Command python -ErrorAction SilentlyContinue)) {
    echo "ERROR: Python is not installed or not in PATH."
    exit
}

# 2. Check if Node.js is installed
if (!(Get-Command npm -ErrorAction SilentlyContinue)) {
    echo "ERROR: Node.js (npm) is not installed or not in PATH."
    exit
}

# 3. Setup Backend
echo "`n[1/3] Setting up Backend..."
cd backend
if (!(Test-Path venv)) {
    echo "Creating virtual environment..."
    python -m venv venv
}
echo "Activating virtual environment and installing requirements..."
& .\venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd ..

# 4. Setup Frontend
echo "`n[2/3] Setting up Frontend..."
cd frontend
if (!(Test-Path node_modules)) {
    echo "Installing frontend dependencies..."
    npm install
}
cd ..

# 5. Start Servers
echo "`n[3/3] Starting Servers..."
echo "Starting FastAPI Backend on port 8000..."
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd backend; & .\venv\Scripts\Activate.ps1; uvicorn app.main:app --reload --port 8000"

echo "Starting Next.js Frontend on port 3000..."
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd frontend; npm run dev"

echo "`n========================================="
echo "All services are starting!"
echo "Backend API: http://localhost:8000/docs"
echo "Frontend UI: http://localhost:3000"
echo "========================================="
