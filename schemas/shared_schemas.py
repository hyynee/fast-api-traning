from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class ShowBlog(BaseModel):
    id: Optional[str]
    name: str
    author: str
    class Config:
        from_attributes = True
class UserShow(BaseModel):
    id: Optional[str]
    username: str
    email: str
    blogs: List[ShowBlog]
    class Config:
         from_attributes = True
