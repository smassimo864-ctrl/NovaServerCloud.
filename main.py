
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="NovaServerCloud",
    description="Piattaforma cloud per software, file, news e community",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "success": True,
        "project": "NovaServerCloud",
        "message": "Il server NovaServerCloud è online!"
    }

@app.get("/api/status")
def status():
    return {
        "server": "online",
        "database": "non ancora collegato",
        "version": "1.0.0"
    }

@app.get("/api/public")
def public_data():
    return {
        "news": [],
        "software": [],
        "categories": [],
        "events": []
    }
