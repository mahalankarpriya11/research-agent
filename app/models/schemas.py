from typing import Literal
from pydantic import BaseModel, Field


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


class ResearchResponse(BaseModel):
    status: Literal["success", "error"]
    research_topic: str
    research_depth: Literal["quick", "standard", "comprehensive"]
    generated_report: str
