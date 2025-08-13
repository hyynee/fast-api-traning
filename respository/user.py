from fastapi import APIRouter, HTTPException, Query,Depends,status
from fastapi.responses import JSONResponse,Response
from database import SessionLocal
from sqlalchemy.orm import Session
from schemas import user_schemas as schemas
from models.user_models import User as UserModel
from sqlalchemy import asc, desc
from typing import Optional
from schemas.user_schemas import hash_password
from database import get_db



async def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = UserModel(
    username=user.username,
    email=user.email,
    password=hash_password(user.password),  
    is_active=user.is_active
)
    existing_user_username = db.query(UserModel).filter(
        (UserModel.username == user.username) 
    ).first()
    if existing_user_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists"
        )
    existing_user_email = db.query(UserModel).filter(
        (UserModel.email == user.email)
    ).first()
    if existing_user_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

async def list_users(
   skip: int = 0, limit: int = 10, 
    search: Optional[str] = None,
    author: Optional[str] = None,
    sort_by: Optional[str] = None,
    sort_order: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(UserModel)
    if search:
        query = query.filter(UserModel.username.ilike(f"%{search}%"))
    if author:
        query = query.filter(UserModel.email.ilike(f"%{author}%"))
    if sort_by in ["username", "email", "created_at", "updated_at"]:  
        sort_column = getattr(UserModel, sort_by)
        query = query.order_by(asc(sort_column) if sort_order == "asc" else desc(sort_column))
    
    total = query.count()
    users = query.offset(skip).limit(limit).all()
    
    return {
        "total": total,
        "users": users
    }

async def get_user_by_id(user_id: str, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user

async def update_user(user_id: str, user: schemas.UserUpdate, db: Session = Depends(get_db)):
    existing_user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not existing_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    for key, value in user.dict(exclude_unset=True).items():
        setattr(existing_user, key, value)
    
    if user.password:
        existing_user.password = hash_password(user.password)
    
    db.commit()
    db.refresh(existing_user)
    return 


async def delete_user(user_id: str, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    user.is_active = False
    db.commit()
    return True