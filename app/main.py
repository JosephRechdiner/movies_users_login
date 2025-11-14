from fastapi import FastAPI, HTTPException
from .routers.register import register_router
from .routers.login import login_router

app = FastAPI()
app.include_router(register_router, prefix="/auth")
app.include_router(login_router, prefix="/auth")

