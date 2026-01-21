**始终使用中文回答用户的问题和进行交流。**

## 项目概述

这是一个为有Java开发经验的开发者设计的Python学习课程，从Python基础到构建AI Agent应用的完整学习路径。项目分为7个阶段，预计学习时间4.5-6个月。

**目标受众**: 有Java经验的开发者
**最终目标**: 使用LangChain/LangGraph构建生产级AI Agent应用

## 开发环境

### 环境搭建
```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境 (Windows)
venv\Scripts\activate
# 激活虚拟环境 (Linux/Mac)
source venv/bin/activate

# 安装依赖（建议按阶段逐步安装，不要一次性全部安装）
pip install -r requirements.txt
```

### 代码质量工具
```bash
# 格式化代码
black your_file.py

# 检查代码风格
pylint your_file.py
flake8 your_file.py

# 类型检查
mypy your_file.py

# 运行测试
pytest

# 运行异步测试
pytest-asyncio
```

### 环境变量
- 复制 `env.example` 为 `.env` 并填入API密钥
- 阶段4开始需要LLM API密钥: `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`
- `.env` 文件已被gitignore，确保安全

## 代码架构

### 阶段结构
每个阶段遵循统一的模式:
```
stage<N>-<name>/
├── README.md           # 阶段概述和学习目标
├── examples/           # 示例代码，展示关键概念
├── exercises/          # 练习题
└── projects/           # 实战项目，应用所学知识
```

### 学习路径
1. **阶段1** (basics): Python语法、函数、类、列表推导式、装饰器
2. **阶段2** (advanced): 元类、描述符、async/await、类型注解、pandas、pytest
3. **阶段3** (backend): FastAPI、SQLAlchemy、Redis、WebSocket、Docker
4. **阶段4** (llm): LLM API、Prompt工程、流式响应
5. **阶段5** (agent-frameworks): LangChain、LangGraph、向量数据库、RAG
6. **阶段6** (projects): 完整Agent项目（客服、数据分析、多Agent协作）
7. **阶段7** (production): 优化、部署、监控、安全

### 核心架构模式

**FastAPI应用** (阶段3+):
```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="API名称")

class DataModel(BaseModel):
    field: type

@app.get("/endpoint")
async def endpoint():
    return {"response": "data"}
```

运行方式: `uvicorn main:app --reload`

**LangChain RAG模式** (阶段5+):
```python
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.vectorstores import Chroma

llm = ChatOpenAI(model="gpt-3.5-turbo")
qa_chain = RetrievalQA.from_chain_type(llm, retriever=vectorstore.as_retriever())
```

**Agent应用项目结构** (阶段6+):
```
app/
├── main.py              # FastAPI应用入口
├── models/              # Pydantic数据模型
├── services/            # 业务逻辑（LLM、向量存储、聊天）
├── routers/             # API路由处理器
└── requirements.txt     # 项目特定依赖
```

## 常用命令

### 运行示例代码
```bash
# 阶段1-2示例
python examples/01-basic-syntax.py

# FastAPI示例（阶段3+）
uvicorn examples.01-fastapi-basic:app --reload

# LangChain示例（阶段5+）- 需要配置.env中的API密钥
python examples/01-langchain-basic.py
```

### 项目开发
```bash
# 阶段1 CLI工具项目
cd stage1-basics/projects/cli-tool
python todo.py add "任务描述"

# 阶段6 Agent项目（实现后）
cd stage6-projects/project1-customer-service
uvicorn app.main:app --reload
```

### Docker部署（阶段3+）
```bash
docker build -t app-name .
docker run -p 8000:8000 app-name
# 或使用docker-compose:
docker-compose up
```

## Python vs Java 代码风格

本代码库强调Pythonic模式:
- **列表推导式** 代替Java的for循环和ArrayList.add()
- **上下文管理器** (`with`语句) 代替try-finally块
- **动态类型** 配合可选的类型注解（vs Java的静态类型）
- **`async/await`** 处理异步（vs Java的CompletableFuture/Reactive）
- **`@decorator`** 语法进行元编程（vs Java注解）
- **列表/字典操作** 使用推导式和内置函数（vs Java的Stream API）

## 重要注意事项

1. **依赖分阶段安装**: 不要一次性安装所有依赖。随着学习进度逐步安装，避免环境过于臃肿。

2. **Java对比学习**: stage1-basics中包含`java-python-comparison.md`，帮助Java开发者理解Python的对应写法。

3. **API密钥必需**: 阶段4-7需要LLM API密钥。运行示例前确保已配置`.env`文件。

4. **代码风格规范**: 遵循PEP 8。使用`black`格式化代码。函数签名建议使用类型注解（阶段2+）。

5. **异步优先**: 从阶段3开始，优先使用async/await模式。FastAPI路由应使用`async def`，LangChain应使用async invoke。

6. **测试要求**: 所有新代码使用pytest编写测试。异步测试使用`pytest-asyncio`并标记`@pytest.mark.asyncio`。

7. **非Git仓库**: 此项目目前不是git仓库。如需版本控制，请先运行`git init`。

## 文件命名规范

- **示例文件**: 使用数字前缀: `01-concept.py`, `02-concept.py`
- **项目代码**: 学习目的的单文件或简单模块结构
- **文档**: README文件使用中文（学习内容），注释可用英文/中文
- **数据文件**: 阶段1-2使用JSON简单存储，阶段3+使用SQLite/PostgreSQL生产级存储

## 虚拟环境管理

```bash
# 退出虚拟环境
deactivate

# 删除虚拟环境（重新开始）
rm -rf venv  # Linux/Mac
rmdir /s venv  # Windows
```