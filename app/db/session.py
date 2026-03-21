import logging
from app.db.database import SessionLocal

logger = logging.getLogger(__name__)


def get_db():
    logger.info("Creating new database session...")
    db = SessionLocal()
    logger.info("Database session created")

    try:
        yield db
    finally:
        logger.info("Closing database session")
        db.close()
        logger.info("Database session closed")