"""Main application entry point for the Logistics Data Management backend.

This module sets up the FastAPI application, configures the database, and includes
the API routers for items and users.  The application is intentionally
minimal so that it can be extended easily.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import items, users
from .database import engine, Base, SessionLocal

# Create database tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Logistics Data Management API",
    description="API for managing logistics items and users.",
    version="0.1.0",
)

# Allow CORS for local development (adjust origins in production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(items.router, prefix="/items", tags=["items"])
app.include_router(users.router, prefix="/users", tags=["users"])

# Dependency to get DB session
from fastapi import Depends

@app.middleware("http")
async def db_session_middleware(request, call_next):
    request.state.db = SessionLocal()
    try:
        response = await call_next(request)
    finally:
        request.state.db.close()
    return response

# Simple health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "ok"}
