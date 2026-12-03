from fastapi import APIRouter, Depends
from app.models.practice import Human
router = APIRouter("/api/human", tags=["Human"])

@router.get("/api/human/{human_id}", response_model=Human)
async def get_human(human_id: str):
    # Fetch human from database (mocked for this example)
    human = Human(id=human_id, gender="male", name="John Doe")
    return human