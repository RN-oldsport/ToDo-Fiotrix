import datetime

from sqlalchemy import Column,Integer, String, Boolean, DateTime

from app.database import Base


class Task(Base):
    __tablename__ = "Tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    is_completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.now)

    # Is default=datetime.datetime.now okay?
