
import httpx

from app.llm.base import BaseLLM


class OllamaLLM(BaseLLM):

    def __init__(
        self,
        base_url: str,
        model: str,
        username: str,
        password: str,
        timeout: float = 180.0
    ):
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout

        if not username or not password:
            raise ValueError(
                "Ollama username and password are required"
            )

        self.auth = httpx.BasicAuth(username, password)

        self.headers = {
            "ngrok-skip-browser-warning": "true"
        }

    def generate(
        self,
        prompt: str,
        system_instruction: str,
        temperature: float = 0.2
    ) -> str:

        if not prompt.strip():
            raise ValueError("Prompt cannot be empty")

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": system_instruction
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False,
            "options": {
                "temperature": temperature
            }
        }

        response = httpx.post(
            f"{self.base_url}/api/chat",
            json=payload,
            auth=self.auth,
            headers=self.headers,
            timeout=self.timeout
        )

        response.raise_for_status()

        result = response.json()

        content = result.get("message", {}).get("content")

        if not content:
            raise RuntimeError(
                "Ollama returned an empty response"
            )

        return content
