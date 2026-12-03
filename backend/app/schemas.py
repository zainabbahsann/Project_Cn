from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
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
    is_active: bool

    model_config = {"from_attributes": True}