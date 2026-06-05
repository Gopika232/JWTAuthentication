from pydantic import BaseModel, EmailStr , Field

class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str = Field(min_length=6,max_length=50)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    username: str
    email: EmailStr