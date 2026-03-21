import logging
import ollama
import time

logger = logging.getLogger(__name__)


class OllamaClient:

    def __init__(self):
        logger.info("Initializing OllamaClient")

    def generate(self, model: str, prompt: str):
        logger.info(f"OllamaClient.generate() called - Model: {model}, Prompt length: {len(prompt)}")

        start_time = time.time()
        logger.info("Starting LLM generation...")

        try:
            stream = ollama.chat(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                stream=True
            )
            logger.info("Ollama stream started successfully")
        except Exception as e:
            logger.error(f"Failed to start Ollama chat: {e}")
            raise

        first_token_time = None
        output = ""
        token_count = 0

        for chunk in stream:
            token = chunk["message"]["content"]

            if first_token_time is None:
                first_token_time = time.time()
                ttft = first_token_time - start_time
                logger.info(f"First token received - TTFT: {ttft:.3f}s")

            output += token
            token_count += 1

        end_time = time.time()
        total_time = end_time - start_time

        metrics = {
            "latency": total_time,
            "time_to_first_token": first_token_time - start_time
            if first_token_time else None,
            "tokens_per_second": len(output.split()) / total_time if total_time > 0 else 0
        }

        logger.info(f"Generation complete - Tokens: {token_count}, "
                    f"Total time: {total_time:.3f}s, "
                    f"Tokens/s: {metrics['tokens_per_second']:.2f}")

        return output, metrics