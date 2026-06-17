from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import routes_email, routes_dashboard
from app.scheduler.email_checker import start_scheduler
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Start background tasks
    start_scheduler()
    yield
    # Shutdown logic if any

app = FastAPI(title="AI Email Automation API", lifespan=lifespan)

# Setup CORS for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes_email.router, prefix="/api/emails", tags=["Emails"])
app.include_router(routes_dashboard.router, prefix="/api/dashboard", tags=["Dashboard"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the AI Email Automation API"}
