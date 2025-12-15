from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.routers.questions import router as questions_router
from app.routers.responses import router as responses_router


app = FastAPI(title="Career Psychometric Engine")

# CORS Next.js frontend

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(questions_router, prefix="/questions", tags=["Questions"])
app.include_router(responses_router, prefix="/responses", tags=["Responses"])


@app.get("/health")
def health():
    return {"status": "backend running"}
