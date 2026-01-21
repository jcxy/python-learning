# 阶段四：LLM和AI基础

**目标**：理解LLM原理和API使用  
**预计时间**：2-3周

## 学习内容

### 4.1 LLM基础概念
- Transformer架构
- Prompt工程
- Token和上下文窗口
- 模型选择（GPT/Claude/Gemini/本地模型）

### 4.2 LLM API使用
- OpenAI API
- Anthropic Claude API
- 本地模型（Ollama/LocalAI）
- 流式响应处理

### 4.3 Prompt工程实践
- Prompt设计原则
- Few-shot Learning
- Chain-of-Thought
- 提示词模板

## 目录结构

```
stage4-llm/
├── README.md
├── examples/
│   ├── 01-openai-api.py
│   ├── 02-prompt-engineering.py
│   ├── 03-streaming.py
│   └── 04-local-models.py
├── exercises/
│   └── exercises.md
└── projects/
    └── chat-app/      # LLM聊天应用
```

## 学习步骤

1. 了解LLM和Transformer基础
2. 学习OpenAI API使用
3. 掌握Prompt工程技巧
4. 学习流式响应处理
5. 了解本地模型部署
6. 完成一个聊天应用项目

## 环境准备

```bash
# 安装OpenAI库
pip install openai

# 设置API密钥（在.env文件中）
# OPENAI_API_KEY=your_api_key_here
```

## 检查点

完成本阶段后，你应该能够：
- [ ] 理解LLM的基本原理
- [ ] 能够调用OpenAI/Claude API
- [ ] 掌握Prompt工程技巧
- [ ] 能够处理流式响应
- [ ] 能够部署和使用本地模型
- [ ] 完成一个LLM聊天应用

## 下一步

完成本阶段后，进入 [阶段五：Agent开发框架](../stage5-agent-frameworks/README.md)

