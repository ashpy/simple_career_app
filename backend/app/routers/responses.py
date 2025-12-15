from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict
import json
import os
from datetime import datetime

router = APIRouter()

RESPONSES_DIR = "responses"
os.makedirs(RESPONSES_DIR, exist_ok=True)

class ResponsePayload(BaseModel):
    student_name: str
    class_group: str
    answers: Dict[str, int]

@router.post("/")
def save_responses(payload: ResponsePayload):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = payload.student_name.replace(" ", "_")
    filepath = os.path.join(RESPONSES_DIR, f"{safe_name}.json")

    output = {
        "student_name": payload.student_name,
        "class_group": payload.class_group,
        "submitted_at": timestamp,
        "answers": payload.answers
    }

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=4)

    return {"message": "Responses saved successfully"}
