from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.ai_engine import generate_solution

router = APIRouter()

class ImageData(BaseModel):
    base64: str
    mimeType: str

class ProblemRequest(BaseModel):
    title: str
    description: str
    examples: list[str] = []
    constraints: list[str] = []
    language: str = "python3"
    images: list[ImageData] = []

class SolutionResponse(BaseModel):
    code: str
    explanation: str
    time_complexity: str
    space_complexity: str

@router.post("/solve", response_model=SolutionResponse)
async def solve_problem(request: ProblemRequest):
    try:
        result = await generate_solution(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
async def health_check():
    return {"status": "ok"}