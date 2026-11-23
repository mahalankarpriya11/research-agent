
from pydantic import BaseModel, Field
from typing import Literal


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
