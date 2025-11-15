from pydantic import BaseModel
from typing import Optional
from fastapi import FastAPI

class RegisterUser(BaseModel):
    username: str
    password: str

class LoginUser(BaseModel):
    username: str
    password: str

class MovieResponse(BaseModel):
    id: int
    title : str
    watched : bool
    description : Optional[str] = None

    class Cofig:
        orm_mode = True

class CreateMovie(BaseModel):
    title : str
    watched : bool = False
    description : Optional[str] = None

