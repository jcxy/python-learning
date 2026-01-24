"""
产品相关的Pydantic模型
"""

from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field
from decimal import Decimal

# 产品基础模型
class ProductBase(BaseModel):
    """产品基础模型"""
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    price: Decimal = Field(..., gt=0, decimal_places=2)
    stock: int = Field(..., ge=0)

# 产品创建模型
class ProductCreate(ProductBase):
    """产品创建模型"""
    pass

# 产品更新模型
class ProductUpdate(BaseModel):
    """产品更新模型"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    price: Optional[Decimal] = Field(None, gt=0, decimal_places=2)
    stock: Optional[int] = Field(None, ge=0)
    is_active: Optional[bool] = None

# 产品响应模型
class Product(ProductBase):
    """产品响应模型"""
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# 产品列表响应模型
class ProductList(BaseModel):
    """产品列表响应模型"""
    items: list[Product]
    total: int
    page: int
    size: int
