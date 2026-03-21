import logging
from fastapi import FastAPI

# Import models BEFORE creating tables
from app.db import models
from app.api.chat import router as chat_router
from app.db.database import Base, engine

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

logger.info("Initializing database tables...")
Base.metadata.create_all(bind=engine)
logger.info("Database tables initialized successfully")

app = FastAPI(
    title="Local AI Assistant",
    description="Privacy-first local LLM assistant"
)

logger.info("Including chat router...")
app.include_router(chat_router)
logger.info("Application startup complete")