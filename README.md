# Local AI Assistant with Small LLMs (Ollama + FastAPI + Structured JSON)
An end-to-end local AI assistant running open-source LLMs via Ollama with a FastAPI interface. Benchmarks multiple models (Llama3, Mistral, Phi) using metrics like latency, tokens/sec, and time-to-first-token. Includes Pydantic-validated structured outputs, retry logic, and a model evaluation framework.

This project demonstrates how to build a production-style local LLM
system with structured outputs, automatic retry logic, performance
benchmarking, and a FastAPI interface.

The assistant compares multiple models such as Llama3, Mistral, and Phi
using metrics like latency, tokens per second, and time-to-first-token.

------------------------------------------------------------------------

## Features

• Runs fully locally (no external API calls)\
• Supports multiple LLMs via Ollama\
• Structured JSON outputs enforced using Pydantic\
• Automatic retry and reprompt logic when schema validation fails\
• FastAPI API for interacting with the assistant\
• Conversation history storage\
• Benchmark framework for comparing models\
• Measures latency, tokens/sec, and time-to-first-token

------------------------------------------------------------------------

## System Architecture

Client\
│\
▼\
FastAPI API\
│\
▼\
Assistant Orchestrator\
│\
├── Prompt Builder\
├── Retry / Reprompt Logic\
└── Schema Validation (Pydantic)\
│\
▼\
Ollama Client\
│\
▼\
Local LLM Models\
(Llama3 / Mistral / Phi)

------------------------------------------------------------------------

## Tech Stack

Language\
- Python

LLM Runtime\
- Ollama

API\
- FastAPI

Validation\
- Pydantic

Evaluation\
- Python benchmarking scripts

------------------------------------------------------------------------

## Repository Structure

local-ai-assistant/

app/ - main.py - api/chat.py - assistant/orchestrator.py -
assistant/prompt_builder.py - assistant/retry_logic.py -
llm/ollama_client.py - llm/model_registry.py -
schemas/response_schema.py - storage/conversation_store.py -
evaluation/benchmark_runner.py - evaluation/benchmark_prompts.json

scripts/ - run_benchmark.py

requirements.txt README.md

------------------------------------------------------------------------

## Installation

### 1. Clone the repository

git clone https://github.com/yourusername/local-ai-assistant.git\
cd local-ai-assistant

### 2. Install dependencies

pip install -r requirements.txt

### 3. Install Ollama

https://ollama.ai

### 4. Pull models

ollama pull llama3\
ollama pull mistral\
ollama pull phi

------------------------------------------------------------------------

## Running the API

uvicorn app.main:app --reload

Open API docs:

http://localhost:8000/docs

------------------------------------------------------------------------

## Example API Response

{ "response": { "answer": "Paris", "confidence": 0.93, "reasoning":
"Paris is the capital city of France." }, "metrics": { "latency": 2.1,
"time_to_first_token": 0.35, "tokens_per_second": 28.4 } }

------------------------------------------------------------------------

## Benchmarking Models

Run benchmark:

python scripts/run_benchmark.py

Metrics collected:

• Latency\
• Tokens per second\
• Time to first token\
• Output quality (manual evaluation)

------------------------------------------------------------------------

## Future Improvements

• Streaming responses\
• RAG integration\
• Vector database support\
• Model fallback strategies\
• Quantized GGUF models\
• Observability and tracing\
• Docker deployment

------------------------------------------------------------------------

## License

MIT License
