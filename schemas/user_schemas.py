from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from typing import List
from passlib.context import CryptContext
from schemas.shared_schemas import ShowBlog


class User(BaseModel):
    id: Optional[str] = None
    username: str
    email: str
    password: str
    is_active: Optional[bool] = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    last_login: Optional[datetime] = None

    class Config:
        from_attributes = True

# hash password
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
def hash_password(password: str):
        hashedPassword = pwd_context.hash(password)
        return hashedPassword

def verify_password(plain_password, hashed_password):
    result = pwd_context.verify(plain_password, hashed_password)
    return result
class UserCreate(BaseModel):
    username: str
    email: str
    password: str
    is_active: Optional[bool] = True        

class UserList(BaseModel):
    total: int
    users: List[User]

    class Config:
        from_attributes = True
        
class UserUpdate(BaseModel):
    password: Optional[str] = None

    class Config:
        from_attributes = True
        
class UserShow(BaseModel):
    id: Optional[str]
    username: str
    email: str
    
    blogs: List[ShowBlog]

    class Config:
        from_attributes = True
        