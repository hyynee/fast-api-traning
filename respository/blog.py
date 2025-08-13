# blog/repository.py
from sqlalchemy.orm import Session
from models.blog_models import Blog as BlogModel
from schemas.blog_schemas import BlogCreate, BlogUpdate
from sqlalchemy import asc, desc
from typing import Optional
from schemas.user_schemas import User

def get_all(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    search: Optional[str] = None,
    author: Optional[str] = None,
    sort_by: Optional[str] = None,
    sort_order: Optional[str] = None,
    current_user: User = None,
):
    query = db.query(BlogModel)
    if search:
        query = query.filter(BlogModel.name.ilike(f"%{search}%"))
    if author:
        query = query.filter(BlogModel.author.ilike(f"%{author}%"))
    if sort_by in ["name", "author", "created_at", "updated_at"]:
        sort_column = getattr(BlogModel, sort_by)
        query = query.order_by(asc(sort_column) if sort_order == "asc" else desc(sort_column))
    
    total = query.count()
    blogs = query.offset(skip).limit(limit).all()

    return {"total": total, "blogs": blogs}


def create_blog(db: Session, blog: BlogCreate, current_user: User):
    blog_data = blog.dict()
    print(f"Current user: {current_user}")
    blog_data["author"] = current_user.username 
    blog_data["user_id"] = current_user.user_id      
    blog_data["is_active"] = True                
    
    db_blog = BlogModel(**blog_data)
    db.add(db_blog)
    db.commit()
    db.refresh(db_blog)
    return db_blog


def get_blog_by_id(db: Session, blog_id: str):
    return db.query(BlogModel).filter(BlogModel.id == blog_id).first()


def update_blog(db: Session, blog_id: str, blog: BlogUpdate):
    db_blog = db.query(BlogModel).filter(BlogModel.id == blog_id).first()
    if not db_blog:
        return None
    for key, value in blog.dict(exclude_unset=True).items():
        setattr(db_blog, key, value)
    db.commit()
    db.refresh(db_blog)
    return db_blog


def delete_blog(db: Session, blog_id: str):
    blog = db.query(BlogModel).filter(BlogModel.id == blog_id).first()
    if not blog:
        return None
    blog.is_active = False
    db.commit()
    return True
