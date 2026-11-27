import secrets
import hashlib
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.users.models import User
from app.auth.models import AuthSession
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user

def create_session(db: Session, user_id: int):
    raw_token = secrets.token_urlsafe(32)
    
    token_hash = hashlib.sha256(raw_token.encode()).hexdigest()
    
    expires_at = datetime.utcnow() + timedelta(hours=24)
    
    db_session = AuthSession(
        user_id=user_id,
        token_hash=token_hash,
        expires_at=expires_at
    )
    db.add(db_session)
    db.commit()
    
    return raw_token