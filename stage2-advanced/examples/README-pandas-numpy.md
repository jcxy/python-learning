# Pandas & NumPy 学习指南
## 面向Java开发者的数据科学之旅

## 1. 什么是 Pandas 和 NumPy？

### NumPy（Numerical Python）
NumPy是Python中用于**数值计算**的基础库，提供了高效的多维数组操作功能。

- **核心优势**：
  - 提供高性能的`ndarray`（多维数组）数据结构
  - 丰富的数学函数库（线性代数、随机数生成等）
  - 内存效率高，运算速度快（底层用C实现）
  - 是Pandas、Matplotlib等数据科学库的基础

- **解决的问题**：
  - 替代Python原生列表进行高效数值计算
  - 简化多维数据的操作和分析
  - 提供科学计算所需的核心功能

### Pandas
Pandas是基于NumPy构建的**数据分析和处理**库，提供了直观的数据结构和强大的数据操作功能。

- **核心优势**：
  - 提供`DataFrame`（表格型数据）和`Series`（一维数据）两种核心数据结构
  - 灵活的数据选择、过滤、排序和分组功能
  - 强大的数据清洗、转换和重塑能力
  - 支持多种数据格式的读写（CSV、JSON、Excel等）
  - 内置时间序列处理功能

- **解决的问题**：
  - 替代SQL/Excel进行数据探索和分析
  - 简化复杂数据操作的代码复杂度
  - 提供从数据获取到分析的完整工具链
  - 支持大规模数据处理

## 2. 与Java的对比

### Java中的类似技术
| 功能 | Java技术 | Python技术 |
|------|----------|------------|
| 表格数据处理 | JDBC + SQL, Apache Commons CSV | Pandas DataFrame |
| 数值计算 | Apache Commons Math | NumPy |
| 数据可视化 | JFreeChart, JavaFX | Matplotlib, Seaborn |
| 数据分析 | Apache Spark, Weka | Pandas, Scikit-learn |

### 核心差异
1. **语法简洁性**：
   - Java：需要编写大量样板代码
   - Python：一行代码完成复杂的数据操作

2. **生态系统**：
   - Java：企业级应用强，但数据科学生态相对薄弱
   - Python：数据科学工具链完整，社区活跃

3. **性能考量**：
   - Java：编译型语言，单线程性能好
   - Python/NumPy：C扩展实现，数值计算性能接近Java，开发效率更高

## 3. 安装与环境配置

### 安装依赖
```bash
# 安装pandas和numpy
pip install pandas numpy

# 安装常用数据科学工具链
pip install pandas numpy matplotlib seaborn scikit-learn jupyter
```

### 验证安装
```python
import pandas as pd
import numpy as np

print(f"Pandas版本: {pd.__version__}")
print(f"NumPy版本: {np.__version__}")
```

## 4. 核心概念快速入门

### NumPy核心概念

#### 1. 多维数组（ndarray）
```python
# 创建一维数组
arr1 = np.array([1, 2, 3, 4, 5])

# 创建二维数组
arr2 = np.array([[1, 2, 3], [4, 5, 6]])

# 创建特殊数组
zeros = np.zeros((2, 3))      # 全0数组
ones = np.ones((2, 3))        # 全1数组
range_arr = np.arange(0, 10, 2)  # 等差数列
random_arr = np.random.rand(2, 3)  # 随机数组
```

#### 2. 数组属性
```python
print(f"数组形状: {arr2.shape}")     # (2, 3)
print(f"数组维度: {arr2.ndim}")      # 2
print(f"数组大小: {arr2.size}")       # 6
print(f"数据类型: {arr2.dtype}")      # int64
```

#### 3. 数组运算
```python
# 元素级运算
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(a + b)  # [5 7 9]
print(a * b)  # [4 10 18]

# 矩阵运算
matrix1 = np.array([[1, 2], [3, 4]])
matrix2 = np.array([[5, 6], [7, 8]])
print(np.dot(matrix1, matrix2))  # 矩阵乘法
```

### Pandas核心概念

