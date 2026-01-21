# 命令行工具项目

## 项目目标

开发一个实用的命令行工具，巩固阶段一的学习内容。

## 项目要求

### 基础版本

开发一个 `todo` 命令行工具，支持以下功能：

1. **添加任务**：`python todo.py add "任务描述"`
2. **列出任务**：`python todo.py list`
3. **标记完成**：`python todo.py complete <task_id>`
4. **删除任务**：`python todo.py delete <task_id>`
5. **清空所有任务**：`python todo.py clear`

### 数据存储

- 使用JSON文件存储任务数据
- 文件位置：`todos.json`
- 数据结构：
```json
{
  "tasks": [
    {
      "id": 1,
      "description": "任务描述",
      "completed": false,
      "created_at": "2024-01-01T10:00:00"
    }
  ]
}
```

### 进阶功能（可选）

1. **任务优先级**：添加高/中/低优先级
2. **任务分类**：为任务添加标签或分类
3. **任务搜索**：根据关键词搜索任务
4. **导出功能**：将任务导出为CSV或Markdown格式
5. **任务统计**：显示完成率、任务数量等统计信息

## 实现提示

### 使用argparse模块

```python
import argparse

parser = argparse.ArgumentParser(description='Todo CLI Tool')
subparsers = parser.add_subparsers(dest='command', help='Commands')

# 添加子命令
add_parser = subparsers.add_parser('add', help='Add a task')
add_parser.add_argument('description', help='Task description')

# 解析参数
args = parser.parse_args()
```

### 文件操作

```python
import json
from pathlib import Path

# 读取JSON
def load_todos():
    file_path = Path('todos.json')
    if file_path.exists():
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"tasks": []}

# 保存JSON
def save_todos(data):
    with open('todos.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
```

### 日期时间

```python
from datetime import datetime

# 获取当前时间
now = datetime.now().isoformat()

# 格式化时间
dt = datetime.fromisoformat(now)
formatted = dt.strftime('%Y-%m-%d %H:%M:%S')
```

## 项目结构

```
cli-tool/
├── README.md
├── todo.py          # 主程序
├── todo_manager.py  # TodoManager类（可选，如果代码复杂）
└── todos.json       # 数据文件（运行后生成）
```

## 示例输出

```bash
$ python todo.py add "学习Python"
Task added: 学习Python (ID: 1)

$ python todo.py list
1. [ ] 学习Python (Created: 2024-01-01 10:00:00)
2. [X] 完成作业 (Created: 2024-01-01 09:00:00)

$ python todo.py complete 1
Task 1 marked as completed.

$ python todo.py delete 2
Task 2 deleted.

$ python todo.py list
1. [X] 学习Python (Created: 2024-01-01 10:00:00)
```

## 验收标准

- [ ] 能够添加、列出、完成、删除任务
- [ ] 数据持久化到JSON文件
- [ ] 代码结构清晰，有适当的注释
- [ ] 处理异常情况（文件不存在、无效ID等）
- [ ] 输出格式美观易读

## 扩展学习

完成基础版本后，可以：
1. 添加单元测试
2. 支持配置文件
3. 添加颜色输出（使用colorama库）
4. 实现任务的编辑功能
5. 添加任务到期时间提醒

