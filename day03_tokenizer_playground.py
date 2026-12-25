import requests
import tiktoken

enc = tiktoken.get_encoding("cl100k_base")  # GPT-4-style tokenizer, used here for illustration

TEXTS = {
    "plain English": "The patient was given paracetamol for a mild headache.",
    "medical jargon": "Patient presents with dyspnoea, tachycardia and suspected pneumothorax.",
    "drug names": "Prescribe amoxicillin 500mg TDS and omeprazole 20mg OD.",
    "numbers": "BP 142/91, HR 108, SpO2 94%, temp 38.6C.",
    "Hindi": "मरीज को तेज बुखार है।",
    "code": "def ask(prompt): return requests.post(url)",
}


def split_tokens(text):
    ids = enc.encode(text)
    pieces = [enc.decode_single_token_bytes(t).decode("utf-8", errors="replace") for t in ids]
    return ids, pieces


def ollama_prompt_tokens(model, text):
    """Ask Ollama how many tokens its own tokenizer made of the prompt."""
    r = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": model, "prompt": text, "raw": True, "stream": False,
              "options": {"num_predict": 1}},
        timeout=300,
    )
    r.raise_for_status()
    return r.json().get("prompt_eval_count")


if __name__ == "__main__":
    MODEL = "qwen2.5:1.5b"
    for label, text in TEXTS.items():
        ids, pieces = split_tokens(text)
        print(f"\n== {label} ==")
        print(f"text:   {text}")
        print(f"chars: {len(text)} | tiktoken tokens: {len(ids)} | chars/token: {len(text) / len(ids):.1f}")
        print(f"pieces: {pieces}")
        print(f"ollama ({MODEL}) counted: {ollama_prompt_tokens(MODEL, text)} tokens")
