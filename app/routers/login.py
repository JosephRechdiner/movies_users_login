from fastapi import APIRouter, HTTPException, Depends 
from sqlalchemy.orm import Session
from app.schemas import LoginUser
from app.database import get_session
from app.models import User
from app.utils import verify_password, create_token


login_router = APIRouter()


@login_router.post("/login")
def login_route(user: LoginUser, session: Session = Depends(get_session)):
    user_in_database = session.query(User).filter(User.username == user.username).first()

    if not user_in_database:
        raise HTTPException(status_code=401, detail="User not found")
    
    if not verify_password(user.password, user_in_database.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_token(user.username)
    return {"access_token": token, "token_type": "bearer"}