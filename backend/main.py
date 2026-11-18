from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from articles import schemas
from backend.database import get_db
from models.user import User
from routers import cycles, user
from schemas.user import UserCreate

app = FastAPI(title="Luna API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # tighten this in production
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"miss, please go to docs"}

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "luna-api"}



app.include_router(cycles.router)
app.include_router(user.router)



