
from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Business, Product
from app.routes.business import router as business_router


# Create database tables
Base.metadata.create_all(bind=engine)


# Initialise FastAPI application
app = FastAPI(
    title="Naija SME Manager",
    description="A business management platform for Nigerian SMEs.",
    version="0.3.0",
)


# Register business routes
app.include_router(business_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Naija SME Manager!",
        "status": "running",
        "version": "0.3.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/health/database")
def database_health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {
        "status": "connected",
        "database": "SQLite"
    }
