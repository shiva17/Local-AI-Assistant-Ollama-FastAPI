import logging
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.assistant.orchestrator import Assistant
from app.storage.conversation_store import save_conversation
from app.db.session import get_db

logger = logging.getLogger(__name__)
router = APIRouter()

logger.info("Initializing Assistant instance...")
assistant = Assistant()
logger.info("Assistant instance created successfully")


@router.post("/chat")
def chat(query: str, db: Session = Depends(get_db)):
    logger.info(f"Received chat request - Query: '{query[:50]}...' (truncated)")

    logger.info("Calling assistant.chat()...")
    result = assistant.chat(query)
    logger.info("Assistant processing complete")

    logger.info("Saving conversation to database...")
    save_conversation(
        db,
        user_query=query,
        assistant_response=str(result)
    )
    logger.info("Conversation saved successfully")

    logger.info("Returning response to client")
    return result