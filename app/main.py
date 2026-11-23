
from fastapi import FastAPI
from app.models.schemas import ResearchRequest

app = FastAPI(
    title="Business Research Agent",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "application": "Business Research Agent",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/research/validate")
def validate_research(request: ResearchRequest):

    return {
        "message": "Research request validated",
        "research_topic": request.topic,
        "industry": request.industry,
        "geography": request.geography,
        "depth": request.research_depth
    }
