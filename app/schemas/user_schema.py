from pydantic import BaseModel
from pydantic.config import ConfigDict

class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(UserBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

class UserRegister(BaseModel):
    username: str
    password: str

# class UserRegister(BaseModel):
#     username: str
#     email: EmailStr        # validates email format automatically
#     password: str