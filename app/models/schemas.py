from typing import Literal
from pydantic import BaseModel, Field, field_validator


class ResearchRequest(BaseModel):
    topic: str = Field(
        min_length=5,
        max_length=500,
        description="Business research question"
    )
    industry: str = Field(
        min_length=2,
        max_length=100
    )
    geography: str = Field(
        min_length=2,
        max_length=100
    )
    research_depth: Literal[
        "quick",
        "standard",
        "comprehensive"
    ] = "standard"

    @field_validator("topic", "industry", "geography", mode="before")
    @classmethod
    def validate_text(cls, value: str) -> str:
        if not isinstance(value, str):
            return value

        cleaned = value.strip()

        if not cleaned:
            raise ValueError("Value cannot be blank")

        return cleaned


class ResearchResponse(BaseModel):
    status: Literal["success", "error"]
    research_topic: str
    research_depth: Literal["quick", "standard", "comprehensive"]
    generated_report: str
