# CareStack AI

Building an open-source healthcare AI agent platform in 90 days, in public.

## Day 1: first local LLM

Called local open-source models from Python via Ollama. No API, no subscription.

Benchmark on an i5-8250U laptop, 8GB RAM, CPU only:

| Model | Tokens/sec |
|---|---|
| tinyllama | 10.9 |
| qwen2.5:1.5b | 6.8 |
| phi3 | 2.9 |

Run it: `python day01_hello_llm.py` (needs Ollama running and the models pulled).