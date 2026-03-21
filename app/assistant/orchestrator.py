import logging
from app.llm.ollama_client import OllamaClient
from app.assistant.prompt_builder import build_prompt
from app.assistant.retry_logic import retry_with_validation

logger = logging.getLogger(__name__)


class Assistant:

    def __init__(self, model="llama3"):
        logger.info(f"Initializing Assistant with model: {model}")
        self.model = model
        self.client = OllamaClient()
        logger.info("Assistant initialization complete")

    def chat(self, query):
        logger.info(f"Processing chat query: '{query[:50]}...' (truncated)")

        logger.info("Building prompt...")
        prompt = build_prompt(query)
        logger.info("Prompt built successfully")

        logger.info("Starting retry_with_validation...")
        response, metrics = retry_with_validation(
            self.client,
            self.model,
            prompt
        )
        logger.info("Retry with validation complete")

        logger.info(f"Metrics - Latency: {metrics['latency']:.3f}s, "
                    f"TTFT: {metrics.get('time_to_first_token', 'N/A')}, "
                    f"Tokens/s: {metrics['tokens_per_second']:.2f}")

        return {
            "response": response.dict(),
            "metrics": metrics
        }