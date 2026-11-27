from pydantic import BaseModel, EmailStr

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class SessionResponse(BaseModel):
    token: str
    message: str = "Успешный вход"