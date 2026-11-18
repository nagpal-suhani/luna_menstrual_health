'''
user.py -> defines how user data is stored and represented in the database with sqlalchemy
'''
import datetime
import uuid
from sqlalchemy import Boolean, Column, DateTime, Integer, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from backend.database import Base



class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String)
    email = Column(String, nullable=False, unique=True, index=True)
    password = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.now)
    age = Column(Integer)
    is_active = Column(Boolean, default=True)


