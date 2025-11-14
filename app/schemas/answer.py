from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from uuid import uuid4


class AnswerCreate(BaseModel):
    user_id: str = Field(default_factory=lambda: str(uuid4()))
    text: str = Field(..., min_length=1, max_length=1000)
    
    @field_validator("text")
    @classmethod
    def validate_text(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Text cannot be empty or whitespace only")
        return v.strip()


class AnswerResponse(BaseModel):
    id: int
    question_id: int
    user_id: str
    text: str
    created_at: datetime
    
    class Config:
        from_attributes = True
