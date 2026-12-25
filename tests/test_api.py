
from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import AsyncMock, patch

client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Async AI API is running"
    }


@patch("app.main.summarize_text", new_callable=AsyncMock)
def test_summarize(mock_summarize):
    mock_summarize.return_value = "AI improves software development."

    response = client.post(
        "/summarize",
        json={"text": "AI in software development"}
    )

    assert response.status_code == 200
    assert response.json()["summary"] == (
        "AI improves software development."
    )


@patch("app.main.generate_title", new_callable=AsyncMock)
@patch("app.main.extract_keywords", new_callable=AsyncMock)
@patch("app.main.summarize_text", new_callable=AsyncMock)
def test_process_document(
    mock_summarize,
    mock_keywords,
    mock_title
):
    mock_summarize.return_value = "AI transforms software development."

    mock_keywords.return_value = [
        "Artificial Intelligence",
        "code generation",
        "debugging",
        "automation",
        "documentation"
    ]

    mock_title.return_value = "AI in Software Development"

    response = client.post(
        "/process",
        json={
            "text": "AI is transforming software development."
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "AI in Software Development"
    assert data["summary"] == "AI transforms software development."
    assert len(data["keywords"]) == 5
    assert data["process_time"] >= 0


def test_empty_process_request():
    response = client.post(
        "/process",
        json={"text": ""}
    )

    assert response.status_code == 422


