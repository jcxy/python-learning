"""
API服务应用入口
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, products, orders, health
from app.core.config import settings

# 创建FastAPI应用实例
app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="A comprehensive API service for product and order management",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册API路由
app.include_router(auth.router, prefix="/api/auth", tags=["authentication"])
app.include_router(products.router, prefix="/api/products", tags=["products"])
app.include_router(orders.router, prefix="/api/orders", tags=["orders"])
app.include_router(health.router, prefix="/api", tags=["health"])

# 根路径
@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "Welcome to API Service",
        "version": "1.0.0",
        "docs": "/docs"
    }

# 运行应用
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )
