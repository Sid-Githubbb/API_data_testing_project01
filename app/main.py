# app/main.py
#💡 No server start needed — tests will call this directly.
from fastapi import FastAPI
from app.routes.users import router as users_router
app = FastAPI()
app.include_router(users_router)
