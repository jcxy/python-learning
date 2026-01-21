# 阶段三：面向Agent开发的基础技术

**目标**：掌握Agent开发所需的核心技术  
**预计时间**：3-4周

## 学习内容

### 3.1 HTTP和API开发
- FastAPI/Flask：Web框架
- RESTful API开发
- WebSocket通信
- API调用和集成

### 3.2 数据处理和存储
- 数据库操作（SQLAlchemy ORM）
- Redis缓存使用
- 文件操作和序列化
- 数据格式转换

### 3.3 异步和并发
- asyncio深入
- 多线程和多进程
- 任务队列（Celery）
- 并发模式

### 3.4 测试和部署
- 单元测试和集成测试
- 代码质量工具
- 容器化（Docker）
- CI/CD基础

## 目录结构

```
stage3-backend/
├── README.md
├── examples/
│   ├── 01-fastapi-basic.py
│   ├── 02-database.py
│   ├── 03-redis-example.py
│   └── 04-websocket.py
├── exercises/
│   └── exercises.md
└── projects/
    └── api-service/    # API服务项目
```

## 学习步骤

1. 学习FastAPI创建RESTful API
2. 掌握SQLAlchemy进行数据库操作
3. 学习Redis缓存使用
4. 掌握WebSocket通信
5. 学习Docker容器化
6. 完成一个API服务项目

## 检查点

完成本阶段后，你应该能够：
- [ ] 使用FastAPI开发RESTful API
- [ ] 使用SQLAlchemy操作数据库
- [ ] 使用Redis进行缓存
- [ ] 实现WebSocket通信
- [ ] 使用Docker容器化应用
- [ ] 完成一个完整的API服务

## 下一步

完成本阶段后，进入 [阶段四：LLM和AI基础](../stage4-llm/README.md)

