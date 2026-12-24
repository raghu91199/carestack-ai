# CareStack AI

Building an open-source healthcare AI agent platform in 90 days, in public.

Everything runs locally with open-source models through Ollama: no API keys, no subscriptions, and no data leaving the machine.

## Progress

| Day | What I built | File |
|---|---|---|
| 1 | Benchmarked local LLMs from Python | `day01_hello_llm.py` |
| 2 | CLI chatbot with conversation memory | `day02_chatbot.py` |

## Day 1: first local LLM

Called three local models from Python via Ollama's REST API.

Benchmark on an i5-8250U laptop, 8GB RAM, CPU only:

| Model | Tokens/sec |
|---|---|
| tinyllama (1.1B) | 10.9 |
| qwen2.5:1.5b | 6.8 |
| phi3 (3.8B) | 2.9 |

## Day 2: chatbot with memory

A terminal chatbot using Ollama's `/api/chat` endpoint with streaming.

Key idea: the LLM has no memory. The script keeps the conversation in a Python list and resends all of it on every turn. That is the only reason the bot "remembers".

Commands: `/history` shows exactly what is sent to the model, `/reset` clears memory, `/bye` exits.

## Setup

1. Install [Ollama](https://ollama.com) and pull a model: `ollama pull qwen2.5:1.5b`
2. Create a virtual environment and install dependencies:
python -m venv venv
venv\Scripts\activate
pip install requests
3. Run: `python day02_chatbot.py`

## Disclaimer

This is a learning project. It is not a medical device and must not be used for clinical decisions.