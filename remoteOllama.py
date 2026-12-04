
import requests
import json
import time
import sys
from requests.auth import HTTPBasicAuth

OLLAMA_URL = "https://confront-ecosphere-predict.ngrok-free.dev"

USERNAME = "ollamauser"
PASSWORD = "MyStrongPassword@2026"

payload = {
    "model": "llama3.2:3b",
    "messages": [
        {
            "role": "user",
            "content": "what is fastapi"
        }
    ],
    "stream": True
}
print("Question:", payload["messages"][0]["content"])
print("\nConnecting to Kaggle Ollama...")
print("Model: llama3.2:3b")
print("Waiting for response...\n")

start_time = time.time()
first_token_time = None
total_tokens = 0

try:
    with requests.post(
        f"{OLLAMA_URL}/api/chat",
        auth=HTTPBasicAuth(USERNAME, PASSWORD),
        json=payload,
        stream=True,
        timeout=(30, 300)
    ) as response:

        response.raise_for_status()

        print("Connected! Generating response:\n")
        print("-" * 60)

        for line in response.iter_lines():

            if not line:
                continue

            data = json.loads(line)

            if data.get("message", {}).get("content"):
                content = data["message"]["content"]

                if first_token_time is None:
                    first_token_time = time.time()
                    print(
                        f"\nFirst response received in "
                        f"{first_token_time - start_time:.2f}s\n"
                    )

                print(content, end="", flush=True)
                total_tokens += 1

            if data.get("done"):
                stats = data
                break

        elapsed = time.time() - start_time

        print("\n\n" + "-" * 60)
        print("GENERATION COMPLETE")
        print("-" * 60)

        print(f"Elapsed time: {elapsed:.2f} seconds")
        print(f"Response chunks: {total_tokens}")

        if stats.get("eval_count"):
            print(f"Generated tokens: {stats['eval_count']}")

        if stats.get("eval_duration"):
            speed = (
                stats["eval_count"] /
                (stats["eval_duration"] / 1_000_000_000)
            )
            print(f"Generation speed: {speed:.2f} tokens/sec")

        if stats.get("total_duration"):
            print(
                "Ollama processing time: "
                f"{stats['total_duration'] / 1_000_000_000:.2f}s"
            )

except requests.exceptions.Timeout:
    print("\nRequest timed out.")

except requests.exceptions.RequestException as e:
    print("\nConnection error:", e)

except Exception as e:
    print("\nUnexpected error:", e)
