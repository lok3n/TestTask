from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import Answer, Question
from app.schemas.answer import AnswerCreate


class AnswerService:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_by_id(self, answer_id: int) -> Optional[Answer]:
        result = await self.db.execute(
            select(Answer).where(Answer.id == answer_id)
        )
        return result.scalar_one_or_none()
    
    async def create(self, question_id: int, answer_data: AnswerCreate) -> Optional[Answer]:
        question_exists = await self.db.execute(
            select(Question).where(Question.id == question_id)
        )
        if not question_exists.scalar_one_or_none():
            return None
        
        answer = Answer(
            question_id=question_id,
            **answer_data.model_dump()
        )
        self.db.add(answer)
        await self.db.commit()
        await self.db.refresh(answer)
        return answer
    
    async def delete(self, answer_id: int) -> bool:
        answer = await self.get_by_id(answer_id)
        if not answer:
            return False
        await self.db.delete(answer)
        await self.db.commit()
        return True
