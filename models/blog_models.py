from sqlalchemy import Column, Integer, String, DateTime,Boolean
from sqlalchemy.sql import func
import uuid
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from sqlalchemy import ForeignKey
from .base import Base

# Base = declarative_base() trong SQLAlchemy được dùng để tạo một lớp cơ sở (base class) cho tất cả các model ORM 
class Blog(Base):
    __tablename__ = "blogs"
    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()), unique=True, nullable=False)
    name = Column(String(255), nullable=False)
    author = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=False, nullable=False)
    url = Column(String(255), nullable=True)
    content = Column(String(500), nullable=True)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
    user_id = Column(CHAR(36), ForeignKey('users.id'), nullable=False)

    #  relationship 
    creator = relationship("User", back_populates="blogs")

