from passlib.hash import bcrypt
from jose import jwt, JWTError, exceptions
from datetime import datetime, timedelta
from fastapi import HTTPException, Header, Depends, Security
from app.database import get_session
from sqlalchemy.orm import Session
from app.models import User
from fastapi.security.api_key import APIKeyHeader



SECRET_KEY = "my_secret_key"
ALGORITHM = "HS256"


# HASHING THE PASSWORD

def hash_password(password: str) -> str:
    return bcrypt.hash(password[:72])

def verify_password(password: str, hashed_password: str) -> bool:
    return bcrypt.verify(password, hashed_password)


# CREATEING TOKEN AND VERIFY

def create_token(username: str):
    payload = {"sub": username, "exp": datetime.utcnow() + timedelta(hours=1)}
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token

def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Token issue")
    

# GETTING TOKEN FROM HEADER AND RETURNIN USER FOR OPERATIOS

api_key_header = APIKeyHeader(name="Authorization", auto_error=True)

def get_token_from_header(authorization: str = Security(api_key_header)):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid token header")
    token = authorization[len("Bearer "):]
    return token


def get_current_user(token: str = Depends(get_token_from_header), session: Session = Depends(get_session)):
    payload = verify_token(token)
    username = payload.get("sub")
    user = session.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user