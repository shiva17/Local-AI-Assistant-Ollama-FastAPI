import logging
from sqlalchemy.orm import Session
from app.db.models import Conversation

logger = logging.getLogger(__name__)


def save_conversation(
    db: Session,
    user_query: str,
    assistant_response: str
):
    logger.info("Saving conversation to database...")
    logger.info(f"User query: '{user_query[:50]}...' (truncated)")
    logger.info(f"Response length: {len(assistant_response)} characters")

    conversation = Conversation(
        user_query=user_query,
        assistant_response=assistant_response
    )

    try:
        db.add(conversation)
        logger.info("Conversation added to session")

        db.commit()
        logger.info("Database commit successful")

        db.refresh(conversation)
        logger.info(f"Conversation saved with ID: {conversation.id}")

        return conversation
    except Exception as e:
        logger.error(f"Failed to save conversation: {e}")
        db.rollback()
        logger.info("Database rollback executed")
        raise