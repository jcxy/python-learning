# 阶段一练习题目

## 练习1：基础语法和数据类型

### 1.1 变量和类型
编写一个程序，定义不同类型的变量（字符串、整数、浮点数、布尔值、列表、字典），并打印它们的类型和值。

### 1.2 字符串操作
编写一个函数，接受一个字符串，实现以下功能：
- 反转字符串
- 统计单词数量
- 将字符串转换为标题格式（每个单词首字母大写）
- 移除字符串中的所有空格

### 1.3 列表操作
给定一个数字列表 `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`：
- 使用列表推导式创建只包含偶数的列表
- 创建每个元素的平方列表
- 创建只包含大于5的偶数的平方列表

## 练习2：控制流

### 2.1 条件判断
编写一个函数 `get_grade(score)`，根据分数返回等级：
- 90-100: A
- 80-89: B
- 70-79: C
- 60-69: D
- 0-59: F

### 2.2 循环练习
1. 使用for循环打印1到100之间所有能被3和5整除的数
2. 使用while循环计算1到n的阶乘
3. 编写一个函数，判断一个数是否为质数

### 2.3 FizzBuzz问题
编写一个程序，打印1到100的数字，但是：
- 如果数字能被3整除，打印"Fizz"
- 如果数字能被5整除，打印"Buzz"
- 如果数字能同时被3和5整除，打印"FizzBuzz"
- 否则打印数字本身

## 练习3：函数

### 3.1 基本函数
编写以下函数：
1. `add(a, b)`: 返回两个数的和
2. `multiply(a, b)`: 返回两个数的积
3. `power(base, exponent)`: 返回base的exponent次方（不使用**运算符）

### 3.2 默认参数和关键字参数
编写一个函数 `create_email(name, domain="company.com", prefix=""`，生成邮箱地址：
- `create_email("alice")` -> "alice@company.com"
- `create_email("bob", "gmail.com")` -> "bob@gmail.com"
- `create_email("charlie", prefix="admin")` -> "admin.charlie@company.com"

### 3.3 可变参数
编写函数：
1. `calculate_average(*numbers)`: 计算任意数量数字的平均值
2. `merge_dicts(**dicts)`: 合并多个字典（使用**kwargs）

### 3.4 Lambda函数
使用lambda函数实现：
- 计算两个数的和
- 判断一个数是否为偶数
- 将一个字符串转换为大写

## 练习4：类和对象

### 4.1 基本类
创建一个 `Rectangle` 类：
- 属性：width, height
- 方法：`area()` 计算面积，`perimeter()` 计算周长
- 使用@property装饰器实现只读属性

### 4.2 继承
创建一个 `Shape` 基类和 `Circle`、`Rectangle` 子类：
- Shape有抽象方法 `area()` 和 `perimeter()`
- Circle和Rectangle实现这些方法

### 4.3 特殊方法
为Rectangle类实现：
- `__str__()`: 返回可读的字符串表示
- `__eq__()`: 比较两个矩形是否相等（面积相等）
- `__add__()`: 两个矩形相加（返回新矩形，宽度和高度分别相加）

## 练习5：Python特有特性

### 5.1 列表推导式
1. 生成1到20之间所有偶数的平方列表
2. 从一个字符串列表中提取长度大于5的字符串
3. 创建一个字典，键为1-10，值为键的平方

### 5.2 生成器
编写一个生成器函数 `fibonacci(n)`，生成前n个斐波那契数。

### 5.3 装饰器
编写一个装饰器 `count_calls`，统计函数被调用的次数。

### 5.4 上下文管理器
创建一个 `Timer` 上下文管理器，测量代码块的执行时间。

## 练习6：综合练习

### 6.1 计算器类
创建一个 `Calculator` 类，实现基本的数学运算，支持链式调用：
```python
calc = Calculator(10)
result = calc.add(5).multiply(2).subtract(3).value
```

### 6.2 学生管理系统
创建一个简单的学生管理系统：
- `Student` 类：包含姓名、年龄、学号、成绩列表
- `StudentManager` 类：管理多个学生
  - 添加学生
  - 查找学生
  - 计算平均分
  - 找出成绩最高的学生

### 6.3 文件处理工具
编写一个工具类 `FileProcessor`：
- 读取文件内容
- 写入文件内容
- 统计文件中的单词数量
- 查找并替换文件中的文本

## 如何使用练习系统

### 练习文件结构
```
exercises/
├── exercises.md              # 本文件（练习题目说明）
├── run_exercises.py          # 练习运行器（方便运行和对比）
├── exercise1-basic-syntax.py      # 练习1文件
├── exercise2-control-flow.py      # 练习2文件
├── exercise3-functions.py         # 练习3文件
├── exercise4-classes.py           # 练习4文件
├── exercise5-python-features.py   # 练习5文件
├── exercise6-comprehensive.py     # 练习6文件
└── solutions/                # 参考答案目录
    ├── solution1-basic-syntax.py
    ├── solution2-control-flow.py
    ├── solution3-functions.py
    ├── solution4-classes.py
    ├── solution5-python-features.py
    └── solution6-comprehensive.py
```

### 学习建议

1. **先自己尝试**：打开练习文件，完成其中的TODO部分
2. **运行测试**：每个练习文件都有测试代码，完成TODO后取消注释运行
3. **查看答案**：如果卡住了，可以参考solutions目录中的答案
4. **对比学习**：使用运行器对比自己的代码和参考答案

### 使用运行器

```bash
# 进入exercises目录
cd stage1-basics/exercises

# 显示菜单
python run_exercises.py

# 运行指定练习
python run_exercises.py --exercise 1

# 查看参考答案
python run_exercises.py --answer 1

# 对比练习和答案
python run_exercises.py --compare 1

# 列出所有练习
python run_exercises.py --list
```

### 手动运行练习

```bash
# 直接运行练习文件
python exercise1-basic-syntax.py

# 查看参考答案
python solutions/solution1-basic-syntax.py
```

## 参考答案位置

参考答案在 `solutions/` 目录中：
- `solution1-basic-syntax.py` - 练习1答案
- `solution2-control-flow.py` - 练习2答案
- `solution3-functions.py` - 练习3答案
- `solution4-classes.py` - 练习4答案
- `solution5-python-features.py` - 练习5答案
- `solution6-comprehensive.py` - 练习6答案

**建议**：先自己尝试完成练习，遇到困难时再查看答案。

