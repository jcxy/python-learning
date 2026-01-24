"""
用户相关的Pydantic模型
"""

from typing import Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field

# 用户基础模型
class UserBase(BaseModel):
    """用户基础模型"""
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr

# 用户创建模型
class UserCreate(UserBase):
    """用户创建模型"""
    password: str = Field(..., min_length=6)

# 用户登录模型
class UserLogin(BaseModel):
    """用户登录模型"""
    email: EmailStr
    password: str

# 用户响应模型
class User(UserBase):
    """用户响应模型"""
    id: int
    is_active: bool
    is_admin: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# 用户更新模型
class UserUpdate(BaseModel):
    """用户更新模型"""
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    email: Optional[EmailStr] = None
    password: Optional[str] = Field(None, min_length=6)

# 令牌模型
class Token(BaseModel):
    """令牌模型"""
    access_token: str
    token_type: str

# 令牌数据模型
class TokenData(BaseModel):
    """令牌数据模型"""
    user_id: Optional[int] = None
    email: Optional[str] = None
