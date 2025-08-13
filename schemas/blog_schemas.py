from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from typing import List
from schemas.shared_schemas import UserShow



class Blog(BaseModel):
    id: Optional[str] = None
    name: str
    author: str
    is_active: Optional[bool] = False
    url: Optional[str] = None 
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    class Config:
         from_attributes = True


class ShowBlog(BaseModel):
    name: str
    creator: UserShow
    class Config:
        from_attributes = True

class BlogCreate(BaseModel):
    name: str
    url: Optional[str] = None
    content: Optional[str] = None

class BlogList(BaseModel):
    total: int
    blogs: List[Blog]
    class Config:
        from_attributes = True

class BlogUpdate(BaseModel):
    name: Optional[str]
    author: Optional[str]
    is_active: Optional[bool]
    url: Optional[str]
    