from sqlalchemy.orm import Session

from app import models
from app.schemas import TaskCreate


def get_all(db: Session):
   return db.query(models.Task).all()


def get_task_by_id(db: Session, task_id: int):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    return task


def post_task(db: Session, creation_data: TaskCreate):
    new_db_task = models.Task(**creation_data.model_dump())

    db.add(new_db_task)
    db.commit()

    return new_db_task


def update_task(db: Session, task_id: int, updating_data: TaskCreate):

    db_task_to_be_updated = get_task_by_id(db, task_id)
    if db_task_to_be_updated is None:
        return None
    # Do we need a TaskUpdate? cause now it's only possible to give all fields mean updating

    for key, value in updating_data.model_dump().items():
        setattr(db_task_to_be_updated, key, value)

    db.add(db_task_to_be_updated)
    db.commit()
    db.refresh(db_task_to_be_updated)

    return db_task_to_be_updated
