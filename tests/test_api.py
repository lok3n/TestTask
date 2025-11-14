import pytest
from app.schemas.question import QuestionCreate
from app.schemas.answer import AnswerCreate


def test_question_create_validation():
    valid_question = QuestionCreate(text="What is Python?")
    assert valid_question.text == "What is Python?"
    
    with pytest.raises(ValueError):
        QuestionCreate(text="   ")


def test_answer_create_validation():
    valid_answer = AnswerCreate(text="Python is a programming language")
    assert valid_answer.text == "Python is a programming language"
    assert valid_answer.user_id is not None
    
    with pytest.raises(ValueError):
        AnswerCreate(text="")
