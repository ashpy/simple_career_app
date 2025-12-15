import json
from pathlib import Path
from functools import lru_cache

QUESTIONS_FILE = Path(__file__).resolve().parents[1] / "data" / "questions.json"


@lru_cache(maxsize=1)
def load_questions():
    """
    Loads all questions once and caches them in memory.
    """
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        questions = json.load(f)
    return questions