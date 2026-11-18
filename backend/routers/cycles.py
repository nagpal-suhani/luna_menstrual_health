'''
cycles.py -> cycle CRUD and /cycles/current FASTAPI Router
'''
from fastapi import Depends, Response, status, HTTPException, APIRouter
from typing import List, Optional
#from sqlalchemy.orm import Session
#from collections.abc import AsyncGenerator
#from backend.database import AsyncSessionLocal
from models.cycle import Cycle
from .. import schemas, models 

# Create an APIRouter for cycles with a common prefix and tag
router = APIRouter(
    prefix="/cyle",  # All routes will start with '/cycle'
    tags=['Cycles']  # Group the routes under 'Posts' for documentation
)

@router.get("", reponse_model=List[schemas.CycleOut])
def get_cycles():
    return 