"""
订单相关的Pydantic模型
"""

from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel, Field
from decimal import Decimal
from app.models.order import OrderStatus

# 订单项基础模型
class OrderItemBase(BaseModel):
    """订单项基础模型"""
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0)

# 订单项创建模型
class OrderItemCreate(OrderItemBase):
    """订单项创建模型"""
    pass

# 订单项响应模型
class OrderItem(OrderItemBase):
    """订单项响应模型"""
    id: int
    order_id: int
    price: Decimal
    
    class Config:
        from_attributes = True

# 订单基础模型
class OrderBase(BaseModel):
    """订单基础模型"""
    items: List[OrderItemCreate]

# 订单创建模型
class OrderCreate(OrderBase):
    """订单创建模型"""
    pass

# 订单更新模型
class OrderUpdate(BaseModel):
    """订单更新模型"""
    status: OrderStatus

# 订单响应模型
class Order(BaseModel):
    """订单响应模型"""
    id: int
    user_id: int
    total_amount: Decimal
    status: OrderStatus
    items: List[OrderItem]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# 订单列表响应模型
class OrderList(BaseModel):
    """订单列表响应模型"""
    items: List[Order]
    total: int
    page: int
    size: int
