from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials, APIKeyCookie
from sqlalchemy.orm import Session
from datetime import datetime
import hashlib
from app.database import get_db
from app.auth.models import AuthSession
from app.users.models import User

security_bearer = HTTPBearer(auto_error=False)
security_cookie = APIKeyCookie(name="session_token", auto_error=False)

def get_current_session(
    db: Session = Depends(get_db),
    bearer: HTTPAuthorizationCredentials = Depends(security_bearer),
    cookie_token: str = Depends(security_cookie)
) -> AuthSession:
    
    token = None
    if bearer:
        token = bearer.credentials
    elif cookie_token:
        token = cookie_token
        
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Не предоставлен токен авторизации"
        )
    
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    session = db.query(AuthSession).filter(AuthSession.token_hash == token_hash).first()
    
    if not session:
        raise HTTPException(status_code=401, detail="Неверный токен")
        
    if session.expires_at < datetime.utcnow():
        raise HTTPException(status_code=401, detail="Срок действия токена истек")
        
    return session

def get_current_user(session: AuthSession = Depends(get_current_session)) -> User:
    return session.user