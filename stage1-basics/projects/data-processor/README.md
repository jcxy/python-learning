# 数据处理练习项目

## 项目目标

练习Python的核心数据处理特性：列表推导式、lambda表达式、高阶函数、生成器等。

## 学习要点

- **列表推导式**: 代替Java的for循环和Stream操作
- **lambda表达式**: 简洁的匿名函数
- **高阶函数**: map, filter, reduce, sorted
- **生成器表达式**: 节省内存的惰性求值
- **字典/集合推导式**: Python特有的数据结构创建方式

## 练习任务

### 任务1: 数据过滤与转换

使用列表推导式处理数字列表：

```python
# 要求：
# 1. 给定一个数字列表 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# 2. 使用列表推导式筛选出偶数
# 3. 将偶数平方后输出
# 4. 使用lambda和map/filter实现相同功能

# 预期输出: [4, 16, 36, 64, 100]
```

### 任务2: 字典数据转换

将学生成绩列表转换为字典：

```python
students = [
    {"name": "张三", "age": 18, "score": 85},
    {"name": "李四", "age": 19, "score": 92},
    {"name": "王五", "age": 18, "score": 78},
    {"name": "赵六", "age": 20, "score": 88}
]

# 要求：
# 1. 使用字典推导式创建 {姓名: 成绩} 字典
# 2. 使用字典推导式筛选出成绩>=85的学生
# 3. 使用sorted按成绩降序排序（使用lambda作为key）
```

### 任务3: 文本处理

使用字符串方法和生成器处理文本：

```python
text = "Python is a powerful programming language"

# 要求：
# 1. 使用列表推导式将每个单词首字母大写
# 2. 使用生成器表达式统计单词总长度（惰性求值）
# 3. 使用filter过滤掉长度<5的单词
# 4. 使用reduce计算所有单词长度之和
```

### 任务4: 数据分组

使用字典实现group by功能：

```python
products = [
    {"name": "苹果", "category": "水果", "price": 5.5},
    {"name": "香蕉", "category": "水果", "price": 3.0},
    {"name": "胡萝卜", "category": "蔬菜", "price": 2.5},
    {"name": "白菜", "category": "蔬菜", "price": 1.8},
    {"name": "牛奶", "category": "饮料", "price": 6.0}
]

# 要求：
# 1. 按category分组，创建 {分类: [产品列表]} 字典
# 2. 计算每个分类的平均价格
# 3. 找出每个分类最贵的产品
```

### 任务5: 生成器练习

创建数据处理管道：

```python
# 要求：
# 1. 创建一个生成器函数，读取大文件的每一行
# 2. 创建一个生成器函数，过滤包含特定关键词的行
# 3. 创建一个生成器函数，转换数据格式
# 4. 链式调用这些生成器，形成数据处理管道

def read_lines(filename):
    """生成器：逐行读取文件"""
    yield  # 你的实现

def filter_lines(lines, keyword):
    """生成器：过滤包含关键词的行"""
    yield  # 你的实现

def transform_lines(lines):
    """生成器：转换数据格式"""
    yield  # 你的实现

# 使用示例
# pipeline = transform_lines(filter_lines(read_lines('data.txt'), 'Python'))
# for line in pipeline:
#     print(line)
```

### 任务6: flat_map实现

实现类似Java Stream.flatMap的功能：

```python
data = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]

# 要求：
# 1. 使用列表推导式将二维列表展平为一维列表
# 2. 使用生成器实现惰性展平
# 3. 实现通用的flat_map函数

def flat_map(func, data):
    """类似Java Stream.flatMap的功能"""
    yield  # 你的实现
```

## 实现提示

### 列表推导式
```python
# 基本语法
[expr for item in iterable if condition]

# 嵌套推导式
[x + y for x in [1, 2] for y in [10, 20]]  # [11, 21, 12, 22]
```

### lambda表达式
```python
# lambda语法
lambda args: expression

# 与高阶函数配合
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
```

### reduce函数
```python
from functools import reduce

# reduce: 将序列归纳为单个值
sum_result = reduce(lambda x, y: x + y, [1, 2, 3, 4])  # 10
```

### 生成器表达式
```python
# 生成器表达式 (节省内存)
(x * 2 for x in range(1000000))  # 返回生成器对象

# vs 列表推导式 (立即创建列表)
[x * 2 for x in range(1000000)]  # 返回完整列表
```

### 字典/集合推导式
```python
# 字典推导式
{key: value for item in iterable}

# 集合推导式
{expr for item in iterable}
```

## Java vs Python 对比

| Java | Python |
|------|--------|
| `list.stream().map(x -> x * 2).collect(Collectors.toList())` | `[x * 2 for x in list]` |
| `list.stream().filter(x -> x > 5).collect(Collectors.toList())` | `[x for x in list if x > 5]` |
| `list.stream().flatMap(...).collect(...)` | `[item for sublist in list for item in sublist]` |
| `map.entrySet().stream().collect(Collectors.toMap(...))` | `{k: v for k, v in map.items()}` |

## 验收标准

- [ ] 所有任务使用列表推导式完成
- [ ] 正确使用lambda表达式
- [ ] 理解生成器和列表推导式的区别
- [ ] 代码简洁，符合Pythonic风格
- [ ] 能对比Java的实现方式

## 扩展练习

1. 实现一个简单的SQL-like查询引擎
2. 使用itertools模块处理复杂迭代
3. 实现数据的透视表（pivot table）