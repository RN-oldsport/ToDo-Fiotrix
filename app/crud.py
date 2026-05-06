from sqlalchemy.orm import Session
from fastapi import Path

from app import models
from app.schemas import TaskRequest


def get_all(db: Session):
   return db.query(models.Task).all()


def get_task_by_id(db: Session, task_id: int = Path(gt=0)):

    task = db.query(models.Task).filter(task_id == models.Task.id).first()


def post_task(db: Session, creation_data: TaskRequest):
    new_task = models.Task(**creation_data.model_dump())

    db.add(new_task)
    db.commit()
