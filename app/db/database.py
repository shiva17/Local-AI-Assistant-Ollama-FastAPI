import logging
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

logger.info("Loading environment variables...")
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    logger.error("DATABASE_URL not found in environment variables")
    raise ValueError("DATABASE_URL must be set")

logger.info("Creating database engine...")
engine = create_engine(DATABASE_URL)
logger.info("Database engine created successfully")

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
logger.info("SessionLocal configured")

Base = declarative_base()
logger.info("Declarative base initialized")