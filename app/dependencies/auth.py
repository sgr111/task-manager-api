from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dependencies.database import get_db
from app.models.user_model import User
from app.utils.security import oauth2_scheme, decode_access_token

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    username = decode_access_token(token)

    user = db.query(User).filter(User.username == username).first()

    if user is None:
        raise HTTPException(status_code=401, detail="User not found")

    return user

#get_current_user dependency to protect routes

#role xdependency to check user roles for authorization
def require_role(required_role: str):
    def role_checker(current_user: User = Depends(get_current_user)):
        if current_user.role != required_role:
            raise HTTPException(status_code=403, detail="Insufficient permissions")
        return current_user
    return role_checker