from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from backend.models import get_db, UserProgress
from pydantic import BaseModel

router = APIRouter(prefix="/progress", tags=["progress"])

class ProgressCreate(BaseModel):
    user_id: str
    lesson_id: int
    completed: bool
    score: float

class ProgressResponse(BaseModel):
    id: int
    user_id: str
    lesson_id: int
    completed: bool
    score: float
    
    class Config:
        from_attributes = True

@router.post("", response_model=ProgressResponse)
def create_or_update_progress(progress: ProgressCreate, db: Session = Depends(get_db)):
    existing = db.query(UserProgress).filter(
        UserProgress.user_id == progress.user_id,
        UserProgress.lesson_id == progress.lesson_id
    ).first()
    
    if existing:
        existing.completed = progress.completed
        existing.score = progress.score
        db.commit()
        db.refresh(existing)
        return existing
    
    new_progress = UserProgress(**progress.dict())
    db.add(new_progress)
    db.commit()
    db.refresh(new_progress)
    return new_progress

@router.get("/{user_id}", response_model=List[ProgressResponse])
def get_user_progress(user_id: str, db: Session = Depends(get_db)):
    progress = db.query(UserProgress).filter(UserProgress.user_id == user_id).all()
    return progress
