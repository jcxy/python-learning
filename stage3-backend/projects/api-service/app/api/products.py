"""
产品相关的API路由
"""

from typing import Optional
from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.core import get_db, cache
from app.models import User, Product
from app.schemas import Product as ProductSchema, ProductCreate, ProductUpdate, ProductList
from .auth import get_current_active_user, get_current_admin_user

# 创建路由器
router = APIRouter()

# 缓存键生成函数
def get_product_cache_key(product_id: int) -> str:
    """生成产品缓存键"""
    return f"product:{product_id}"

def get_products_cache_key(page: int, size: int, active: Optional[bool] = None) -> str:
    """生成产品列表缓存键"""
    active_str = active if active is not None else "all"
    return f"products:{page}:{size}:{active_str}"

# 获取产品列表
@router.get("", response_model=ProductList)
async def get_products(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    active: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    """获取产品列表"""
    # 尝试从缓存获取
    cache_key = get_products_cache_key(page, size, active)
    cached_data = cache.get(cache_key)
    
    if cached_data:
        return cached_data
    
    # 缓存未命中，从数据库获取
    query = db.query(Product)
    
    # 过滤条件
    if active is not None:
        query = query.filter(Product.is_active == active)
    
    # 计算总数
    total = query.count()
    
    # 分页
    offset = (page - 1) * size
    products = query.offset(offset).limit(size).all()
    
    # 构建响应
    response = {
        "items": products,
        "total": total,
        "page": page,
        "size": size
    }
    
    # 存入缓存，设置过期时间为5分钟
    cache.set(cache_key, response, expire=timedelta(minutes=5))
    
    return response

# 获取单个产品
@router.get("/{product_id}", response_model=ProductSchema)
async def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    """获取单个产品"""
    # 尝试从缓存获取
    cache_key = get_product_cache_key(product_id)
    cached_data = cache.get(cache_key)
    
    if cached_data:
        return cached_data
    
    # 缓存未命中，从数据库获取
    product = db.query(Product).filter(Product.id == product_id).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    # 存入缓存，设置过期时间为10分钟
    cache.set(cache_key, product, expire=timedelta(minutes=10))
    
    return product

# 创建新产品
@router.post("", response_model=ProductSchema, status_code=status.HTTP_201_CREATED)
async def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """创建新产品"""
    # 创建产品
    db_product = Product(
        name=product.name,
        description=product.description,
        price=product.price,
        stock=product.stock
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    
    # 清除相关缓存
    cache.delete_pattern("products:*")
    
    return db_product

# 更新产品
@router.put("/{product_id}", response_model=ProductSchema)
async def update_product(
    product_id: int,
    product_update: ProductUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """更新产品"""
    # 查找产品
    db_product = db.query(Product).filter(Product.id == product_id).first()
    
    if not db_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    # 更新字段
    update_data = product_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_product, field, value)
    
    db.commit()
    db.refresh(db_product)
    
    # 清除相关缓存
    cache.delete(get_product_cache_key(product_id))
    cache.delete_pattern("products:*")
    
    return db_product

# 删除产品
@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    """删除产品"""
    # 查找产品
    db_product = db.query(Product).filter(Product.id == product_id).first()
    
    if not db_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    # 删除产品
    db.delete(db_product)
    db.commit()
    
    # 清除相关缓存
    cache.delete(get_product_cache_key(product_id))
    cache.delete_pattern("products:*")
    
    return None
