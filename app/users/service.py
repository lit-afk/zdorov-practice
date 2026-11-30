from sqlalchemy.orm import Session
from app.users.models import User
from app.users.schemas import UserCreate
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def create_user(db: Session, user: UserCreate):
    
    hashed_password = pwd_context.hash(user.password)
    
    db_user = User(
        email=user.email,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user_email(db: Session, user: User, new_email: str):
    user.email = new_email
    db.commit()
    db.refresh(user)
    return user