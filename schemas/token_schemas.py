from pydantic import BaseModel
from schemas.shared_schemas import UserShow

class Token(BaseModel):
    access_token: str
    token_type: str
    
    class Config:
        from_attributes = True

class TokenData(BaseModel):
    email: str | None = None
    username: str | None = None
    user_id: str | None = None


