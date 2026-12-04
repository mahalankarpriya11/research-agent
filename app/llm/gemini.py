
from google import genai
from google.genai import types

from app.llm.base import BaseLLM


class GeminiLLM(BaseLLM):

    def __init__(self, api_key: str, model: str):
        if not api_key:
            raise ValueError("Gemini API key is missing")

        self.client = genai.Client(api_key=api_key)
        self.model = model

    def generate(
        self,
        prompt: str,
        system_instruction: str,
        temperature: float = 0.2
    ) -> str:

        if not prompt.strip():
            raise ValueError("Prompt cannot be empty")

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=temperature
            )
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response")

        return response.text
