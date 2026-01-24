"""
健康检查相关的API路由
"""

from datetime import datetime
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core import get_db, cache
from app.core.config import settings

# 创建路由器
router = APIRouter()

# 健康检查
@router.get("/health")
async def health_check(db: Session = Depends(get_db)):
    """健康检查"""
    # 检查数据库连接
    db_status = "healthy"
    try:
        # 执行简单的数据库查询
        db.execute("SELECT 1")
    except Exception as e:
        db_status = f"unhealthy: {str(e)}"
    
    # 检查Redis连接
    redis_status = "healthy"
    try:
        # 执行简单的Redis命令
        cache.redis_client.ping()
    except Exception as e:
        redis_status = f"unhealthy: {str(e)}"
    
    # 构建健康检查响应
    health_status = {
        "status": "healthy" if db_status == "healthy" and redis_status == "healthy" else "unhealthy",
        "timestamp": datetime.now().isoformat(),
        "service": settings.APP_NAME,
        "version": "1.0.0",
        "components": {
            "database": db_status,
            "redis": redis_status
        },
        "environment": "development" if settings.DEBUG else "production"
    }
    
    return health_status

# 就绪检查
@router.get("/ready")
async def ready_check(db: Session = Depends(get_db)):
    """就绪检查（用于Kubernetes等容器编排）"""
    # 检查数据库连接
    try:
        db.execute("SELECT 1")
    except Exception:
        return {"status": "unready", "timestamp": datetime.now().isoformat()}
    
    # 检查Redis连接
    try:
        cache.redis_client.ping()
    except Exception:
        return {"status": "unready", "timestamp": datetime.now().isoformat()}
    
    return {"status": "ready", "timestamp": datetime.now().isoformat()}

# 启动检查
@router.get("/live")
async def live_check():
    """启动检查（用于Kubernetes等容器编排）"""
    return {"status": "live", "timestamp": datetime.now().isoformat(), "service": settings.APP_NAME}
