# 快速开始指南

欢迎开始Python学习之旅！本指南将帮助你快速上手。

## 第一步：环境准备

### 1. 检查Python版本

确保你的系统已安装Python 3.10或更高版本：

```bash
python --version
# 或
python3 --version
```

如果未安装Python，请访问 [Python官网](https://www.python.org/downloads/) 下载安装。

### 2. 创建虚拟环境

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 激活后，命令提示符前会显示 (venv)
```

### 3. 安装基础依赖

```bash
# 安装pip工具（如果需要）
python -m pip install --upgrade pip

# 安装项目依赖（建议分阶段安装）
pip install -r requirements.txt

# 或者只安装基础工具
pip install black pylint pytest
```

## 第二步：开始学习

### 1. 查看总体计划

阅读 [README.md](README.md) 了解完整的学习路线图。

### 2. 从阶段一开始

```bash
# 进入阶段一目录
cd stage1-basics

# 阅读阶段说明
cat README.md

# 运行示例代码
python examples/01-basic-syntax.py
python examples/02-functions.py
python examples/03-classes.py
python examples/04-python-features.py
```

### 3. 完成练习

```bash
# 查看练习题目
cat exercises/exercises.md

# 创建你的练习文件
# 例如：exercises/solutions/exercise1.py
```

### 4. 实现项目

```bash
# 进入项目目录
cd projects/cli-tool

# 阅读项目要求
cat README.md

# 开始实现（参考示例代码）
python todo.py --help
```

## 第三步：配置开发工具

### 1. 代码格式化工具

```bash
# 使用black格式化代码
black your_file.py

# 检查代码风格
black --check your_file.py
```

### 2. 代码检查工具

```bash
# 使用pylint检查代码
pylint your_file.py

# 使用flake8检查代码
flake8 your_file.py
```

### 3. IDE配置

推荐使用以下IDE之一：
- **VS Code**：安装Python扩展
- **PyCharm**：专业Python IDE
- **Jupyter Notebook**：适合数据分析和实验

## 第四步：设置API密钥（阶段四开始需要）

从阶段四开始，你需要使用LLM API。创建 `.env` 文件：

```bash
# 复制示例文件
copy env.example .env  # Windows
cp env.example .env    # Linux/Mac

# 编辑.env文件，填入你的API密钥
# OPENAI_API_KEY=your_key_here
# ANTHROPIC_API_KEY=your_key_here
```

**注意**：`.env` 文件已添加到 `.gitignore`，不会提交到版本控制。

## 学习建议

1. **循序渐进**：不要跳阶段，确保每个阶段都掌握
2. **动手实践**：每个示例代码都要运行和理解
3. **完成练习**：练习题目帮助你巩固知识
4. **实现项目**：项目是检验学习成果的最好方式
5. **记录笔记**：记录学习中的重点和问题
6. **参与社区**：遇到问题可以在GitHub、Stack Overflow等平台寻求帮助

## 常见问题

### Q: 虚拟环境激活失败？

**A:** 确保Python已正确安装，并使用完整路径：
```bash
# Windows PowerShell需要先允许脚本执行
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Q: 导入模块失败？

**A:** 确保虚拟环境已激活，并且已安装所需依赖：
```bash
pip install package_name
```

### Q: 如何退出虚拟环境？

**A:** 输入 `deactivate` 命令即可。

### Q: Python版本问题？

**A:** 确保使用Python 3.10+。可以使用pyenv管理多个Python版本。

## 获取帮助

- 查看各阶段的README.md文件
- 阅读Python官方文档：https://docs.python.org/zh-cn/3/
- 查看示例代码中的注释
- 搜索GitHub Issues（如果项目托管在GitHub）

## 下一步

1. 完成阶段一的学习
2. 实现CLI工具项目
3. 进入阶段二的学习

祝学习顺利！🚀

