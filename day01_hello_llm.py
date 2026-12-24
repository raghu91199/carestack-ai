import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODELS = ["tinyllama", "qwen2.5:1.5b", "phi3"]
PROMPT = "In 3 sentences, explain what a clinical guideline is and why nurses use them."


def ask(model: str, prompt: str) -> dict:
    response = requests.post(
        OLLAMA_URL,
        json={"model": model, "prompt": prompt, "stream": False},
        timeout=600,
    )
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    for model in MODELS:
        print(f"\n===== {model} =====")
        result = ask(model, PROMPT)
        print(result["response"])
        tokens = result["eval_count"]
        seconds = result["eval_duration"] / 1e9
        print(f"\nSpeed: {tokens / seconds:.1f} tokens/sec")
