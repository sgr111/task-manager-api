from sqlalchemy.orm import Session
from app.models.task_model import TaskModel
from app.schemas.task import TaskCreate

def create_task(db: Session, task: TaskCreate):
    db_task = TaskModel(**task.model_dump())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def get_all_tasks(db: Session):
    return db.query(TaskModel).all()

def get_task_by_id(db: Session, task_id: int):
    return db.query(TaskModel).filter(TaskModel.id == task_id).first()

def update_task(db: Session, task_id: int, updated_task: TaskCreate):
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not task:
        return None

    for key, value in updated_task.model_dump().items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, task_id: int):
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not task:
        return None

    db.delete(task)
    db.commit()
    return task





# from typing import List, Optional
# from app.schemas.task import Task

# def create_task(db: List[Task], task: Task) -> Task:
#     db.append(task)
#     return task

# def get_all_tasks(db: List[Task]) -> List[Task]:
#     return db

# def get_task_by_id(db: List[Task], task_id: int) -> Optional[Task]:
#     for task in db:
#         if task.id == task_id:
#             return task
#     return None

# def update_task(db: List[Task], task_id: int, updated_task: Task) -> Optional[Task]:
#     for index, task in enumerate(db):
#         if task.id == task_id:
#             db[index] = updated_task
#             return updated_task
#     return None

# def delete_task(db: List[Task], task_id: int) -> Optional[Task]:
#     for index, task in enumerate(db):
#         if task.id == task_id:
#             return db.pop(index)
#     return None