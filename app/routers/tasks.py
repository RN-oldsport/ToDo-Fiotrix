from fastapi import APIRouter, Path, HTTPException
from starlette import status

from app.database import db_dependency
from app import crud


router = APIRouter()


@router.get("/tasks", status_code=status.HTTP_200_OK)
def read_task(db: db_dependency):
    return crud.get_all(db)


@router.get("tasks/{task_id}", status_code=status.HTTP_200_OK)
def read_task_by_id(db: db_dependency, task_id: int = Path(gt=0)):
    db_task = crud.get_task_by_id(db, task_id)

    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found!")

    return db_task


