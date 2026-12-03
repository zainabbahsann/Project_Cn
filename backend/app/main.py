from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.app.database import engine
from backend.app.auth import router as auth_router, get_db
from backend.app.dependencies import get_current_user_id
from backend.app.models import User, Topic,Question
from backend.app.schemas import (
    UserResponse,
    TopicCreate,
    TopicResponse,
    QuestionCreate,
    QuestionResponse,
    
)


app = FastAPI(title="CN Project API")

app.include_router(auth_router)


@app.get("/")
def home():
    return {"message": "CN Project backend is running"}


@app.get("/api/v1/health")
def health_check():
    return {"status": "healthy"}


@app.get("/api/v1/health/database")
def database_health():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {"database": "connected"}


@app.get("/api/v1/auth/me", response_model=UserResponse)
def get_my_account(
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),):
    user = db.query(User).filter(User.id == user_id).first()



    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    return user
@app.post(
    "/api/v1/topics",
    response_model=TopicResponse,
    status_code=201,
)
def create_topic(
    topic_data: TopicCreate,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise HTTPException(status_code=401, detail="User not found")

    if user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required",
        )

    existing_topic = (
        db.query(Topic)
        .filter(Topic.name == topic_data.name)
        .first()
    )

    if existing_topic:
        raise HTTPException(
            status_code=409,
            detail="Topic already exists",
        )

    topic = Topic(name=topic_data.name)
    db.add(topic)
    db.commit()
    db.refresh(topic)

    return topic

@app.get("/api/v1/topics", response_model=list[TopicResponse])
def get_topics(
    db: Session = Depends(get_db),
):
    topics = db.query(Topic).all()
    return topics

@app.post(
    "/api/v1/questions",
    response_model=QuestionResponse,
    status_code=201,
)
def create_question(
    question_data: QuestionCreate,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    if user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required",
        )

    topic = db.query(Topic).filter(
        Topic.id == question_data.topic_id
    ).first()

    if topic is None:
        raise HTTPException(
            status_code=404,
            detail="Topic not found",
        )

    question = Question(**question_data.model_dump())

    db.add(question)
    db.commit()
    db.refresh(question)

    return question

@app.get(
    "/api/v1/questions",
    response_model=list[QuestionResponse],
)
def get_questions(
    topic_id: int | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(Question).filter(
        Question.is_active == True
    )

    if topic_id is not None:
        query = query.filter(
            Question.topic_id == topic_id
        )

    return query.all()


@app.patch("/api/v1/questions/{question_id}/deactivate")
def deactivate_question(
    question_id: int,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    if user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required",
        )

    question = db.query(Question).filter(
        Question.id == question_id
    ).first()

    if question is None:
        raise HTTPException(
            status_code=404,
            detail="Question not found",
        )

    if not question.is_active:
        return {
            "message": "Question is already inactive",
            "question_id": question.id,
        }

    question.is_active = False

    db.commit()
    db.refresh(question)

    return {
        "message": "Question deactivated successfully",
        "question_id": question.id,
    }
    

@app.get(
    "/api/v1/questions/inactive",
    response_model=list[QuestionResponse],
)
def get_inactive_questions(
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    if user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required",
        )

    questions = db.query(Question).filter(
        Question.is_active == False
    ).all()

    return questions

@app.patch("/api/v1/questions/{question_id}/reactivate")
def reactivate_question(
    question_id: int,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    if user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required",
        )

    question = db.query(Question).filter(
        Question.id == question_id
    ).first()

    if question is None:
        raise HTTPException(
            status_code=404,
            detail="Question not found",
        )

    if question.is_active:
        return {
            "message": "Question is already active",
            "question_id": question.id,
        }

    question.is_active = True

    db.commit()
    db.refresh(question)

    return {
        "message": "Question reactivated successfully",
        "question_id": question.id,
    }
    
@app.put(
    "/api/v1/questions/{question_id}",
    response_model=QuestionResponse,
)
def update_question(
    question_id: int,
    question_data: QuestionCreate,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    if user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required",
        )

    question = db.query(Question).filter(
        Question.id == question_id
    ).first()

    if question is None:
        raise HTTPException(
            status_code=404,
            detail="Question not found",
        )

    topic = db.query(Topic).filter(
        Topic.id == question_data.topic_id
    ).first()

    if topic is None:
        raise HTTPException(
            status_code=404,
            detail="Topic not found",
        )

    question.topic_id = question_data.topic_id
    question.question_text = question_data.question_text
    question.option_a = question_data.option_a
    question.option_b = question_data.option_b
    question.option_c = question_data.option_c
    question.option_d = question_data.option_d
    question.correct_option = question_data.correct_option
    question.marks = question_data.marks
    question.negative_marks = question_data.negative_marks

    db.commit()
    db.refresh(question)

    return question

