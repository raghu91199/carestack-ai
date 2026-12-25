# CareStack AI

Building an open-source healthcare AI agent platform in 90 days, in public.

Everything runs locally with open-source models through Ollama: no API keys, no subscriptions, and no data leaving the machine.

## Progress

| Day | What I built | File |
|---|---|---|
| 1 | Benchmarked local LLMs from Python | `day01_hello_llm.py` |
| 2 | CLI chatbot with conversation memory | `day02_chatbot.py` |
| 3 | Tokenizer playground: how text is split, and why it matters | `day03_tokenizer_playground.py` |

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

## Day 3: tokenization

Splits sample texts into tokens with `tiktoken` and compares the result with the token count Ollama reports for `qwen2.5:1.5b`.

The models never see words or letters, only token IDs. Cost, speed and context limits are all counted in tokens.

Findings from my run:

| Text | Characters | Tokens | Chars/token |
|---|---|---|---|
| [Hindi sentence: "मरीज को तेज बुखार है।"] | 21 | 23 | 0.9 |
| [English: "The patient was given paracetamol for a mild headache."] | 54 | 13 | 4.9 |
| [Drug names: "Prescribe amoxicillin 500mg TDS and omeprazole 20mg OD."] | 55 | 20 | 2.8 |
| [jargon: "Patient presents with dyspnoea, tachycardia and suspected pneumothorax."] | 71 | 20 | 3.5 |

- Common English words stay as single tokens. Drug names and clinical jargon are split into many small pieces.
- The Hindi sentence produced more tokens than characters, so the same message costs more and takes up more of the context window.
- tiktoken and Ollama's own count matched for some texts but not all. Different models use different tokenizers, so count with the tokenizer of the model you will actually use.
- `qwen2.5:1.5b` supports a 32,768-token context, but Ollama may run it with a smaller window. Mine shows [fill in from `ollama ps`].

## Setup

1. Install [Ollama](https://ollama.com) and pull a model: `ollama pull qwen2.5:1.5b`
2. Create a virtual environment and install dependencies:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install requests tiktoken
   ```
3. Run any day's script, for example: `python day03_tokenizer_playground.py`

## Disclaimer

This is a learning project. It is not a medical device and must not be used for clinical decisions.