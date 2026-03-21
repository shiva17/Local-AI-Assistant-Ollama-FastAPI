import json
import logging
from pydantic import ValidationError
from app.schemas.response_schema import AssistantResponse

logger = logging.getLogger(__name__)


def validate_response(text: str):
    logger.info(f"Validating response - Length: {len(text)} characters")

    try:
        data = json.loads(text)
        logger.info("JSON parsing successful")

        validated = AssistantResponse(**data)
        logger.info("Pydantic validation successful")
        return validated

    except json.JSONDecodeError as e:
        logger.warning(f"JSON decode error: {e}")
        return None
    except ValidationError as e:
        logger.warning(f"Pydantic validation error: {e}")
        return None

def retry_with_validation(llm_client, model, prompt, retries=3):
    logger.info(f"Starting retry_with_validation - Max retries: {retries}")

    for attempt in range(retries):
        logger.info(f"Attempt {attempt + 1}/{retries}")

        logger.info(f"Calling LLM client.generate() with model: {model}")
        output, metrics = llm_client.generate(model, prompt)
        logger.info(f"LLM generation complete - Output length: {len(output)} characters")

        validated = validate_response(output)

        if validated:
            logger.info(f"Validation successful on attempt {attempt + 1}")
            return validated, metrics

        logger.warning(f"Validation failed on attempt {attempt + 1}, retrying...")
        prompt += "\nReturn ONLY valid JSON."

    logger.error(f"All {retries} attempts failed validation")
    raise ValueError("Model failed JSON validation")