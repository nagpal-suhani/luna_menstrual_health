'''
user.py -> UserCreate, UserRead, ProfileUpdate 
'''

from fastapi import Body, Depends, FastAPI, Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session 
from collections.abc import AsyncGenerator
from ..database import AsyncSessionLocal, get_db
from models.user import User
from models.cycle import Cycle
from .. import utils, models, schemas

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("", status_code=status.HTTP_201_CREATED, response_model = schemas.UserResponse)
async def create_user(user: schemas.UserCreate, name: str, email: str, age: int, db: Session = Depends(get_db)):
    #hash password over here
    hashed_password = utils.hash_password(user.password)
    user.password = hashed_password
    db_user = User(name=name, email=email, age=age)
    db.add(db_user)
    db.commit
    db.refresh(db_user)
    return db_user

@router.get("/{id}, response_model= schemas.UserResponse")
async def get_user(user: schemas.UserResponse, db: Session = Depends(get_db)):
    return {"getting all users.."}