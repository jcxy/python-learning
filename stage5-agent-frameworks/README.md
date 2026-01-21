# 阶段五：Agent开发框架

**目标**：掌握主流Agent开发框架  
**预计时间**：4-5周

## 学习内容

### 5.1 LangChain框架
- LangChain核心概念（Chains, Agents, Tools）
- Memory管理
- Tool和Toolkits
- Agent执行器
- 向量数据库集成（Chroma/FAISS/Pinecone）

### 5.2 LangGraph框架
- 状态管理
- 图结构Agent
- 复杂工作流设计
- 条件分支和循环

### 5.3 AutoGen框架
- 多Agent协作
- Agent角色定义
- 对话管理

### 5.4 其他框架
- CrewAI：团队协作Agent
- Semantic Kernel：微软框架
- LlamaIndex：RAG应用

## 目录结构

```
stage5-agent-frameworks/
├── README.md
├── examples/
│   ├── 01-langchain-basic.py
│   ├── 02-langchain-agents.py
│   ├── 03-langgraph-example.py
│   ├── 04-rag-example.py
│   └── 05-autogen-example.py
├── exercises/
│   └── exercises.md
└── projects/
    └── rag-agent/     # RAG Agent项目
```

## 学习步骤

1. 学习LangChain基础概念
2. 掌握Agent和Tool的使用
3. 学习LangGraph构建复杂工作流
4. 实现RAG（检索增强生成）
5. 了解多Agent协作
6. 完成RAG Agent项目

## 环境准备

```bash
# 安装LangChain
pip install langchain langchain-openai langchain-community

# 安装向量数据库
pip install chromadb

# 安装LangGraph
pip install langgraph
```

## 检查点

完成本阶段后，你应该能够：
- [ ] 使用LangChain构建Chains和Agents
- [ ] 创建和使用Tools
- [ ] 使用LangGraph构建复杂工作流
- [ ] 实现RAG应用
- [ ] 集成向量数据库
- [ ] 完成一个RAG Agent项目

## 下一步

完成本阶段后，进入 [阶段六：Agent项目实战](../stage6-projects/README.md)

