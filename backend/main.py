"""KaushalPath API. Stateless: nothing is stored between requests."""

import os
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

import claude_service
from skill_data import ROLES, all_skill_names

load_dotenv()

app = FastAPI(title="KaushalPath API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ALLOWED_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(","),
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class Skill(BaseModel):
    name: str = Field(min_length=1, max_length=60)
    level: Literal["beginner", "intermediate", "advanced"] = "intermediate"


class AnalyzeRequest(BaseModel):
    role_id: str
    skills: list[Skill] = Field(default_factory=list, max_length=80)
    resume_text: str = Field(default="", max_length=20_000)


@app.get("/api/health")
def health() -> dict:
    return {"ok": True, "api_key_set": bool(os.getenv("ANTHROPIC_API_KEY"))}


@app.get("/api/roles")
def roles() -> dict:
    return {
        "roles": [
            {"id": rid, "title": r["title"], "blurb": r["blurb"], "skills": [s["name"] for s in r["skills"]]}
            for rid, r in ROLES.items()
        ],
        "all_skills": all_skill_names(),
    }


# A plain `def` so FastAPI runs the blocking Claude call in a worker thread.
@app.post("/api/analyze")
def analyze(request: AnalyzeRequest) -> dict:
    if request.role_id not in ROLES:
        raise HTTPException(404, "Unknown role.")
    resume = request.resume_text.strip()
    if not request.skills and not resume:
        raise HTTPException(422, "Add at least one skill or paste your resume.")
    try:
        return claude_service.analyze(request.role_id, [s.model_dump() for s in request.skills], resume)
    except claude_service.AnalysisError as exc:
        raise HTTPException(exc.status, str(exc)) from exc
