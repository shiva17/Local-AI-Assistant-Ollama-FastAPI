import logging

logger = logging.getLogger(__name__)


def build_prompt(user_query: str):
    logger.info(f"Building prompt for query: '{user_query[:50]}...' (truncated)")

    system_prompt = """
You are a helpful assistant.

Respond ONLY in JSON format:

{
 "answer": string,
 "confidence": float,
 "reasoning": string
}
"""

    full_prompt = f"{system_prompt}\nUser question: {user_query}"
    logger.info(f"Prompt built - Length: {len(full_prompt)} characters")

    return full_prompt