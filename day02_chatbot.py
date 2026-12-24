import json
import requests

OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:1.5b"
SYSTEM_PROMPT = (
    "You are CareStack, an assistant for UK healthcare staff. "
    "Answer briefly and clearly. If you are unsure, say so. "
    "You do not replace clinical judgement."
)


def chat_stream(messages):
    """Send the full history, print the reply as it streams, return the reply and final stats."""
    response = requests.post(
        OLLAMA_CHAT_URL,
        json={"model": MODEL, "messages": messages, "stream": True},
        stream=True,
        timeout=600,
    )
    response.raise_for_status()

    reply = ""
    stats = {}
    for line in response.iter_lines():
        if not line:
            continue
        chunk = json.loads(line)
        piece = chunk.get("message", {}).get("content", "")
        print(piece, end="", flush=True)
        reply += piece
        if chunk.get("done"):
            stats = chunk
    print()
    return reply, stats


def main():
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    print(f"CareStack chat ({MODEL}). Commands: /reset  /history  /bye\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input == "/bye":
            break
        if user_input == "/reset":
            messages = [{"role": "system", "content": SYSTEM_PROMPT}]
            print("[memory cleared]\n")
            continue
        if user_input == "/history":
            for m in messages:
                print(f"  [{m['role']}] {m['content'][:80]}")
            print()
            continue

        messages.append({"role": "user", "content": user_input})
        print("Bot: ", end="", flush=True)
        reply, stats = chat_stream(messages)
        messages.append({"role": "assistant", "content": reply})

        tokens = stats.get("eval_count", 0)
        seconds = stats.get("eval_duration", 1) / 1e9
        print(f"  [{len(messages)} messages in memory | {tokens / seconds:.1f} tokens/sec]\n")


if __name__ == "__main__":
    main()
