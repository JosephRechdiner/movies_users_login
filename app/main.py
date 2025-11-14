from fastapi import FastAPI, HTTPException
from routers.register import register_router
from routers.login import login_route

app = FastAPI()
app.include_router(register_router, prefix="/auth")
app.include_router(login_route, prefix="/auth")