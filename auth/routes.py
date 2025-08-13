from datetime import timedelta
from auth.token import create_access_token
from jwt.exceptions import InvalidTokenError
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models.user_models import User
from schemas.user_schemas import verify_password,UserShow
from schemas.token_schemas import Token
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from auth import token



router = APIRouter(tags=["AUTH"])


@router.post("/login", response_model=Token,status_code=status.HTTP_200_OK)
async def login(login_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == login_data.username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Username does not exist"
        )

    if not verify_password(login_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect password"
        )
    access_token = token.create_access_token(
        data={
        "sub": user.email,
        "user_id": user.id,  
        "username": user.username  
    }
    )
    print("data:", access_token)
    return Token(access_token=access_token, token_type="bearer")

# check role