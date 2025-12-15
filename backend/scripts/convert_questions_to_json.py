import json
import sys
import os
#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# ------------------------------
# IMPORT YOUR EXISTING QUESTIONS
# ------------------------------
from questions import (
    interest_questions,
    aptitude_questions,
    personality_questions,
    mindset_questions,
    learning_questions,
    behavior_questions
)

# ------------------------------
# CONFIG
# ------------------------------
DOMAIN_MAP = {
    "interest_questions": ("interest", interest_questions, "INT"),
    "aptitude_questions": ("aptitude", aptitude_questions, "APT"),
    "personality_questions": ("personality", personality_questions, "PER"),
    "learning_questions": ("learning", learning_questions, "LRN"),
    "mindset_questions": ("mindset", mindset_questions, "MND"),
    "behavior_questions": ("consistency", behavior_questions, "CON")
}

questions_json = []

# ------------------------------
# CONVERSION LOGIC
# ------------------------------
for _, (domain, q_dict, prefix) in DOMAIN_MAP.items():
    for subdomain, questions in q_dict.items():
        for idx, text in enumerate(questions, start=1):
            questions_json.append({
                "id": f"{prefix}_{subdomain[:3].upper()}_{idx:02d}",
                "text": text,
                "scale": "likert_5",
                "domain": domain,
                "subdomain": subdomain,
                "weight": 1
            })

# ------------------------------
# WRITE TO FILE
# ------------------------------
with open("questions.json", "w", encoding="utf-8") as f:
    json.dump(questions_json, f, indent=2, ensure_ascii=False)

print(f"Generated {len(questions_json)} questions in questions.json")
