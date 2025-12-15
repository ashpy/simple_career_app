from fastapi import APIRouter, HTTPException
import json
import os

router = APIRouter()

QUESTIONS_FILE = os.path.join("app", "data", "questions.json")

with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
    ALL_QUESTIONS = json.load(f)


@router.get("/")
def get_questions(domain: str):
    domain = domain.lower()

    filtered = [
        q for q in ALL_QUESTIONS
        if q.get("domain", "").lower() == domain
    ]

    if not filtered:
        raise HTTPException(
            status_code=404,
            detail=f"No questions found for domain '{domain}'"
        )

    return {
        "domain": domain,
        "count": len(filtered),
        "questions": filtered
    }
