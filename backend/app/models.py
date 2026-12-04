from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime
from backend.app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    phone = Column(String(255), nullable=True)
    hashed_password = Column(String(255), nullable=False)

    role = Column(String(20), nullable=False, default="user")


class Topic(Base):
    __tablename__ = "topics"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False, index=True)


class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)

    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=False)

    question_text = Column(Text, nullable=False)

    option_a = Column(String(255), nullable=False)
    option_b = Column(String(255), nullable=False)
    option_c = Column(String(255), nullable=False)
    option_d = Column(String(255), nullable=False)

    correct_option = Column(String(1), nullable=False)
    marks = Column(Integer, nullable=False, default=1)
    negative_marks = Column(Integer, nullable=False, default=0)

    difficulty = Column(
        String(20),
        nullable=False,
        default="medium",
    )

    is_active = Column(Boolean, nullable=False, default=True)
    
class Exam(Base):
    __tablename__ = "exams"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)

    topic_id = Column(
        Integer,
        ForeignKey("topics.id"),
        nullable=False,
    )

    duration_minutes = Column(Integer, nullable=False)

    total_marks = Column(
        Integer,
        nullable=False,
        default=0,
    )

    is_published = Column(
        Boolean,
        nullable=False,
        default=False,
    )

    results_released = Column(
        Boolean,
        nullable=False,
        default=False,
        server_default="false",
    )

    created_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
    )
    
class ExamQuestion(Base):
    __tablename__ = "exam_questions"

    id = Column(Integer, primary_key=True, index=True)

    exam_id = Column(
        Integer,
        ForeignKey("exams.id"),
        nullable=False,
    )

    question_id = Column(
        Integer,
        ForeignKey("questions.id"),
        nullable=False,
    )

    question_order = Column(Integer, nullable=False, default=0)

class ExamAttempt(Base):
    __tablename__ = "exam_attempts"

    id = Column(Integer, primary_key=True, index=True)

    exam_id = Column(Integer, ForeignKey("exams.id"), nullable=False)
    student_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    started_at = Column(DateTime(timezone=True), nullable=False)
    deadline_at = Column(DateTime(timezone=True), nullable=False)

    submitted_at = Column(DateTime(timezone=True), nullable=True)
    status = Column(String(20), nullable=False, default="in_progress")
    score = Column(Integer, nullable=False, default=0)
    
class AttemptAnswer(Base):
    __tablename__ = "attempt_answers"

    id = Column(Integer, primary_key=True, index=True)
    attempt_id = Column(Integer, ForeignKey("exam_attempts.id"), nullable=False)
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)
    selected_option = Column(String(1), nullable=False)
    

