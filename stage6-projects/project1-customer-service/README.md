# 项目一：智能客服Agent

## 项目概述

开发一个智能客服Agent，能够基于知识库回答用户问题。

## 功能需求

1. **知识库管理**
   - 支持上传文档（PDF、TXT、MD等）
   - 自动提取和向量化文档内容
   - 管理知识库文档

2. **智能问答**
   - 理解用户问题
   - 从知识库检索相关信息
   - 生成准确的回答
   - 支持多轮对话

3. **API服务**
   - RESTful API接口
   - WebSocket支持实时对话
   - 对话历史记录

## 技术栈

- **框架**：FastAPI
- **LLM**：OpenAI GPT-4 或 Claude
- **Agent框架**：LangChain
- **向量数据库**：Chroma 或 Pinecone
- **存储**：SQLite/PostgreSQL（对话历史）
- **部署**：Docker

## 项目结构

```
project1-customer-service/
├── README.md
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI应用
│   ├── models/              # 数据模型
│   ├── services/            # 业务逻辑
│   │   ├── llm_service.py
│   │   ├── vector_store.py
│   │   └── chat_service.py
│   └── routers/             # API路由
│       ├── chat.py
│       └── knowledge.py
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

## 实现步骤

1. 搭建FastAPI项目结构
2. 实现文档上传和向量化
3. 集成LangChain RAG
4. 实现对话API
5. 添加对话历史
6. Docker化部署

## 验收标准

- [ ] 能够上传和管理知识库文档
- [ ] 能够基于知识库回答问题
- [ ] 支持多轮对话
- [ ] API接口完整可用
- [ ] 能够Docker部署
- [ ] 有基本的使用文档

