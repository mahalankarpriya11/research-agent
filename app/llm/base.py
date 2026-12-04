
from abc import ABC, abstractmethod


class BaseLLM(ABC):

    @abstractmethod
    def generate(
        self,
        prompt: str,
        system_instruction: str,
        temperature: float = 0.2
    ) -> str:
        pass
