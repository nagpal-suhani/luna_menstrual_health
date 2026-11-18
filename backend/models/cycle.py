'''
cycle.py -> defines how cycle data is stored and represented in the database with sqlalchemy
'''
import datetime
import uuid
from sqlalchemy import Boolean, Column, DateTime, Integer, String, ForeignKey, Date
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from backend.database import Base
from user import User
from sqlalchemy.orm import relationship


class Cycle(Base):
    __tablename__ = "cycles"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID, ForeignKey("users.id", ondelete="CASCADE", nullable=False))  #tablename.columnname
    user = relationship("User") #with relationship i can use the User object and not just reference user id
    
    start_date = Column(Date)
    end_date = Column(Date)
    cycle_length = Column(Integer)
    period_length = Column(Integer)
    #is_irregular = Column(Boolean)
    #notes = Column(String)

  
