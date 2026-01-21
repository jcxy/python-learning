"""
Python特有特性示例
展示Python独特的功能特性
"""

# ===== 1. 列表推导式（List Comprehensions） =====
# Java Stream的简化版，但更简洁
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 基本列表推导式
squared = [x ** 2 for x in numbers]
print(f"Squared: {squared}")

# 带条件的列表推导式
even_squared = [x ** 2 for x in numbers if x % 2 == 0]
print(f"Even squared: {even_squared}")

# 嵌套列表推导式
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print(f"Flattened: {flattened}")

# 字典推导式
square_dict = {x: x ** 2 for x in range(1, 6)}
print(f"Square dict: {square_dict}")

# 集合推导式
unique_squares = {x ** 2 for x in [-2, -1, 0, 1, 2]}
print(f"Unique squares: {unique_squares}")


# ===== 2. 生成器（Generators） =====
# 节省内存，按需生成值
def square_generator(n):
    """生成器函数（使用yield）"""
    for i in range(n):
        yield i ** 2

# 使用生成器
gen = square_generator(5)
print("Generator values:")
for value in gen:
    print(value, end=" ")
print()

# 生成器表达式（类似列表推导式，但使用圆括号）
gen_expr = (x ** 2 for x in range(5))
print(f"Generator expression: {list(gen_expr)}")


# ===== 3. 迭代器（Iterators） =====
class CountDown:
    """自定义迭代器"""
    def __init__(self, start):
        self.current = start
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

print("Countdown:")
for num in CountDown(5):
    print(num, end=" ")
print()


# ===== 4. 装饰器（Decorators） =====
# 类似Java的注解，但更强大
import time
from functools import wraps

def timing_decorator(func):
    """计时装饰器"""
    @wraps(func)  # 保留原函数的元数据
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} took {end_time - start_time:.4f} seconds")
        return result
    return wrapper

@timing_decorator
def slow_function(n):
    """一个慢函数"""
    time.sleep(0.1)
    return sum(range(n))

result = slow_function(1000)
print(f"Result: {result}")

# 带参数的装饰器
def repeat(times):
    """重复执行装饰器"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            results = []
            for _ in range(times):
                results.append(func(*args, **kwargs))
            return results
        return wrapper
    return decorator

@repeat(3)
def say_hello(name):
    return f"Hello, {name}!"

print(say_hello("Python"))


# ===== 5. 上下文管理器（Context Managers） =====
# with语句，类似Java的try-with-resources
class FileManager:
    """自定义上下文管理器"""
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        """进入with块时调用"""
        print(f"Opening {self.filename}")
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """退出with块时调用"""
        print(f"Closing {self.filename}")
        if self.file:
            self.file.close()
        return False  # 不抑制异常

# 使用上下文管理器
with FileManager("test.txt", "w") as f:
    f.write("Hello, Context Manager!")

# 使用contextlib简化
from contextlib import contextmanager

@contextmanager
def file_manager(filename, mode):
    """使用装饰器创建上下文管理器"""
    f = open(filename, mode)
    try:
        yield f
    finally:
        f.close()

with file_manager("test2.txt", "w") as f:
    f.write("Hello, Contextlib!")


# ===== 6. 解包（Unpacking） =====
# 优雅的变量赋值
coordinates = (3, 4)
x, y = coordinates  # 元组解包
print(f"Coordinates: x={x}, y={y}")

# 扩展解包
numbers = [1, 2, 3, 4, 5]
first, *middle, last = numbers
print(f"First: {first}, Middle: {middle}, Last: {last}")

# 字典解包
def greet(name, age):
    return f"{name} is {age} years old"

person = {"name": "Alice", "age": 30}
print(greet(**person))  # 字典解包为关键字参数


# ===== 7. 切片（Slicing） =====
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(f"First 3: {numbers[:3]}")
print(f"Last 3: {numbers[-3:]}")
print(f"Middle: {numbers[3:7]}")
print(f"Every 2nd: {numbers[::2]}")
print(f"Reversed: {numbers[::-1]}")


# ===== 8. enumerate和zip =====
# enumerate: 同时获取索引和值
fruits = ["apple", "banana", "orange"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# zip: 并行迭代多个序列
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
cities = ["Beijing", "Shanghai", "Guangzhou"]

for name, age, city in zip(names, ages, cities):
    print(f"{name}, {age}, lives in {city}")


# ===== 9. 集合操作 =====
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

print(f"Union: {set1 | set2}")
print(f"Intersection: {set1 & set2}")
print(f"Difference: {set1 - set2}")
print(f"Symmetric difference: {set1 ^ set2}")


# ===== 10. 条件表达式（三元运算符） =====
# Java: int max = a > b ? a : b;
# Python: value_if_true if condition else value_if_false
a, b = 10, 20
max_value = a if a > b else b
print(f"Max of {a} and {b}: {max_value}")


if __name__ == "__main__":
    print("\n=== Python特有特性示例完成 ===")

