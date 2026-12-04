from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.app.database import engine
from backend.app.auth import router as auth_router, get_db
from backend.app.dependencies import get_current_user_id
from backend.app.models import User, Topic,Question, Exam, ExamQuestion,ExamAttempt,AttemptAnswer
from backend.app.schemas import (
    UserResponse,
    TopicCreate,
    TopicResponse,
    QuestionCreate,
    QuestionResponse,
    ExamCreate,
    ExamResponse,
    ExamQuestionCreate,
    ExamQuestionResponse,
    ExamSubmitResponse,
    ExamResultResponse,
    DifficultySelection,
    
)

from datetime import datetime, timedelta, timezone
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

@app.put(
    "/api/v1/topics/{topic_id}",
    response_model=TopicResponse,
)
def update_topic(
    topic_id: int,
    topic_data: TopicCreate,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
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
        Topic.id == topic_id
    ).first()

    if not topic:
        raise HTTPException(
            status_code=404,
            detail="Topic not found",
        )

    existing_topic = db.query(Topic).filter(
        Topic.name == topic_data.name,
        Topic.id != topic_id,
    ).first()

    if existing_topic:
        raise HTTPException(
            status_code=409,
            detail="Topic already exists",
        )

    topic.name = topic_data.name

    db.commit()
    db.refresh(topic)

    return topic

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.app.database import engine
from backend.app.auth import router as auth_router, get_db
from backend.app.dependencies import get_current_user_id
from backend.app.models import User, Topic,Question, Exam, ExamQuestion,ExamAttempt,AttemptAnswer
from backend.app.schemas import (
    UserResponse,
    TopicCreate,
    TopicResponse,
    QuestionCreate,
    QuestionResponse,
    ExamCreate,
    ExamResponse,
    ExamQuestionCreate,
    ExamQuestionResponse,
    ExamSubmitResponse,
    ExamResultResponse,
    DifficultySelection,
    
)

from datetime import datetime, timedelta, timezone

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

@app.put(
    "/api/v1/topics/{topic_id}",
    response_model=TopicResponse,
)
def update_topic(
    topic_id: int,
    topic_data: TopicCreate,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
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
        Topic.id == topic_id
    ).first()

    if not topic:
        raise HTTPException(
            status_code=404,
            detail="Topic not found",
        )

    existing_topic = db.query(Topic).filter(
        Topic.name == topic_data.name,
        Topic.id != topic_id,
    ).first()

    if existing_topic:
        raise HTTPException(
            status_code=409,
            detail="Topic already exists",
        )

    topic.name = topic_data.name

    db.commit()
    db.refresh(topic)

    return topic

@app.delete("/api/v1/topics/{topic_id}")
def delete_topic(
    topic_id: int,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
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
        Topic.id == topic_id
    ).first()

    if not topic:
        raise HTTPException(
            status_code=404,
            detail="Topic not found",
        )

    questions_exist = db.query(Question).filter(
        Question.topic_id == topic_id
    ).first()

    exams_exist = db.query(Exam).filter(
        Exam.topic_id == topic_id
    ).first()

    if questions_exist or exams_exist:
        raise HTTPException(
            status_code=400,
            detail="Cannot delete topic because it has questions or exams",
        )

    db.delete(topic)
    db.commit()

    return {
        "message": "Topic deleted successfully",
        "topic_id": topic_id,
    }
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
    question.difficulty = question_data.difficulty

    db.commit()
    db.refresh(question)

    return question


@app.post("/api/v1/exams", response_model=ExamResponse, status_code=201)
def create_exam(
    exam_data: ExamCreate,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(User.id == current_user_id).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only admins can create exams",
        )

    topic = db.query(Topic).filter(Topic.id == exam_data.topic_id).first()

    if not topic:
        raise HTTPException(
            status_code=404,
            detail="Topic not found",
        )

    new_exam = Exam(
        title=exam_data.title,
        topic_id=exam_data.topic_id,
        duration_minutes=exam_data.duration_minutes,
        total_marks=exam_data.total_marks,
        created_by=current_user_id,
    )

    db.add(new_exam)
    db.commit()
    db.refresh(new_exam)

    return new_exam

