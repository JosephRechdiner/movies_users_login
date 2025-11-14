from fastapi import FastAPI, HTTPException
from routers.register import register_router

app = FastAPI()
app.include_router(register_router, prefix="/auth")
