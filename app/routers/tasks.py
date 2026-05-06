from fastapi import APIRouter, Path, HTTPException
from starlette import status

from app.database import db_dependency
from app import crud
from app.schemas import TaskCreate, TaskUpdate


router = APIRouter()


@router.get("/tasks", status_code=status.HTTP_200_OK)
def read_task(db: db_dependency):
    return crud.get_all(db)


@router.get("/tasks/{task_id}", status_code=status.HTTP_200_OK)
def read_task_by_id(db: db_dependency, task_id: int = Path(gt=0)):
    task_db = crud.get_task_by_id(db, task_id)

    if task_db is None:
        raise HTTPException(status_code=404, detail="Task not found!")

    return task_db


@router.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(db: db_dependency, creation_data: TaskCreate):

    create_task_db = crud.post_task(db, creation_data)

    return create_task_db


@router.put("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def put_task(db: db_dependency, updating_data: TaskUpdate, task_id: int = Path(gt=0)):
    
    updated_task_db = crud.update_task(db, updating_data, task_id)
    
    if updated_task_db is None:
        raise HTTPException(status_code=404, detail="Task not found!")

    return updated_task_db


@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def erase_task(db: db_dependency, task_id: int = Path(gt=0)):

    deleted_task_from_db = crud.delete_task(db, task_id)

    if deleted_task_from_db is None:
        raise HTTPException(status_code=404, detail="Task not found!")

    return deleted_task_from_db