@app.get("/api/v1/exams", response_model=list[ExamResponse])
def get_exams(db: Session = Depends(get_db)):
    exams = db.query(Exam).all()
    return exams


@app.patch("/api/v1/exams/{exam_id}/publish", response_model=ExamResponse)
def publish_exam(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(User.id == current_user_id).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only admins can publish exams",
        )

    exam = db.query(Exam).filter(Exam.id == exam_id).first()

    if not exam:
        raise HTTPException(
            status_code=404,
            detail="Exam not found",
        )

    exam.is_published = True

    db.commit()
    db.refresh(exam)

    return exam

@app.post(
    "/api/v1/exams/{exam_id}/questions",
    response_model=ExamQuestionResponse,
    status_code=201,
)
def assign_question_to_exam(
    exam_id: int,
    assignment: ExamQuestionCreate,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(
        User.id == current_user_id
    ).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only admins can assign questions",
        )

    exam = db.query(Exam).filter(
        Exam.id == exam_id
    ).first()

    if not exam:
        raise HTTPException(
            status_code=404,
            detail="Exam not found",
        )

    if exam.is_published:
        raise HTTPException(
            status_code=400,
            detail="Cannot add questions to a published exam",
        )

    question = db.query(Question).filter(
        Question.id == assignment.question_id,
        Question.is_active == True,
    ).first()

    if not question:
        raise HTTPException(
            status_code=404,
            detail="Active question not found",
        )

    existing = db.query(ExamQuestion).filter(
        ExamQuestion.exam_id == exam_id,
        ExamQuestion.question_id == assignment.question_id,
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Question is already assigned to this exam",
        )

    new_assignment = ExamQuestion(
        exam_id=exam_id,
        question_id=assignment.question_id,
        question_order=assignment.question_order,
    )

    db.add(new_assignment)
    db.flush()

    total_marks = db.query(
        Question.marks
    ).join(
        ExamQuestion,
        ExamQuestion.question_id == Question.id,
    ).filter(
        ExamQuestion.exam_id == exam_id,
    ).all()

    exam.total_marks = sum(mark[0] for mark in total_marks)

    db.commit()
    db.refresh(new_assignment)
    db.refresh(exam)

    return new_assignment

@app.post("/api/v1/exams/{exam_id}/select-by-difficulty")
def select_questions_by_difficulty(
    exam_id: int,
    selection: DifficultySelection,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(
        User.id == current_user_id
    ).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only admins can select exam questions",
        )

    exam = db.query(Exam).filter(
        Exam.id == exam_id
    ).first()

    if not exam:
        raise HTTPException(
            status_code=404,
            detail="Exam not found",
        )

    if exam.is_published:
        raise HTTPException(
            status_code=400,
            detail="Cannot add questions to a published exam",
        )

    already_assigned_ids = db.query(
        ExamQuestion.question_id
    ).filter(
        ExamQuestion.exam_id == exam_id
    ).all()

    assigned_ids = [
        item[0] for item in already_assigned_ids
    ]

    available_questions = db.query(Question).filter(
        Question.topic_id == exam.topic_id,
        Question.difficulty == selection.difficulty,
        Question.is_active == True,
        Question.id.notin_(assigned_ids),
    ).all()

    if len(available_questions) < selection.count:
        raise HTTPException(
            status_code=400,
            detail="Not enough available questions for this difficulty",
        )

    import random

    selected_questions = random.sample(
        available_questions,
        selection.count,
    )

    current_order = db.query(ExamQuestion).filter(
        ExamQuestion.exam_id == exam_id
    ).count()

    for index, question in enumerate(
        selected_questions,
        start=1,
    ):
        assignment = ExamQuestion(
            exam_id=exam_id,
            question_id=question.id,
            question_order=current_order + index,
        )

        db.add(assignment)

    db.flush()

  
    total_marks = db.query(
        Question.marks
    ).join(
        ExamQuestion,
        ExamQuestion.question_id == Question.id,
    ).filter(
        ExamQuestion.exam_id == exam_id,
    ).all()

    exam.total_marks = sum(
        mark[0] for mark in total_marks
    )

    db.commit()
    db.refresh(exam)

    return {
        "message": "Questions selected successfully",
        "exam_id": exam_id,
        "difficulty": selection.difficulty,
        "selected_count": len(selected_questions),
        "question_ids": [
            question.id for question in selected_questions
        ],
        "total_marks": exam.total_marks,
    }

