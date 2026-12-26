
# ==========================================
# KRIKBUZZ LIVE - MAIN BACKEND APPLICATION
# ==========================================

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# ==========================================
# DATABASE IMPORTS
# ==========================================

from .database import Base, engine

from . import models

# ==========================================
# ROUTER IMPORTS
# ==========================================

from . import auth
from . import chat
from . import leaderboard
from . import predictions
from . import matches
from . import player_stats
from . import commentary
from . import notifications

# ==========================================
# ADMIN SETUP IMPORT
# ==========================================

from .admin_setup import create_admin


# ==========================================
# APPLICATION LIFESPAN
# ==========================================

@asynccontextmanager
async def lifespan(app: FastAPI):

    print("================================")
    print("KRIKBUZZ LIVE STARTING...")
    print("================================")

    # Step 1: Create tables if they do not exist
    Base.metadata.create_all(bind=engine)

    print("Database Connected Successfully")

    # Step 2: Create or configure admin account
    create_admin()

    print("Admin Setup Completed")

    print("================================")
    print("KRIKBUZZ LIVE BACKEND STARTED")
    print("================================")

    yield

    print("================================")
    print("KRIKBUZZ LIVE BACKEND STOPPED")
    print("================================")


# ==========================================
# FASTAPI APPLICATION
# ==========================================

app = FastAPI(

    title="Krikbuzz Live",

    description="AI-Powered Real-Time Cricket Match Centre",

    version="1.0.0",

    lifespan=lifespan

)


# ==========================================
# CORS CONFIGURATION
# ==========================================

# ==========================================
# CORS CONFIGURATION
# ==========================================

# ==========================================
# CORS CONFIGURATION
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[],
    allow_origin_regex=r"https?://(localhost|127\.0\.0\.1)(:\d+)?",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# REGISTER API ROUTERS
# ==========================================

app.include_router(auth.router)

app.include_router(chat.router)

app.include_router(leaderboard.router)

app.include_router(predictions.router)

app.include_router(matches.router)

app.include_router(player_stats.router)

app.include_router(commentary.router)

app.include_router(notifications.router)


# ==========================================
# HOME API
# ==========================================

@app.get("/")
def home():

    return {

        "project": "Krikbuzz Live",

        "message": "Welcome to Krikbuzz Live",

        "description": "AI-Powered Real-Time Cricket Match Centre",

        "status": "running",

        "version": "1.0.0"

    }


# ==========================================
# HEALTH CHECK API
# ==========================================

@app.get("/api/health")
def health():

    return {

        "status": "ok",

        "application": "Krikbuzz Live",

        "database": "connected"

    }


# ==========================================
# SERVER STATUS API
# ==========================================

@app.get("/api/status")
def server_status():

    return {

        "server": "online",

        "backend": "FastAPI",

        "project": "Krikbuzz Live",

        "status": "success"

    }


# ==========================================
# API INFORMATION
# ==========================================

@app.get("/api")
def api_info():

    return {

        "message": "Krikbuzz Live API",

        "available_features": [

            "User Authentication",

            "Admin Authentication",

            "Live Cricket Scores",

            "AI Cricket Predictions",

            "AI Chatbot",

            "Leaderboard",

            "Real-Time Updates"

        ]

    }


# ==========================================
# END OF MAIN APPLICATION
# ==========================================
