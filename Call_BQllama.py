import requests

# -----------------------------
# CONFIGURE THESE
# -----------------------------
WEBHOOK_URL = "webhook_url"  # replace with your actual webhook URL
API_KEY = "your-secret-key"  # must match what N8N checks for

MODEL = "llama3.1:8B"
PROMPT = "Write a short paragraph about quantum physics in simple terms."
# -----------------------------


def call_ollama_through_n8n(model: str, prompt: str) -> str:
    headers = {
        "x-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "prompt": prompt
    }

    try:
        response = requests.post(WEBHOOK_URL, json=payload, headers=headers, timeout=120)
        response.raise_for_status()
        data = response.json()
        print(data)

        # Expecting structure: { "model": "...", "reply": "..." }
        return data.get("reply", "(No reply field returned.)")

    except Exception as e:
        return f"Error: {e}"


if __name__ == "__main__":
    print(f"Sending prompt to N8N webhook: \"{PROMPT}\"")
    result = call_ollama_through_n8n(MODEL, PROMPT)
    print("\nOllama Response:\n")
    print(result)
