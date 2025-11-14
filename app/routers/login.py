from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from schemas import LoginUser
from database import get_session

login_router = APIRouter()

@login_router.post("/login")
def login_route(user: LoginUser, session: Session = Depends(get_session)):
    pass