
import os

from dotenv import load_dotenv

from app.llm.gemini import GeminiLLM
from app.llm.ollama import OllamaLLM

load_dotenv()


def get_llm():

    provider = os.getenv(
        "LLM_PROVIDER",
        "gemini"
    ).lower()

    if provider == "gemini":

        return GeminiLLM(
            api_key=os.getenv("GEMINI_API_KEY", ""),
            model=os.getenv(
                "GEMINI_MODEL",
                "gemini-3.5-flash-lite"
            )
        )

    elif provider == "ollama":

        return OllamaLLM(
            base_url=os.getenv("OLLAMA_BASE_URL", ""),
            model=os.getenv(
                "OLLAMA_MODEL",
                "llama3.2:3b"
            ),
            username=os.getenv("OLLAMA_USERNAME", ""),
            password=os.getenv("OLLAMA_PASSWORD", ""),
            timeout=float(
                os.getenv("OLLAMA_TIMEOUT", "180")
            )
        )

    else:
        raise ValueError(
            f"Unsupported LLM provider: {provider}"
        )
