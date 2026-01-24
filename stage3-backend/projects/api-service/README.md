# API服务项目

这是一个完整的API服务项目，用于展示第三阶段学习的核心技术。

## 项目功能

- 用户认证（JWT）
- 产品管理
- 订单管理
- 数据缓存
- 健康检查
- API文档

## 技术栈

- **FastAPI**：Web框架
- **SQLAlchemy**：ORM
- **Redis**：缓存
- **PostgreSQL**：数据库
- **Docker**：容器化
- **Pydantic**：数据验证
- **JWT**：认证

## 目录结构

```
api-service/
├── app/
│   ├── api/            # API路由
│   │   ├── __init__.py
│   │   ├── auth.py     # 认证相关
│   │   ├── products.py # 产品相关
│   │   ├── orders.py   # 订单相关
│   │   └── health.py   # 健康检查
│   ├── core/           # 核心配置
│   │   ├── __init__.py
│   │   ├── config.py   # 配置管理
│   │   ├── database.py # 数据库配置
│   │   ├── security.py # 安全相关
│   │   └── cache.py    # 缓存配置
│   ├── models/         # 数据库模型
│   │   ├── __init__.py
│   │   ├── user.py     # 用户模型
│   │   ├── product.py  # 产品模型
│   │   └── order.py    # 订单模型
│   ├── schemas/        # Pydantic模型
│   │   ├── __init__.py
│   │   ├── user.py     # 用户相关
│   │   ├── product.py  # 产品相关
│   │   └── order.py    # 订单相关
│   └── __init__.py
├── main.py             # 应用入口
├── requirements.txt    # 依赖管理
├── Dockerfile          # Docker配置
├── docker-compose.yml  # 多容器配置
└── README.md           # 项目说明
```

## 快速开始

### 1. 环境要求

- Python 3.8+
- Docker (可选)
- Redis
- PostgreSQL

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

复制 `.env.example` 文件为 `.env` 并填写相应配置：

```bash
# 数据库连接信息
DATABASE_URL="postgresql://user:password@localhost:5432/api_service"

# Redis连接信息
REDIS_URL="redis://localhost:6379/0"

# JWT密钥
SECRET_KEY="your-secret-key"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30

# 应用配置
APP_NAME="API Service"
DEBUG=True
```

### 4. 运行应用

#### 直接运行

```bash
python main.py
```

#### 使用Docker运行

```bash
docker-compose up --build
```

### 5. 访问API文档

应用启动后，可以通过以下地址访问API文档：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API端点

### 认证

- `POST /api/auth/register` - 注册新用户
- `POST /api/auth/login` - 用户登录
- `GET /api/auth/me` - 获取当前用户信息

### 产品

- `GET /api/products` - 获取产品列表
- `GET /api/products/{id}` - 获取单个产品
- `POST /api/products` - 创建新产品
- `PUT /api/products/{id}` - 更新产品
- `DELETE /api/products/{id}` - 删除产品

### 订单

- `GET /api/orders` - 获取订单列表
- `GET /api/orders/{id}` - 获取单个订单
- `POST /api/orders` - 创建新订单
- `PUT /api/orders/{id}` - 更新订单状态

### 健康检查

- `GET /api/health` - 健康检查

## 项目特性

1. **类型安全**：使用Pydantic进行数据验证和类型提示
2. **自动文档**：FastAPI自动生成Swagger和ReDoc文档
3. **缓存优化**：使用Redis缓存热点数据
4. **安全认证**：JWT令牌认证
5. **数据库抽象**：SQLAlchemy ORM
6. **容器化**：Docker支持
7. **异步处理**：FastAPI原生异步支持
8. **错误处理**：统一的错误处理机制
9. **日志记录**：结构化日志
10. **配置管理**：环境变量配置

## 开发指南

### 代码风格

- 使用Black进行代码格式化
- 使用isort进行导入排序
- 使用flake8进行代码检查

### 测试

运行测试：

```bash
pytest
```

### 部署

1. 构建Docker镜像：
   ```bash
   docker build -t api-service .
   ```

2. 运行容器：
   ```bash
   docker run -p 8000:8000 --env-file .env api-service
   ```

## 扩展建议

1. **添加更多功能**：
   - 支付集成
   - 邮件通知
   - 文件上传
   - 数据统计

2. **架构优化**：
   - 引入消息队列
   - 实现分布式缓存
   - 添加API速率限制
   - 实现API版本控制

3. **监控与运维**：
   - 添加Prometheus监控
   - 集成ELK日志系统
   - 实现自动化部署

## 总结

这个项目展示了如何使用FastAPI和相关技术构建一个完整的API服务。通过学习和实践这个项目，你将掌握：

- FastAPI的核心功能
- 数据库操作和ORM使用
- 缓存策略和性能优化
- 认证和安全
- 容器化部署
- 项目结构和最佳实践

这些技能将为你后续的Agent开发打下坚实的基础。