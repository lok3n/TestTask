from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.models import Question
from app.schemas.question import QuestionCreate


class QuestionService:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_all(self) -> List[Question]:
        result = await self.db.execute(select(Question).order_by(Question.created_at.desc()))
        return result.scalars().all()
    
    async def get_by_id(self, question_id: int) -> Optional[Question]:
        result = await self.db.execute(
            select(Question)
            .options(selectinload(Question.answers))
            .where(Question.id == question_id)
        )
        return result.scalar_one_or_none()
    
    async def create(self, question_data: QuestionCreate) -> Question:
        question = Question(**question_data.model_dump())
        self.db.add(question)
        await self.db.commit()
        await self.db.refresh(question)
        return question
    
    async def delete(self, question_id: int) -> bool:
        question = await self.get_by_id(question_id)
        if not question:
            return False
        await self.db.delete(question)
        await self.db.commit()
        return True
