from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import json
from backend.models import get_db, Lesson, Exercise
from pydantic import BaseModel

router = APIRouter(prefix="/lessons", tags=["lessons"])

class ExerciseResponse(BaseModel):
    id: int
    lesson_id: int
    exercise_type: str
    question: str
    options: list | None
    correct_answer: str
    code_template: str | None
    
    class Config:
        from_attributes = True

class LessonResponse(BaseModel):
    id: int
    title: str
    description: str
    function_name: str
    theory: str
    complexity: str
    implementation_steps: list
    
    class Config:
        from_attributes = True

class LessonDetailResponse(LessonResponse):
    exercises: List[ExerciseResponse]

@router.get("", response_model=List[LessonResponse])
def get_lessons(db: Session = Depends(get_db)):
    lessons = db.query(Lesson).all()
    result = []
    for lesson in lessons:
        lesson_dict = {
            "id": lesson.id,
            "title": lesson.title,
            "description": lesson.description,
            "function_name": lesson.function_name,
            "theory": lesson.theory,
            "complexity": lesson.complexity,
            "implementation_steps": json.loads(lesson.implementation_steps)
        }
        result.append(lesson_dict)
    return result

@router.get("/{lesson_id}", response_model=LessonDetailResponse)
def get_lesson(lesson_id: int, db: Session = Depends(get_db)):
    lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
    
    exercises = db.query(Exercise).filter(Exercise.lesson_id == lesson_id).all()
    
    exercises_list = []
    for exercise in exercises:
        exercise_dict = {
            "id": exercise.id,
            "lesson_id": exercise.lesson_id,
            "exercise_type": exercise.exercise_type,
            "question": exercise.question,
            "options": json.loads(exercise.options) if exercise.options else None,
            "correct_answer": exercise.correct_answer,
            "code_template": exercise.code_template
        }
        exercises_list.append(exercise_dict)
    
    lesson_dict = {
        "id": lesson.id,
        "title": lesson.title,
        "description": lesson.description,
        "function_name": lesson.function_name,
        "theory": lesson.theory,
        "complexity": lesson.complexity,
        "implementation_steps": json.loads(lesson.implementation_steps),
        "exercises": exercises_list
    }
    
    return lesson_dict
