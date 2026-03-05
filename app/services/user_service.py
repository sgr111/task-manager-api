from sqlalchemy.orm import Session
from app.models.user_model import User
from app.utils.security import verify_password
from app.utils.security import hash_password

def authenticate_user(db: Session, username: str, password: str):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


def register_user(db, username: str, password: str):
    # check if username already taken
    existing = db.query(User).filter(User.username == username).first()
    if existing:
        return None  # signals conflict to route
    
    new_user = User(
        username=username,
        hashed_password=hash_password(password),
        role="user"  # default role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user