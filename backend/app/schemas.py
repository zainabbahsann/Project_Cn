from pydantic import BaseModel, EmailStr, Field,ConfigDict
from datetime import datetime


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    phone: str | None = Field(default=None, max_length=30)
    password: str = Field(min_length=8, max_length=128)
    
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str

    model_config = {"from_attributes": True}
    
class LoginRequest(BaseModel):
    username_or_email: str
    password: str
    
    
class PasswordChange(BaseModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)
    
class TopicCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)


class TopicResponse(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}

class QuestionCreate(BaseModel):
    topic_id: int
    question_text: str = Field(min_length=5)
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    correct_option: str = Field(pattern="^[A-D]$")
    marks: int = Field(default=1, ge=1)
    negative_marks: int = Field(default=0, ge=0)
    difficulty: str = Field(default="medium", pattern="^(easy|medium|hard)$")
    
    
class QuestionResponse(BaseModel):
    id: int
    topic_id: int
    question_text: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    correct_option: str
    marks: int
    negative_marks: int
    difficulty: str
    is_active: bool

    model_config = {"from_attributes": True}


class ExamCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    topic_id: int
    duration_minutes: int = Field(gt=0)
    total_marks: int = Field(default=0, ge=0)


class ExamResponse(BaseModel):
    id: int
    title: str
    topic_id: int
    duration_minutes: int
    total_marks: int
    is_published: bool
    created_by: int

    model_config = ConfigDict(from_attributes=True)
    
class DifficultySelection(BaseModel):
    difficulty: str = Field(
        pattern="^(easy|medium|hard)$"
    )
    count: int = Field(gt=0, le=100)
    

class ExamQuestionCreate(BaseModel):
    question_id: int
    question_order: int = Field(default=0, ge=0)


class ExamQuestionResponse(BaseModel):
    id: int
    exam_id: int
    question_id: int
    question_order: int

    model_config = ConfigDict(from_attributes=True)
    
class ExamSubmitResponse(BaseModel):
    message: str
    attempt_id: int
    status: str
    score: float
    
class ExamResultResponse(BaseModel):
    exam_id: int
    attempt_id: int
    status: str
    score: float
    submitted_at: datetime | None