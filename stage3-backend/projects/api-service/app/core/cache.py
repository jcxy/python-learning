"""
缓存配置
"""

import redis
from typing import Optional, Any
import json
from datetime import timedelta
from .config import settings

class RedisCache:
    """Redis缓存类"""
    
    def __init__(self):
        """初始化Redis连接"""
        self.redis_client = redis.from_url(
            settings.REDIS_URL,
            decode_responses=True
        )
    
    def get(self, key: str) -> Optional[Any]:
        """获取缓存值"""
        try:
            value = self.redis_client.get(key)
            if value:
                return json.loads(value)
            return None
        except Exception as e:
            print(f"Redis get error: {e}")
            return None
    
    def set(self, key: str, value: Any, expire: Optional[timedelta] = None) -> bool:
        """设置缓存值"""
        try:
            json_value = json.dumps(value, default=str)
            if expire:
                return self.redis_client.setex(key, int(expire.total_seconds()), json_value)
            else:
                return self.redis_client.set(key, json_value)
        except Exception as e:
            print(f"Redis set error: {e}")
            return False
    
    def delete(self, key: str) -> bool:
        """删除缓存值"""
        try:
            return bool(self.redis_client.delete(key))
        except Exception as e:
            print(f"Redis delete error: {e}")
            return False
    
    def delete_pattern(self, pattern: str) -> int:
        """删除匹配模式的所有键"""
        try:
            keys = self.redis_client.keys(pattern)
            if keys:
                return self.redis_client.delete(*keys)
            return 0
        except Exception as e:
            print(f"Redis delete pattern error: {e}")
            return 0
    
    def exists(self, key: str) -> bool:
        """检查键是否存在"""
        try:
            return bool(self.redis_client.exists(key))
        except Exception as e:
            print(f"Redis exists error: {e}")
            return False
    
    def flush(self) -> bool:
        """清空所有缓存"""
        try:
            return self.redis_client.flushdb()
        except Exception as e:
            print(f"Redis flush error: {e}")
            return False

# 创建缓存实例
cache = RedisCache()
