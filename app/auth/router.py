from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
from app.database import get_db
from app.auth.schemas import UserLogin, SessionResponse
from app.auth import service

router = APIRouter(prefix="/api/auth", tags=["Auth"])

@router.post("/login", response_model=SessionResponse)
def login(user_data: UserLogin, response: Response, db: Session = Depends(get_db)):
    user = service.authenticate_user(db, email=user_data.email, password=user_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный email или пароль"
        )
    
    token = service.create_session(db, user_id=user.id)
    
    response.set_cookie(
        key="session_token", 
        value=token, 
        httponly=True, 
        max_age=86400, 
        samesite="lax"
    )
    
    return {"token": token}