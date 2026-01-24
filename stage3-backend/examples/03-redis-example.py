"""
Redis缓存使用示例
展示如何使用Redis进行数据缓存
"""

import json
from fastapi import FastAPI, Depends
from redis import Redis
from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta

# 数据库配置
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Redis配置
redis_client = Redis(host="localhost", port=6379, db=0, decode_responses=True)

# 数据库模型
class ProductDB(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String, nullable=True)
    price = Column(Integer)
    stock = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)

# 创建数据库表
Base.metadata.create_all(bind=engine)

# 依赖注入
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Pydantic模型
class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: int
    stock: int

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[int] = None
    stock: Optional[int] = None

class Product(ProductBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# 创建FastAPI应用
app = FastAPI(title="Product API with Redis Cache")

# 缓存键生成函数
def get_product_cache_key(product_id: int) -> str:
    return f"product:{product_id}"

def get_products_cache_key(skip: int, limit: int) -> str:
    return f"products:{skip}:{limit}"

# API路由
@app.get("/")
async def root():
    """根路径"""
    return {"message": "Welcome to Product API with Redis Cache"}

@app.get("/products", response_model=List[Product])
async def get_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """获取产品列表（带缓存）"""
    # 尝试从缓存获取
    cache_key = get_products_cache_key(skip, limit)
    cached_data = redis_client.get(cache_key)
    
    if cached_data:
        # 缓存命中
        products_data = json.loads(cached_data)
        # 转换时间字符串为datetime对象
        for product in products_data:
            product['created_at'] = datetime.fromisoformat(product['created_at'])
        return products_data
    
    # 缓存未命中，从数据库获取
    products = db.query(ProductDB).offset(skip).limit(limit).all()
    
    # 转换为可序列化格式
    products_data = []
    for product in products:
        product_dict = {
            "id": product.id,
            "name": product.name,
            "description": product.description,
            "price": product.price,
            "stock": product.stock,
            "created_at": product.created_at.isoformat()
        }
        products_data.append(product_dict)
    
    # 存入缓存，设置过期时间为10分钟
    redis_client.setex(cache_key, timedelta(minutes=10), json.dumps(products_data))
    
    return products

@app.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: int, db: Session = Depends(get_db)):
    """获取单个产品（带缓存）"""
    # 尝试从缓存获取
    cache_key = get_product_cache_key(product_id)
    cached_data = redis_client.get(cache_key)
    
    if cached_data:
        # 缓存命中
        product_data = json.loads(cached_data)
        product_data['created_at'] = datetime.fromisoformat(product_data['created_at'])
        return product_data
    
    # 缓存未命中，从数据库获取
    product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
    if not product:
        return {"error": "Product not found"}
    
    # 转换为可序列化格式
    product_data = {
        "id": product.id,
        "name": product.name,
        "description": product.description,
        "price": product.price,
        "stock": product.stock,
        "created_at": product.created_at.isoformat()
    }
    
    # 存入缓存，设置过期时间为10分钟
    redis_client.setex(cache_key, timedelta(minutes=10), json.dumps(product_data))
    
    return product

@app.post("/products", response_model=Product, status_code=201)
async def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    """创建新产品"""
    db_product = ProductDB(
        name=product.name,
        description=product.description,
        price=product.price,
        stock=product.stock
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    
    # 清除产品列表缓存
    redis_client.delete(f"products:0:100")
    
    return db_product

@app.put("/products/{product_id}", response_model=Product)
async def update_product(product_id: int, product_update: ProductUpdate, db: Session = Depends(get_db)):
    """更新产品"""
    product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
    if not product:
        return {"error": "Product not found"}
    
    # 更新字段
    if product_update.name is not None:
        product.name = product_update.name
    if product_update.description is not None:
        product.description = product_update.description
    if product_update.price is not None:
        product.price = product_update.price
    if product_update.stock is not None:
        product.stock = product_update.stock
    
    db.commit()
    db.refresh(product)
    
    # 清除缓存
    redis_client.delete(get_product_cache_key(product_id))
    redis_client.delete(f"products:0:100")
    
    return product

@app.delete("/products/{product_id}", status_code=204)
async def delete_product(product_id: int, db: Session = Depends(get_db)):
    """删除产品"""
    product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
    if not product:
        return {"error": "Product not found"}
    
    db.delete(product)
    db.commit()
    
    # 清除缓存
    redis_client.delete(get_product_cache_key(product_id))
    redis_client.delete(f"products:0:100")
    
    return None

# 运行应用
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
