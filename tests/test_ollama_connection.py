
import getpass
import time
from pathlib import Path

import httpx


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

OLLAMA_URL = "https://confront-ecosphere-predict.ngrok-free.dev"
OLLAMA_USERNAME = "ollamauser"

# Password will still be requested securely at runtime.
PROMPT_FILE = Path(__file__).with_name("prompt.txt")

HEADERS = {
    "ngrok-skip-browser-warning": "true"
}


# --------------------------------------------------
# LOAD PROMPT
# --------------------------------------------------

def load_prompt():
    if not PROMPT_FILE.exists():
        raise FileNotFoundError(
            f"Prompt file not found: {PROMPT_FILE}"
        )

    prompt = PROMPT_FILE.read_text(encoding="utf-8").strip()

    if not prompt:
        raise ValueError("prompt.txt is empty.")

    return prompt


# --------------------------------------------------
# MAIN TEST
# --------------------------------------------------

def main():

    print("\n====================================")
    print("       OLLAMA CONNECTION TEST")
    print("====================================")

    password = getpass.getpass("Enter Ollama password: ")

    auth = httpx.BasicAuth(
        OLLAMA_USERNAME,
        password
    )

    try:
        with httpx.Client(
            auth=auth,
            headers=HEADERS,
            timeout=300.0
        ) as client:

            # --------------------------------------
            # TEST 1: CONNECTION
            # --------------------------------------

            print("\n[TEST 1] Checking Ollama connection...")

            response = client.get(
                f"{OLLAMA_URL}/api/tags"
            )
            response.raise_for_status()

            print("SUCCESS: API reachable and authenticated.")

            # --------------------------------------
            # TEST 2: AVAILABLE MODELS
            # --------------------------------------

            print("\n[TEST 2] Available Ollama models:")

            models = response.json().get("models", [])

            if not models:
                print("No models found.")
                return

            for index, model in enumerate(models, start=1):
                print(f"{index}. {model['name']}")

            # --------------------------------------
            # TEST 3: MODEL SELECTION
            # --------------------------------------

            while True:
                try:
                    choice = int(
                        input("\nSelect model number: ")
                    )

                    if 1 <= choice <= len(models):
                        break

                    print("Invalid selection. Try again.")

                except ValueError:
                    print("Please enter a valid number.")

            selected_model = models[choice - 1]["name"]

            print(f"\nSelected model: {selected_model}")

            # --------------------------------------
            # TEST 4: LOAD PROMPT FROM FILE
            # --------------------------------------

            print("\n[TEST 3] Loading prompt.txt...")

            prompt = load_prompt()

            print("Prompt loaded successfully.")
            print(f"Prompt length: {len(prompt)} characters")

            # --------------------------------------
            # TEST 5: GENERATE RESPONSE
            # --------------------------------------

            print("\n[TEST 4] Sending prompt to Ollama...")
            print("Please wait...\n")

            start_time = time.time()

            response = client.post(
                f"{OLLAMA_URL}/api/chat",
                json={
                    "model": selected_model,
                    "messages": [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    "stream": False
                }
            )

            response.raise_for_status()

            result = response.json()

            total_time = time.time() - start_time

            # --------------------------------------
            # DISPLAY RESPONSE
            # --------------------------------------

            print("\n====================================")
            print("             MODEL RESPONSE")
            print("====================================\n")

            print(result.get("message", {}).get("content", ""))

            # --------------------------------------
            # PERFORMANCE METRICS
            # --------------------------------------

            prompt_tokens = result.get("prompt_eval_count", 0)
            generated_tokens = result.get("eval_count", 0)

            eval_duration = result.get("eval_duration", 0)

            tokens_per_second = 0

            if eval_duration > 0:
                tokens_per_second = (
                    generated_tokens / (eval_duration / 1_000_000_000)
                )

            print("\n====================================")
            print("          PERFORMANCE METRICS")
            print("====================================")

            print(f"Model              : {selected_model}")
            print(f"Total response time: {total_time:.2f} seconds")
            print(f"Prompt tokens      : {prompt_tokens}")
            print(f"Generated tokens   : {generated_tokens}")
            print(f"Generation speed   : {tokens_per_second:.2f} tokens/sec")

    except FileNotFoundError as error:
        print(f"\nFILE ERROR: {error}")

    except httpx.HTTPStatusError as error:
        print(f"\nHTTP ERROR: {error.response.status_code}")
        print(error.response.text[:1000])

    except httpx.RequestError as error:
        print(f"\nCONNECTION ERROR: {error}")

    except ValueError as error:
        print(f"\nINPUT ERROR: {error}")

    except Exception as error:
        print(f"\nUNEXPECTED ERROR: {error}")


if __name__ == "__main__":
    main()
