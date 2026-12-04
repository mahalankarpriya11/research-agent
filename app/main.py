import logging
from fastapi import FastAPI, HTTPException

from app.models.schemas import ResearchRequest, ResearchResponse
from app.llm.factory import get_llm

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Business Research Agent",
    version="0.2.0"
)


@app.get("/")
def root():
    return {
        "application": "Business Research Agent",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/research/generate", response_model=ResearchResponse)
def generate_research(request: ResearchRequest):
    system_instruction = """
    You are a professional business research analyst.

    Analyse business and market research questions carefully.

    Rules:
    1. Do not invent market statistics.
    2. Clearly identify assumptions.
    3. Distinguish facts from estimates.
    4. Identify information gaps.
    5. Do not claim that unsupported information is verified.
    6. Use structured headings.
    """

    prompt = f"""
    Research topic: {request.topic}

    Industry: {request.industry}

    Geography: {request.geography}

    Research depth: {request.research_depth}

    Provide an initial analytical response.

    Explain what information would be required
    to validate the findings.
    """

    try:
        llm = get_llm()

        result = llm.generate(
            prompt=prompt,
            system_instruction=system_instruction,
            temperature=0.2
        )

        return ResearchResponse(
            status="success",
            research_topic=request.topic,
            research_depth=request.research_depth,
            generated_report=result
        )

    except Exception:
        logger.exception("Research generation failed")
        raise HTTPException(
            status_code=502,
            detail="Research generation failed due to an LLM provider error"
        )
