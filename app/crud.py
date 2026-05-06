from sqlalchemy.orm import Session
from fastapi import Path

from app import models


def get_all(db: Session):
   return db.query(models.Task).all()


def get_task_by_id(db: Session, task_id: int = Path(gt=0)):

    task = db.query(models.Task).filter(task_id == models.Task.id).first()



