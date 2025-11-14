from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import List, Optional
from app.schemas.answer import AnswerResponse


class QuestionCreate(BaseModel):
    text: str = Field(..., min_length=1, max_length=500)
    
    @field_validator("text")
    @classmethod
    def validate_text(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Text cannot be empty or whitespace only")
        return v.strip()


class QuestionResponse(BaseModel):
    id: int
    text: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class QuestionWithAnswers(QuestionResponse):
    answers: List[AnswerResponse] = []
