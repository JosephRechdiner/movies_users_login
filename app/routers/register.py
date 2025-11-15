from app.schemas import RegisterUser
from app.database import get_session
from app.models import User
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.utils import hash_password


register_router = APIRouter()


@register_router.post("/register")
def register_route(user: RegisterUser, session: Session = Depends(get_session)):
    user_in_db = session.query(User).filter(User.username == user.username).first()

    if user_in_db:
        raise HTTPException(status_code=404, detail="Username already in used")
        
    hashed = hash_password(user.password)
    new_user = User(username=user.username, hashed_password=hashed)
    session.add(new_user)
    session.commit()

    return {"message": "User created successfully"}