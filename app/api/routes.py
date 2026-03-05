from fastapi import APIRouter, HTTPException, Depends, Query
from typing import Optional, List
from sqlalchemy.orm import Session
from app.schemas.task import Task, TaskCreate
from app.dependencies.database import get_db
from app.dependencies.auth import get_current_user, require_role
from app.services import task_service
from app.utils.security import decode_access_token, verify_password
from app.models.user_model import User
from app.services.user_service import authenticate_user, register_user
from app.schemas.user_schema import UserLogin, UserRegister


router = APIRouter()

@router.get("/")
def read_root():
    return {"message": "Welcome to my FastAPI app!"}

@router.post("/tasks", response_model=Task)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    return task_service.create_task(db, task)



@router.post("/register", status_code=201)
def register(user_data: UserRegister, db: Session = Depends(get_db)):
    
    # check if username already exists
    user = register_user(db, user_data.username, user_data.password)
    
    if user is None:
        raise HTTPException(
            status_code=400,
            detail="Username already taken"
        )
    
    return {
        "message": "User registered successfully",
        "user_id": user.id,
        "username": user.username
    }


@router.get("/tasks", response_model=List[Task])
def get_tasks(completed: Optional[bool] = Query(None), db: Session = Depends(get_db)):
    tasks = task_service.get_all_tasks(db)
    if completed is not None:
        return [t for t in tasks if t.completed == completed]
    return tasks

@router.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = task_service.get_task_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, updated_task: TaskCreate, db: Session = Depends(get_db)):
    task = task_service.update_task(db, task_id, updated_task)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.delete("/tasks/{task_id}", response_model=Task)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = task_service.delete_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

#adding login route for user authentication

from app.utils.security import create_access_token


# @router.post("/login")
# def login(user_data: UserLogin, db: Session = Depends(get_db)):
#     user = authenticate_user(db, user_data.username, user_data.password)
#     if not user:
#         raise HTTPException(status_code=401, detail="Invalid credentials")
    
#     access_token = create_access_token(data={"sub": user.username})
#     return {"access_token": access_token, "token_type": "bearer"}
# from app.utils.security import create_access_token, ctreate_refresh_token
# @router.post("/login")
# def login(user_data: UserLogin, db: Session = Depends(get_db)):
#     user =db.query(User).filter(User.username == user_data.username).first()

#     if not user or not verify_password(user_data.password, user.hashed_password):   
#          raise HTTPException(status_code=401, detail="Invalid credentials")
    
#     access_token = create_access_token(data={"sub": user.username})
#     refresh_token = ctreate_refresh_token(data={"sub": user.username})

#     return {"access_token": access_token,
#              "refresh_token": refresh_token,
#                "token_type": "bearer"
#             }


from fastapi.security import OAuth2PasswordRequestForm
from app.utils.security import create_access_token, create_refresh_token, decode_access_token


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):

    user = db.query(User).filter(User.username == form_data.username).first()

    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_access_token(data={"sub": user.username})
    refresh_token = create_refresh_token(data={"sub": user.username})

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


#created refresh endpoint to issue new access token using refresh token
from pydantic import BaseModel

class RefreshRequest(BaseModel):
    refresh_token: str

@router.post("/refresh")
def refresh_token(data: RefreshRequest):
    try:
        username = decode_access_token(data.refresh_token)
        new_access_token = create_access_token(data={"sub": username})
        return {"access_token": new_access_token, "token_type": "bearer"}
    except HTTPException:
        raise HTTPException(status_code=401, detail="Invalid refresh token")


#protect a router

@router.get("/protected")
def protected_route(current_user: User = Depends(get_current_user)):
    return {"message": f"Hello, {current_user.username}! This is a protected route."}

@router.delete("/delete-user")
def delete_user(current_user: User = Depends(require_role("admin"))):
    # logic to delete user
    return {"message": f"User {current_user.username} deleted successfully."}
    






# from fastapi import APIRouter, HTTPException, Query, Depends
# from typing import Optional, List
# from app.schemas.task import Task
# from app.dependencies.database import get_db
# from app.services import task_service

# router = APIRouter()

# @router.get("/")
# def read_root():
#     return {"message": "Welcome to Task Manager API"}

# @router.post("/tasks", status_code=201)
# def create_task(task: Task, db: List[Task] = Depends(get_db)):
#     created = task_service.create_task(db, task)
#     return {"message": "Task created successfully", "task": created}

# @router.get("/tasks")
# def get_tasks(
#     completed: Optional[bool] = Query(None),
#     db: List[Task] = Depends(get_db)
# ):
#     tasks = task_service.get_all_tasks(db)
#     if completed is not None:
#         return [task for task in tasks if task.completed == completed]
#     return tasks

# @router.get("/tasks/{task_id}")
# def get_task(task_id: int, db: List[Task] = Depends(get_db)):
#     task = task_service.get_task_by_id(db, task_id)
#     if not task:
#         raise HTTPException(status_code=404, detail="Task not found")
#     return task

# @router.put("/tasks/{task_id}")
# def update_task(task_id: int, updated_task: Task, db: List[Task] = Depends(get_db)):
#     task = task_service.update_task(db, task_id, updated_task)
#     if not task:
#         raise HTTPException(status_code=404, detail="Task not found")
#     return {"message": "Task updated", "task": task}

# @router.delete("/tasks/{task_id}")
# def delete_task(task_id: int, db: List[Task] = Depends(get_db)):
#     task = task_service.delete_task(db, task_id)
#     if not task:
#         raise HTTPException(status_code=404, detail="Task not found")
#     return {"message": "Task deleted", "task": task}