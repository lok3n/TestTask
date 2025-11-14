from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas import QuestionCreate, QuestionResponse, QuestionWithAnswers, AnswerCreate, AnswerResponse
from app.services import QuestionService, AnswerService

router = APIRouter(prefix="/questions", tags=["questions"])


@router.get("/", response_model=List[QuestionResponse])
async def get_questions(db: AsyncSession = Depends(get_db)):
    service = QuestionService(db)
    questions = await service.get_all()
    return questions


@router.post("/", response_model=QuestionResponse, status_code=status.HTTP_201_CREATED)
async def create_question(
    question: QuestionCreate,
    db: AsyncSession = Depends(get_db)
):
    service = QuestionService(db)
    new_question = await service.create(question)
    return new_question


@router.get("/{question_id}", response_model=QuestionWithAnswers)
async def get_question(
    question_id: int,
    db: AsyncSession = Depends(get_db)
):
    service = QuestionService(db)
    question = await service.get_by_id(question_id)
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found"
        )
    return question


@router.delete("/{question_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_question(
    question_id: int,
    db: AsyncSession = Depends(get_db)
):
    service = QuestionService(db)
    deleted = await service.delete(question_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found"
        )


@router.post("/{question_id}/answers/", response_model=AnswerResponse, status_code=status.HTTP_201_CREATED)
async def create_answer(
    question_id: int,
    answer: AnswerCreate,
    db: AsyncSession = Depends(get_db)
):
    service = AnswerService(db)
    new_answer = await service.create(question_id, answer)
    if not new_answer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found"
        )
    return new_answer
