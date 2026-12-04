from unittest.mock import MagicMock, patch
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_generate_research_missing_required_fields():
    # Omitting 'industry' and 'geography'
    payload = {
        "topic": "EV battery market trends"
    }
    response = client.post("/research/generate", json=payload)
    assert response.status_code == 422


def test_generate_research_invalid_depth():
    payload = {
        "topic": "EV battery market trends",
        "industry": "Automotive",
        "geography": "Global",
        "research_depth": "ultra_deep"  # Not in Literal["quick", "standard", "comprehensive"]
    }
    response = client.post("/research/generate", json=payload)
    assert response.status_code == 422


def test_generate_research_rejects_blank_topic():
    payload = {
        "topic": "     ",
        "industry": "Automotive",
        "geography": "India",
    }

    response = client.post("/research/generate", json=payload)

    assert response.status_code == 422


def test_generate_research_rejects_blank_industry():
    payload = {
        "topic": "EV battery market trends",
        "industry": "   ",
        "geography": "India",
    }

    response = client.post("/research/generate", json=payload)

    assert response.status_code == 422


def test_generate_research_rejects_blank_geography():
    payload = {
        "topic": "EV battery market trends",
        "industry": "Automotive",
        "geography": "   ",
    }

    response = client.post("/research/generate", json=payload)

    assert response.status_code == 422


@patch("app.main.get_llm")
def test_generate_research_strips_surrounding_whitespace(mock_get_llm):
    mock_llm_instance = MagicMock()
    mock_llm_instance.generate.return_value = "Mocked market report."
    mock_get_llm.return_value = mock_llm_instance

    payload = {
        "topic": "  EV battery market trends  ",
        "industry": "  Automotive  ",
        "geography": "  India  ",
    }

    response = client.post("/research/generate", json=payload)

    assert response.status_code == 200
    assert response.json()["research_topic"] == "EV battery market trends"
    mock_llm_instance.generate.assert_called_once()


@patch("app.main.get_llm")
def test_generate_research_valid_mocked_llm(mock_get_llm):
    # Setup mock LLM instance
    mock_llm_instance = MagicMock()
    mock_llm_instance.generate.return_value = "## Executive Summary\nMocked market report."
    mock_get_llm.return_value = mock_llm_instance

    payload = {
        "topic": "EV battery market trends",
        "industry": "Automotive",
        "geography": "India",
        "research_depth": "comprehensive"
    }

    response = client.post("/research/generate", json=payload)

    assert response.status_code == 200
    assert response.json() == {
        "status": "success",
        "research_topic": "EV battery market trends",
        "research_depth": "comprehensive",
        "generated_report": "## Executive Summary\nMocked market report."
    }
    mock_llm_instance.generate.assert_called_once()
