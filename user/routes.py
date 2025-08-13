from fastapi import APIRouter, HTTPException, Query,Depends,status
from fastapi.responses import JSONResponse,Response
from database import SessionLocal
from sqlalchemy.orm import Session
from models.user_models import User as UserModel
from sqlalchemy import asc, desc
from typing import Optional
from schemas import user_schemas as schemas
from schemas.user_schemas import hash_password
from database import get_db
from respository import user as user_repo


router = APIRouter(tags=["USER"])


@router.post("/user", response_model=schemas.User, status_code=status.HTTP_201_CREATED)
async def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = UserModel(
    username=user.username,
    email=user.email,
    password=user.password,  
    is_active=user.is_active
)   
    return await user_repo.create_user(user=new_user, db=db)
    

@router.get("/users", response_model=schemas.UserList)
async def list_users(
   skip: int = 0, limit: int = 10, 
    search: Optional[str] = None,
    author: Optional[str] = None,
    sort_by: Optional[str] = None,
    sort_order: Optional[str] = None,
    db: Session = Depends(get_db)
):
    return await user_repo.list_users(
        db=db, skip=skip, limit=limit,
        search=search, author=author,
        sort_by=sort_by, sort_order=sort_order
    )

@router.get("/user/{user_id}", response_model=schemas.UserShow)
async def get_user_by_id(user_id: str, db: Session = Depends(get_db)):
    return await user_repo.get_user_by_id(db=db, user_id=user_id)


@router.put("/user/{user_id}", response_model=schemas.User)
async def update_user(user_id: str, user: schemas.UserUpdate, db: Session = Depends(get_db)):
    return await user_repo.update_user(db=db, user_id=user_id, user=user)

@router.delete("/user/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: str, db: Session = Depends(get_db)):
    return await user_repo.delete_user(db=db, user_id=user_id)