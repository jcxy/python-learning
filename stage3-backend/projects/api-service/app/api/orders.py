"""
订单相关的API路由
"""

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.core import get_db
from app.models import User, Order, Product, OrderItem, OrderStatus
from app.schemas import Order as OrderSchema, OrderCreate, OrderUpdate, OrderList
from .auth import get_current_active_user, get_current_admin_user

# 创建路由器
router = APIRouter()

# 获取订单列表
@router.get("", response_model=OrderList)
async def get_orders(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    status: Optional[OrderStatus] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """获取订单列表"""
    # 构建查询
    if current_user.is_admin:
        # 管理员可以查看所有订单
        query = db.query(Order)
    else:
        # 普通用户只能查看自己的订单
        query = db.query(Order).filter(Order.user_id == current_user.id)
    
    # 过滤条件
    if status is not None:
        query = query.filter(Order.status == status)
    
    # 计算总数
    total = query.count()
    
    # 分页
    offset = (page - 1) * size
    orders = query.offset(offset).limit(size).all()
    
    # 构建响应
    response = {
        "items": orders,
        "total": total,
        "page": page,
        "size": size
    }
    
    return response

# 获取单个订单
@router.get("/{order_id}", response_model=OrderSchema)
async def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """获取单个订单"""
    # 查询订单
    order = db.query(Order).filter(Order.id == order_id).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
    # 权限检查
    if not current_user.is_admin and order.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    return order

# 创建新订单
@router.post("", response_model=OrderSchema, status_code=status.HTTP_201_CREATED)
async def create_order(
    order_data: OrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """创建新订单"""
    # 开始事务
    try:
        # 计算总金额并检查库存
        total_amount = 0
        order_items = []
        
        for item_data in order_data.items:
            # 查询产品
            product = db.query(Product).filter(Product.id == item_data.product_id).first()
            
            if not product:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Product {item_data.product_id} not found"
                )
            
            if not product.is_active:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Product {product.name} is not available"
                )
            
            if product.stock < item_data.quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Insufficient stock for product {product.name}"
                )
            
            # 计算金额
            item_total = product.price * item_data.quantity
            total_amount += item_total
            
            # 扣减库存
            product.stock -= item_data.quantity
            
            # 创建订单项
            order_item = OrderItem(
                product_id=product.id,
                quantity=item_data.quantity,
                price=product.price
            )
            order_items.append(order_item)
        
        # 创建订单
        order = Order(
            user_id=current_user.id,
            total_amount=total_amount,
            status=OrderStatus.PENDING
        )
        order.items = order_items
        
        db.add(order)
        db.commit()
        db.refresh(order)
        
        return order
        
    except HTTPException:
        # 重新抛出HTTP异常
        raise
    except IntegrityError:
        # 回滚事务
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to create order due to database error"
        )
    except Exception as e:
        # 回滚事务
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create order"
        )

# 更新订单状态
@router.put("/{order_id}", response_model=OrderSchema)
async def update_order(
    order_id: int,
    order_update: OrderUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """更新订单状态"""
    # 查询订单
    order = db.query(Order).filter(Order.id == order_id).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
    # 更新状态
    order.status = order_update.status
    
    # 如果订单被取消，恢复库存
    if order_update.status == OrderStatus.CANCELLED:
        for item in order.items:
            product = db.query(Product).filter(Product.id == item.product_id).first()
            if product:
                product.stock += item.quantity
    
    db.commit()
    db.refresh(order)
    
    return order

# 删除订单
@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """删除订单"""
    # 查询订单
    order = db.query(Order).filter(Order.id == order_id).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
    # 如果订单未完成，恢复库存
    if order.status not in [OrderStatus.COMPLETED, OrderStatus.CANCELLED]:
        for item in order.items:
            product = db.query(Product).filter(Product.id == item.product_id).first()
            if product:
                product.stock += item.quantity
    
    # 删除订单
    db.delete(order)
    db.commit()
    
    return None