@app.post("/api/v1/exams/{exam_id}/start")
def start_exam(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    exam = db.query(Exam).filter(
        Exam.id == exam_id,
        Exam.is_published == True
    ).first()

    if not exam:
        raise HTTPException(
            status_code=404,
            detail="Published exam not found"
        )

    existing_attempt = db.query(ExamAttempt).filter(
        ExamAttempt.exam_id == exam_id,
        ExamAttempt.student_id == current_user_id,
        ExamAttempt.status == "in_progress"
    ).first()

    if existing_attempt:
        if datetime.now(timezone.utc) >= existing_attempt.deadline_at:
            existing_attempt.status = "expired"
            db.commit()

            raise HTTPException(
                status_code=400,
                detail="Exam time has expired"
            )
        return {
            "attempt_id": existing_attempt.id,
            "exam_id": exam.id,
            "started_at": existing_attempt.started_at,
            "deadline_at": existing_attempt.deadline_at,
            "status": existing_attempt.status
        }

    started_at = datetime.now(timezone.utc)
    deadline_at = started_at + timedelta(
        minutes=exam.duration_minutes
    )

    attempt = ExamAttempt(
        exam_id=exam_id,
        student_id=current_user_id,
        started_at=started_at,
        deadline_at=deadline_at,
        status="in_progress"
    )

    db.add(attempt)
    db.commit()
    db.refresh(attempt)

    return {
        "attempt_id": attempt.id,
        "exam_id": exam.id,
        "started_at": attempt.started_at,
        "deadline_at": attempt.deadline_at,
        "status": attempt.status
    }
    

@app.get("/api/v1/exams/{exam_id}/attempts/{attempt_id}/questions")
def get_attempt_questions(
    exam_id: int,
    attempt_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    attempt = db.query(ExamAttempt).filter(
        ExamAttempt.id == attempt_id,
        ExamAttempt.exam_id == exam_id,
        ExamAttempt.student_id == current_user_id,
    ).first()

    if not attempt:
        raise HTTPException(
            status_code=404,
            detail="Exam attempt not found"
        )

    if attempt.status != "in_progress":
        raise HTTPException(
            status_code=400,
            detail="This exam attempt is not active"
        )

    if datetime.now(timezone.utc) >= attempt.deadline_at:
        attempt.status = "expired"
        db.commit()

        raise HTTPException(
            status_code=400,
            detail="Exam time has expired"
        )

    exam_questions = db.query(ExamQuestion).filter(
        ExamQuestion.exam_id == exam_id
    ).order_by(ExamQuestion.question_order).all()

    result = []

    for item in exam_questions:
        question = db.query(Question).filter(
            Question.id == item.question_id,
            Question.is_active == True
        ).first()

        if question:
            result.append({
                "question_id": question.id,
                "question_order": item.question_order,
                "question_text": question.question_text,
                "option_a": question.option_a,
                "option_b": question.option_b,
                "option_c": question.option_c,
                "option_d": question.option_d,
                "marks": question.marks,
                "negative_marks": question.negative_marks,
            })

    return result

@app.post("/api/v1/exams/{exam_id}/attempts/{attempt_id}/answers")
def save_exam_answer(
    exam_id: int,
    attempt_id: int,
    answer_data: dict,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    attempt = db.query(ExamAttempt).filter(
        ExamAttempt.id == attempt_id,
        ExamAttempt.exam_id == exam_id,
        ExamAttempt.student_id == current_user_id,
    ).first()

    if not attempt:
        raise HTTPException(status_code=404, detail="Attempt not found")

    if attempt.status != "in_progress":
        raise HTTPException(status_code=400, detail="Attempt is not in progress")

    if datetime.now(timezone.utc) >= attempt.deadline_at:
        attempt.status = "expired"
        db.commit()
        raise HTTPException(status_code=400, detail="Exam time has expired")

    question_id = answer_data.get("question_id")
    selected_option = answer_data.get("selected_option")

    if selected_option not in ["A", "B", "C", "D"]:
        raise HTTPException(
            status_code=400,
            detail="Selected option must be A, B, C, or D",
        )

    assigned_question = db.query(ExamQuestion).filter(
        ExamQuestion.exam_id == exam_id,
        ExamQuestion.question_id == question_id,
    ).first()

    if not assigned_question:
        raise HTTPException(
            status_code=400,
            detail="Question is not assigned to this exam",
        )

    existing_answer = db.query(AttemptAnswer).filter(
        AttemptAnswer.attempt_id == attempt_id,
        AttemptAnswer.question_id == question_id,
    ).first()

    if existing_answer:
        existing_answer.selected_option = selected_option
    else:
        new_answer = AttemptAnswer(
            attempt_id=attempt_id,
            question_id=question_id,
            selected_option=selected_option,
        )
        db.add(new_answer)

    db.commit()

    return {
        "message": "Answer saved successfully",
        "exam_id": exam_id,
        "attempt_id": attempt_id,
        "question_id": question_id,
        "selected_option": selected_option,
    }


@app.post(
    "/api/v1/exams/{exam_id}/attempts/{attempt_id}/submit",
    response_model=ExamSubmitResponse,
)
def submit_exam(
    exam_id: int,
    attempt_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    attempt = db.query(ExamAttempt).filter(
        ExamAttempt.id == attempt_id,
        ExamAttempt.exam_id == exam_id,
        ExamAttempt.student_id == current_user_id,
    ).first()

    if not attempt:
        raise HTTPException(status_code=404, detail="Attempt not found")

    if attempt.status != "in_progress":
        raise HTTPException(status_code=400, detail="Attempt is not in progress")

    if datetime.now(timezone.utc) >= attempt.deadline_at:
        attempt.status = "expired"
        db.commit()
        raise HTTPException(status_code=400, detail="Exam time has expired")

    exam_questions = db.query(ExamQuestion).filter(
        ExamQuestion.exam_id == exam_id
    ).all()

    score = 0.0

    for exam_question in exam_questions:
        question = db.query(Question).filter(
            Question.id == exam_question.question_id
        ).first()

        answer = db.query(AttemptAnswer).filter(
            AttemptAnswer.attempt_id == attempt_id,
            AttemptAnswer.question_id == exam_question.question_id,
        ).first()

        if answer:
            if answer.selected_option == question.correct_option:
                score += question.marks
            else:
                score -= question.negative_marks

    attempt.score = score
    attempt.status = "submitted"
    attempt.submitted_at = datetime.now(timezone.utc)
    db.commit()

    return ExamSubmitResponse(
        message="Exam submitted successfully",
        attempt_id=attempt_id,
        status=attempt.status,
        score=score,
    )


@app.get(
    "/api/v1/exams/{exam_id}/attempts/{attempt_id}/result",
    response_model=ExamResultResponse,
)
def get_exam_result(
    exam_id: int,
    attempt_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    attempt = db.query(ExamAttempt).filter(
        ExamAttempt.id == attempt_id,
        ExamAttempt.exam_id == exam_id,
        ExamAttempt.student_id == current_user_id,
    ).first()

    if not attempt:
        raise HTTPException(
            status_code=404,
            detail="Attempt not found",
        )

    if attempt.status != "submitted":
        raise HTTPException(
            status_code=400,
            detail="Result is available only after submission",
        )

    exam = db.query(Exam).filter(
        Exam.id == exam_id
    ).first()

    if not exam or not exam.results_released:
        raise HTTPException(
            status_code=403,
            detail="Exam results have not been released yet",
        )

    return ExamResultResponse(
        exam_id=exam_id,
        attempt_id=attempt_id,
        status=attempt.status,
        score=attempt.score,
        submitted_at=attempt.submitted_at,
    )

@app.get(
    "/api/v1/student/exams",
    response_model=list[ExamResponse],
)
def get_student_exams(
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    user = db.query(User).filter(
        User.id == current_user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    exams = db.query(Exam).filter(
        Exam.is_published == True
    ).all()

    return exams

@app.get("/api/v1/admin/exam-results")
def get_all_exam_results(
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(
        User.id == current_user_id
    ).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required",
        )

    attempts = db.query(ExamAttempt).filter(
        ExamAttempt.status == "submitted"
    ).all()

    results = []

    for attempt in attempts:
        results.append({
            "attempt_id": attempt.id,
            "exam_id": attempt.exam_id,
            "student_id": attempt.student_id,
            "status": attempt.status,
            "score": attempt.score,
            "submitted_at": attempt.submitted_at,
        })

    return results

@app.patch("/api/v1/admin/exams/{exam_id}/release-results")
def release_exam_results(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(
        User.id == current_user_id
    ).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required",
        )

    exam = db.query(Exam).filter(
        Exam.id == exam_id
    ).first()

    if not exam:
        raise HTTPException(
            status_code=404,
            detail="Exam not found",
        )

    exam.results_released = True

    db.commit()
    db.refresh(exam)

    return {
        "message": "Exam results released successfully",
        "exam_id": exam.id,
        "results_released": exam.results_released,
    }
    
@app.patch("/api/v1/admin/exams/{exam_id}/unrelease-results")
def unrelease_exam_results(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(
        User.id == current_user_id
    ).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required",
        )

    exam = db.query(Exam).filter(
        Exam.id == exam_id
    ).first()

    if not exam:
        raise HTTPException(
            status_code=404,
            detail="Exam not found",
        )

    exam.results_released = False

    db.commit()
    db.refresh(exam)

    return {
        "message": "Exam results withheld successfully",
        "exam_id": exam.id,
        "results_released": exam.results_released,
    }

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
    question.difficulty = question_data.difficulty

    db.commit()
    db.refresh(question)

    return question


@app.post("/api/v1/exams", response_model=ExamResponse, status_code=201)
def create_exam(
    exam_data: ExamCreate,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(User.id == current_user_id).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only admins can create exams",
        )

    topic = db.query(Topic).filter(Topic.id == exam_data.topic_id).first()

    if not topic:
        raise HTTPException(
            status_code=404,
            detail="Topic not found",
        )

    new_exam = Exam(
        title=exam_data.title,
        topic_id=exam_data.topic_id,
        duration_minutes=exam_data.duration_minutes,
        total_marks=exam_data.total_marks,
        created_by=current_user_id,
    )

    db.add(new_exam)
    db.commit()
    db.refresh(new_exam)

    return new_exam

@app.get("/api/v1/exams", response_model=list[ExamResponse])
def get_exams(db: Session = Depends(get_db)):
    exams = db.query(Exam).all()
    return exams


@app.patch("/api/v1/exams/{exam_id}/publish", response_model=ExamResponse)
def publish_exam(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(User.id == current_user_id).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only admins can publish exams",
        )

    exam = db.query(Exam).filter(Exam.id == exam_id).first()

    if not exam:
        raise HTTPException(
            status_code=404,
            detail="Exam not found",
        )

    exam.is_published = True

    db.commit()
    db.refresh(exam)

    return exam

@app.post(
    "/api/v1/exams/{exam_id}/questions",
    response_model=ExamQuestionResponse,
    status_code=201,
)
def assign_question_to_exam(
    exam_id: int,
    assignment: ExamQuestionCreate,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(
        User.id == current_user_id
    ).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only admins can assign questions",
        )

    exam = db.query(Exam).filter(
        Exam.id == exam_id
    ).first()

    if not exam:
        raise HTTPException(
            status_code=404,
            detail="Exam not found",
        )

    if exam.is_published:
        raise HTTPException(
            status_code=400,
            detail="Cannot add questions to a published exam",
        )

    question = db.query(Question).filter(
        Question.id == assignment.question_id,
        Question.is_active == True,
    ).first()

    if not question:
        raise HTTPException(
            status_code=404,
            detail="Active question not found",
        )

    existing = db.query(ExamQuestion).filter(
        ExamQuestion.exam_id == exam_id,
        ExamQuestion.question_id == assignment.question_id,
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Question is already assigned to this exam",
        )

    new_assignment = ExamQuestion(
        exam_id=exam_id,
        question_id=assignment.question_id,
        question_order=assignment.question_order,
    )

    db.add(new_assignment)
    db.flush()

    total_marks = db.query(
        Question.marks
    ).join(
        ExamQuestion,
        ExamQuestion.question_id == Question.id,
    ).filter(
        ExamQuestion.exam_id == exam_id,
    ).all()

    exam.total_marks = sum(mark[0] for mark in total_marks)

    db.commit()
    db.refresh(new_assignment)
    db.refresh(exam)

    return new_assignment

@app.post("/api/v1/exams/{exam_id}/select-by-difficulty")
def select_questions_by_difficulty(
    exam_id: int,
    selection: DifficultySelection,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(
        User.id == current_user_id
    ).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only admins can select exam questions",
        )

    exam = db.query(Exam).filter(
        Exam.id == exam_id
    ).first()

    if not exam:
        raise HTTPException(
            status_code=404,
            detail="Exam not found",
        )

    if exam.is_published:
        raise HTTPException(
            status_code=400,
            detail="Cannot add questions to a published exam",
        )

    already_assigned_ids = db.query(
        ExamQuestion.question_id
    ).filter(
        ExamQuestion.exam_id == exam_id
    ).all()

    assigned_ids = [
        item[0] for item in already_assigned_ids
    ]

    available_questions = db.query(Question).filter(
        Question.topic_id == exam.topic_id,
        Question.difficulty == selection.difficulty,
        Question.is_active == True,
        Question.id.notin_(assigned_ids),
    ).all()

    if len(available_questions) < selection.count:
        raise HTTPException(
            status_code=400,
            detail="Not enough available questions for this difficulty",
        )

    import random

    selected_questions = random.sample(
        available_questions,
        selection.count,
    )

    current_order = db.query(ExamQuestion).filter(
        ExamQuestion.exam_id == exam_id
    ).count()

    for index, question in enumerate(
        selected_questions,
        start=1,
    ):
        assignment = ExamQuestion(
            exam_id=exam_id,
            question_id=question.id,
            question_order=current_order + index,
        )

        db.add(assignment)

    db.flush()

  
    total_marks = db.query(
        Question.marks
    ).join(
        ExamQuestion,
        ExamQuestion.question_id == Question.id,
    ).filter(
        ExamQuestion.exam_id == exam_id,
    ).all()

    exam.total_marks = sum(
        mark[0] for mark in total_marks
    )

    db.commit()
    db.refresh(exam)

    return {
        "message": "Questions selected successfully",
        "exam_id": exam_id,
        "difficulty": selection.difficulty,
        "selected_count": len(selected_questions),
        "question_ids": [
            question.id for question in selected_questions
        ],
        "total_marks": exam.total_marks,
    }

@app.post("/api/v1/exams/{exam_id}/start")
def start_exam(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    exam = db.query(Exam).filter(
        Exam.id == exam_id,
        Exam.is_published == True
    ).first()

    if not exam:
        raise HTTPException(
            status_code=404,
            detail="Published exam not found"
        )

    existing_attempt = db.query(ExamAttempt).filter(
        ExamAttempt.exam_id == exam_id,
        ExamAttempt.student_id == current_user_id,
        ExamAttempt.status == "in_progress"
    ).first()

    if existing_attempt:
        if datetime.now(timezone.utc) >= existing_attempt.deadline_at:
            existing_attempt.status = "expired"
            db.commit()

            raise HTTPException(
                status_code=400,
                detail="Exam time has expired"
            )
        return {
            "attempt_id": existing_attempt.id,
            "exam_id": exam.id,
            "started_at": existing_attempt.started_at,
            "deadline_at": existing_attempt.deadline_at,
            "status": existing_attempt.status
        }

    started_at = datetime.now(timezone.utc)
    deadline_at = started_at + timedelta(
        minutes=exam.duration_minutes
    )

    attempt = ExamAttempt(
        exam_id=exam_id,
        student_id=current_user_id,
        started_at=started_at,
        deadline_at=deadline_at,
        status="in_progress"
    )

    db.add(attempt)
    db.commit()
    db.refresh(attempt)

    return {
        "attempt_id": attempt.id,
        "exam_id": exam.id,
        "started_at": attempt.started_at,
        "deadline_at": attempt.deadline_at,
        "status": attempt.status
    }
    

@app.get("/api/v1/exams/{exam_id}/attempts/{attempt_id}/questions")
def get_attempt_questions(
    exam_id: int,
    attempt_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    attempt = db.query(ExamAttempt).filter(
        ExamAttempt.id == attempt_id,
        ExamAttempt.exam_id == exam_id,
        ExamAttempt.student_id == current_user_id,
    ).first()

    if not attempt:
        raise HTTPException(
            status_code=404,
            detail="Exam attempt not found"
        )

    if attempt.status != "in_progress":
        raise HTTPException(
            status_code=400,
            detail="This exam attempt is not active"
        )

    if datetime.now(timezone.utc) >= attempt.deadline_at:
        attempt.status = "expired"
        db.commit()

        raise HTTPException(
            status_code=400,
            detail="Exam time has expired"
        )

    exam_questions = db.query(ExamQuestion).filter(
        ExamQuestion.exam_id == exam_id
    ).order_by(ExamQuestion.question_order).all()

    result = []

    for item in exam_questions:
        question = db.query(Question).filter(
            Question.id == item.question_id,
            Question.is_active == True
        ).first()

        if question:
            result.append({
                "question_id": question.id,
                "question_order": item.question_order,
                "question_text": question.question_text,
                "option_a": question.option_a,
                "option_b": question.option_b,
                "option_c": question.option_c,
                "option_d": question.option_d,
                "marks": question.marks,
                "negative_marks": question.negative_marks,
            })

    return result

@app.post("/api/v1/exams/{exam_id}/attempts/{attempt_id}/answers")
def save_exam_answer(
    exam_id: int,
    attempt_id: int,
    answer_data: dict,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    attempt = db.query(ExamAttempt).filter(
        ExamAttempt.id == attempt_id,
        ExamAttempt.exam_id == exam_id,
        ExamAttempt.student_id == current_user_id,
    ).first()

    if not attempt:
        raise HTTPException(status_code=404, detail="Attempt not found")

    if attempt.status != "in_progress":
        raise HTTPException(status_code=400, detail="Attempt is not in progress")

    if datetime.now(timezone.utc) >= attempt.deadline_at:
        attempt.status = "expired"
        db.commit()
        raise HTTPException(status_code=400, detail="Exam time has expired")

    question_id = answer_data.get("question_id")
    selected_option = answer_data.get("selected_option")

    if selected_option not in ["A", "B", "C", "D"]:
        raise HTTPException(
            status_code=400,
            detail="Selected option must be A, B, C, or D",
        )

    assigned_question = db.query(ExamQuestion).filter(
        ExamQuestion.exam_id == exam_id,
        ExamQuestion.question_id == question_id,
    ).first()

    if not assigned_question:
        raise HTTPException(
            status_code=400,
            detail="Question is not assigned to this exam",
        )

    existing_answer = db.query(AttemptAnswer).filter(
        AttemptAnswer.attempt_id == attempt_id,
        AttemptAnswer.question_id == question_id,
    ).first()

    if existing_answer:
        existing_answer.selected_option = selected_option
    else:
        new_answer = AttemptAnswer(
            attempt_id=attempt_id,
            question_id=question_id,
            selected_option=selected_option,
        )
        db.add(new_answer)

    db.commit()

    return {
        "message": "Answer saved successfully",
        "exam_id": exam_id,
        "attempt_id": attempt_id,
        "question_id": question_id,
        "selected_option": selected_option,
    }


@app.post(
    "/api/v1/exams/{exam_id}/attempts/{attempt_id}/submit",
    response_model=ExamSubmitResponse,
)
def submit_exam(
    exam_id: int,
    attempt_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    attempt = db.query(ExamAttempt).filter(
        ExamAttempt.id == attempt_id,
        ExamAttempt.exam_id == exam_id,
        ExamAttempt.student_id == current_user_id,
    ).first()

    if not attempt:
        raise HTTPException(status_code=404, detail="Attempt not found")

    if attempt.status != "in_progress":
        raise HTTPException(status_code=400, detail="Attempt is not in progress")

    if datetime.now(timezone.utc) >= attempt.deadline_at:
        attempt.status = "expired"
        db.commit()
        raise HTTPException(status_code=400, detail="Exam time has expired")

    exam_questions = db.query(ExamQuestion).filter(
        ExamQuestion.exam_id == exam_id
    ).all()

    score = 0.0

    for exam_question in exam_questions:
        question = db.query(Question).filter(
            Question.id == exam_question.question_id
        ).first()

        answer = db.query(AttemptAnswer).filter(
            AttemptAnswer.attempt_id == attempt_id,
            AttemptAnswer.question_id == exam_question.question_id,
        ).first()

        if answer:
            if answer.selected_option == question.correct_option:
                score += question.marks
            else:
                score -= question.negative_marks

    attempt.score = score
    attempt.status = "submitted"
    attempt.submitted_at = datetime.now(timezone.utc)
    db.commit()

    return ExamSubmitResponse(
        message="Exam submitted successfully",
        attempt_id=attempt_id,
        status=attempt.status,
        score=score,
    )


@app.get(
    "/api/v1/exams/{exam_id}/attempts/{attempt_id}/result",
    response_model=ExamResultResponse,
)
def get_exam_result(
    exam_id: int,
    attempt_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    attempt = db.query(ExamAttempt).filter(
        ExamAttempt.id == attempt_id,
        ExamAttempt.exam_id == exam_id,
        ExamAttempt.student_id == current_user_id,
    ).first()

    if not attempt:
        raise HTTPException(
            status_code=404,
            detail="Attempt not found",
        )

    if attempt.status != "submitted":
        raise HTTPException(
            status_code=400,
            detail="Result is available only after submission",
        )

    exam = db.query(Exam).filter(
        Exam.id == exam_id
    ).first()

    if not exam or not exam.results_released:
        raise HTTPException(
            status_code=403,
            detail="Exam results have not been released yet",
        )

    return ExamResultResponse(
        exam_id=exam_id,
        attempt_id=attempt_id,
        status=attempt.status,
        score=attempt.score,
        submitted_at=attempt.submitted_at,
    )

@app.get(
    "/api/v1/student/exams",
    response_model=list[ExamResponse],
)
def get_student_exams(
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    user = db.query(User).filter(
        User.id == current_user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    exams = db.query(Exam).filter(
        Exam.is_published == True
    ).all()

    return exams

@app.get("/api/v1/admin/exam-results")
def get_all_exam_results(
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(
        User.id == current_user_id
    ).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required",
        )

    attempts = db.query(ExamAttempt).filter(
        ExamAttempt.status == "submitted"
    ).all()

    results = []

    for attempt in attempts:
        results.append({
            "attempt_id": attempt.id,
            "exam_id": attempt.exam_id,
            "student_id": attempt.student_id,
            "status": attempt.status,
            "score": attempt.score,
            "submitted_at": attempt.submitted_at,
        })

    return results

@app.patch("/api/v1/admin/exams/{exam_id}/release-results")
def release_exam_results(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(
        User.id == current_user_id
    ).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required",
        )

    exam = db.query(Exam).filter(
        Exam.id == exam_id
    ).first()

    if not exam:
        raise HTTPException(
            status_code=404,
            detail="Exam not found",
        )

    exam.results_released = True

    db.commit()
    db.refresh(exam)

    return {
        "message": "Exam results released successfully",
        "exam_id": exam.id,
        "results_released": exam.results_released,
    }
    
@app.patch("/api/v1/admin/exams/{exam_id}/unrelease-results")
def unrelease_exam_results(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user_id),
):
    admin = db.query(User).filter(
        User.id == current_user_id
    ).first()

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required",
        )

    exam = db.query(Exam).filter(
        Exam.id == exam_id
    ).first()

    if not exam:
        raise HTTPException(
            status_code=404,
            detail="Exam not found",
        )

    exam.results_released = False

    db.commit()
    db.refresh(exam)

    return {
        "message": "Exam results withheld successfully",
        "exam_id": exam.id,
        "results_released": exam.results_released,
    }