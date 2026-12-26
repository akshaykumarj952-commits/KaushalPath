"""Run with: python -m pytest. No API key or network is needed."""

import sys
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "backend"))

import claude_service  # noqa: E402


@pytest.fixture
def app(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    return AppTest.from_file(str(ROOT / "streamlit_app.py"), default_timeout=30).run()


def analyze_button(app):
    return next(b for b in app.button if b.label == "Analyze my skills")


def test_sample_result_is_labelled(app):
    next(b for b in app.button if b.label == "Show sample result").click().run()
    assert not app.exception
    assert app.warning[0].value == "Sample data, not a real Claude analysis."
    assert any(h.value == "Your Data Engineer results" for h in app.header)


def test_empty_input_shows_error(app):
    analyze_button(app).click().run()
    assert app.error[0].value == "Add at least one skill or paste your resume."


def test_missing_key_shows_error(app):
    app.text_area[0].input("Python and SQL")
    analyze_button(app).click().run()
    assert "ANTHROPIC_API_KEY" in app.error[0].value


def test_analysis_and_visit_limit(app, monkeypatch):
    class Result:
        extracted_skills = ["Python"]
        readiness_score = 40
        summary = "Test summary."
        roadmap = []

        def __init__(self, schema):
            names = [s["name"] for s in claude_service.ROLES["data-engineer"]["skills"]]
            self.ratings = [
                type("Rating", (), {"skill": n, "score": 50, "evidence": "e", "subskills": []})() for n in names
            ]

    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-value")
    monkeypatch.setattr(claude_service, "call_claude", lambda prompt, schema: Result(schema))
    app.text_area[0].input("Python")
    for _ in range(3):
        analyze_button(app).click().run()
        assert not app.exception and not app.error
    analyze_button(app).click().run()
    assert "used all 3" in app.error[0].value