#### 1. Series（一维数据）
```python
# 创建Series
s = pd.Series([10, 20, 30, 40, 50], index=['a', 'b', 'c', 'd', 'e'])
print(s)
```

#### 2. DataFrame（表格数据）
```python
# 创建DataFrame
data = {
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'salary': [8000, 12000, 15000]
}
df = pd.DataFrame(data, index=['emp1', 'emp2', 'emp3'])
print(df)
```

#### 3. 数据索引与选择
```python
# 选择列
print(df['name'])          # 单列
print(df[['name', 'age']])  # 多列

# 选择行
print(df.loc['emp1'])      # 按标签选择
print(df.iloc[0])          # 按位置选择

# 条件过滤
print(df[df['salary'] > 10000])  # 筛选工资>10000的行
```

## 5. 学习路径建议

### 第一阶段：基础掌握（1-2周）
1. **NumPy**：
   - 数组创建与操作
   - 数学运算
   - 索引与切片
   - 广播机制（不同形状数组的运算）

2. **Pandas**：
   - DataFrame和Series的创建
   - 数据选择与过滤
   - 基本数据清洗
   - 简单的数据分析

### 第二阶段：进阶应用（2-3周）
1. **NumPy**：
   - 高级索引
   - 线性代数操作
   - 文件I/O
   - 随机数生成

2. **Pandas**：
   - 数据清洗（缺失值、重复值处理）
   - 数据转换（合并、拼接、重塑）
   - 分组与聚合
   - 时间序列分析
   - 数据可视化集成

### 第三阶段：实战项目（2-4周）
- 数据分析项目（如销售数据、用户行为分析）
- 数据清洗与转换任务
- 时间序列预测
- 与其他库（Matplotlib、Scikit-learn）的集成

## 6. 示例代码结构

### NumPy示例 (`05-numpy-examples.py`)
```
1. 数组创建与属性
2. 数组索引与切片
3. 数组运算
4. 广播机制
5. 线性代数
6. 随机数生成
7. 文件I/O操作
```

### Pandas示例 (`04-pandas-examples.py`)
```
1. 创建DataFrame
2. 数据查看和基本操作
3. 数据选择和过滤
4. 数据排序和分组
5. 数据清洗
6. 数据转换
7. 数据合并
8. 时间序列处理
9. 数据读写
10. 数据透视表
```

## 7. 常用场景与最佳实践

### NumPy最佳实践
1. **避免循环**：使用NumPy内置函数替代Python循环
2. **内存管理**：合理设置数组数据类型减少内存占用
3. **广播**：利用广播机制简化代码
4. **向量化操作**：优先使用向量化函数提高性能

### Pandas最佳实践
1. **索引优化**：合理设置索引提高查询性能
2. **数据类型优化**：转换数据类型减少内存使用
3. **链式操作**：使用链式调用提高代码可读性
4. **避免`inplace=True`**：优先返回新对象，保持数据不可变性
5. **分批处理**：对大数据集使用分批处理减少内存压力

## 8. 进一步学习资源

### 官方文档
- [NumPy官方文档](https://numpy.org/doc/)
- [Pandas官方文档](https://pandas.pydata.org/docs/)

### 在线教程
- [NumPy Quickstart](https://numpy.org/doc/stable/user/quickstart.html)
- [Pandas Getting Started](https://pandas.pydata.org/docs/getting_started/index.html)
- [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/)

### 实战项目
- Kaggle数据集与比赛
- GitHub上的开源数据分析项目
- 自己的个人数据项目（如分析个人消费记录）

## 9. 总结

Pandas和NumPy是Python数据科学生态系统的基石，它们提供了从数值计算到数据分析的完整工具链。对于Java开发者来说，学习这些库可以显著提高数据处理和分析的效率，打开数据科学和机器学习的大门。

建议从基础概念开始，通过大量的练习和实战项目来掌握这些工具的使用技巧。随着学习的深入，你会发现Python在数据科学领域的强大魅力！

---

**开始你的数据科学之旅吧！**

```bash
# 运行示例代码
cd d:/idea_workspace/python-learning/stage2-advanced/examples
python 04-pandas-examples.py
python 05-numpy-examples.py
```