# from pydantic import BaseModel, Field
# from typing import Optional
# from datetime import datetime

# class Task(BaseModel):
#     id: int
#     title: str = Field(..., min_length=3, max_length=50)
#     description: Optional[str] = None
#     completed: bool = False
#     created_at: datetime = datetime.now()


from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class TaskBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=50)
    description: Optional[str] = None
    completed: bool = False

class TaskCreate(TaskBase):
    pass

class Task(TaskBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True  # (ORM Mode)