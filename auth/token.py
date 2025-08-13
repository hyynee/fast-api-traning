from datetime import datetime, timedelta, timezone
import jwt
from jwt.exceptions import InvalidTokenError
from fastapi import HTTPException, status
from schemas.token_schemas import TokenData
import json



with open("app-config/config.json", "r") as file:
    config = json.load(file)


def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, config["SECRET_KEY"], algorithm=config["ALGORITHM"])
    return encoded_jwt
def create_refresh_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(days=config.REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, config.REFRESH_SECRET_KEY, algorithm=config.ALGORITHM)
def verify_token(token: str,credentials_exception) -> dict:
    try:
        payload = jwt.decode(token, config.SECRET_KEY, algorithms=[config.ALGORITHM])
        email = payload.get("sub")
        user_id = payload.get("user_id") 
        username = payload.get("username")
        if email is None:
            raise credentials_exception
        if user_id is None:
            raise credentials_exception
        if username is None:
            raise credentials_exception
        token_data = TokenData(
            email=email,
            user_id=user_id,
            username=username
        )
        return token_data
    except InvalidTokenError:
        raise credentials_exception