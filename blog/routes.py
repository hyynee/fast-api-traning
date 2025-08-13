from fastapi import APIRouter, HTTPException, Query,Depends,status
from fastapi.responses import JSONResponse,Response
from database import SessionLocal
from sqlalchemy.orm import Session
from models.blog_models import Blog as BlogModel
from sqlalchemy import asc, desc
from typing import Optional
from database import get_db
from schemas import blog_schemas as schemas
from schemas import user_schemas as user_schemas
from respository import blog as blog_repo
from auth import oauth2

router = APIRouter(tags=["BLOG"])


@router.post("/blog", response_model=schemas.Blog, status_code=status.HTTP_201_CREATED)
async def create_blog(blog: schemas.BlogCreate, db: Session = Depends(get_db), current_user: user_schemas.User = Depends(oauth2.get_current_user)):
    return blog_repo.create_blog(db=db, blog=blog, current_user=current_user)


@router.get("/blog", response_model=schemas.BlogList, status_code=status.HTTP_200_OK)
async def list_blogs(
    skip: int = 0,
    limit: int = 10,
    search: str = None,
    author: str = None,
    sort_by: str = None,
    sort_order: str = None,
    db: Session = Depends(get_db),
    get_current_user: user_schemas.User = Depends(oauth2.get_current_user)
):
    return  blog_repo.get_all(
        db=db, skip=skip, limit=limit,
        search=search, author=author,
        sort_by=sort_by, sort_order=sort_order,
        current_user=get_current_user
    )


@router.get("/blog/{blog_id}", response_model=schemas.ShowBlog, status_code=status.HTTP_200_OK)
async def get_blog(blog_id: str, db: Session = Depends(get_db)):
    return blog_repo.get_blog_by_id(db=db, blog_id=blog_id)


@router.put("/blog/{blog_id}", response_model=schemas.Blog, status_code=status.HTTP_200_OK)
async def update_blog(blog_id: str, blog: schemas.BlogUpdate, db: Session = Depends(get_db)):
    return blog_repo.update_blog(db=db, blog_id=blog_id, blog=blog)

@router.delete("/blog/{blog_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_blog(blog_id: str, db: Session = Depends(get_db)):
    return blog_repo.delete_blog(db=db, blog_id=blog_id)