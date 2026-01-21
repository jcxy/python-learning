# 阶段一：Python基础入门

**目标**：快速上手Python，利用Java背景加速学习  
**预计时间**：2-3周

## 学习内容

### 1.1 Python环境搭建
- Python安装和版本管理
- 虚拟环境（venv）
- 包管理（pip）
- IDE选择和使用

### 1.2 核心语法（对比Java）
- 变量和数据类型（动态类型 vs Java静态类型）
- 控制流（if/for/while）
- 函数定义（def，默认参数，*args，**kwargs）
- 类和对象（Python的简洁OOP vs Java的显式OOP）
- 模块和包（import机制）

### 1.3 Python特有特性
- 列表推导式（List Comprehensions）
- 生成器和迭代器
- 装饰器（Decorators）
- 上下文管理器（with语句）
- 异常处理（try/except vs Java try/catch）

## 目录结构

```
stage1-basics/
├── README.md           # 本文件
├── examples/          # 示例代码
│   ├── 01-basic-syntax.py
│   ├── 02-functions.py
│   ├── 03-classes.py
│   ├── 04-python-features.py
│   └── java-python-comparison.md
├── exercises/         # 练习题目
│   └── exercises.md
└── projects/          # 阶段项目
    └── cli-tool/      # 命令行工具项目
```

## 学习步骤

1. 阅读 `examples/` 目录中的示例代码
2. 完成 `exercises/` 中的练习
3. 实现 `projects/cli-tool/` 项目

## Java vs Python 快速对照

| Java | Python |
|------|--------|
| `String name = "Hello";` | `name = "Hello"` |
| `public void method()` | `def method():` |
| `public class MyClass {}` | `class MyClass:` |
| `List<String> list = new ArrayList<>();` | `list = []` |
| `try { } catch (Exception e) {}` | `try: ... except Exception as e:` |

## 检查点

完成本阶段后，你应该能够：
- [ ] 独立编写Python脚本
- [ ] 理解Python的语法特点
- [ ] 能够使用函数和类
- [ ] 理解Python特有特性（列表推导式、装饰器等）
- [ ] 完成一个命令行工具项目

## 下一步

完成本阶段后，进入 [阶段二：Python进阶特性](../stage2-advanced/README.md)

