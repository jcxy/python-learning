"""
Python函数示例
展示Python函数的各种特性，对比Java方法
"""

# ===== 1. 基本函数定义 =====
# Java: public static int add(int a, int b) { return a + b; }
# Python: 更简洁
def add(a, b):
    return a + b

result = add(3, 5)
print(f"add(3, 5) = {result}")


# ===== 2. 默认参数 =====
# Java不支持默认参数，需要方法重载
# Python: 直接支持默认参数
def greet(name, greeting="Hello", exclamation="!"):
    return f"{greeting}, {name}{exclamation}"

print(greet("Alice"))  # 使用默认参数
print(greet("Bob", "Hi"))  # 部分使用默认参数
print(greet("Charlie", "Hey", "!!!"))  # 全部指定


# ===== 3. 关键字参数 =====
def create_profile(name, age, city="Unknown", country="Unknown"):
    return f"{name}, {age} years old, from {city}, {country}"

# 位置参数
print(create_profile("Alice", 30, "Beijing", "China"))

# 关键字参数（顺序无关）
print(create_profile(age=25, name="Bob", country="USA", city="New York"))


# ===== 4. *args - 可变位置参数 =====
# Java: public int sum(int... numbers) { }
# Python: *args
def sum_all(*args):
    total = 0
    for num in args:
        total += num
    return total

print(f"sum_all(1, 2, 3) = {sum_all(1, 2, 3)}")
print(f"sum_all(1, 2, 3, 4, 5) = {sum_all(1, 2, 3, 4, 5)}")


# ===== 5. **kwargs - 可变关键字参数 =====
# Python特有：接收任意关键字参数
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=30, city="Beijing")
print_info(title="Engineer", company="Tech Corp")


# ===== 6. 组合使用 *args 和 **kwargs =====
def complex_function(required_arg, *args, **kwargs):
    print(f"Required: {required_arg}")
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")

complex_function("required", 1, 2, 3, name="Alice", age=30)


# ===== 7. Lambda函数（类似Java的Lambda表达式） =====
# Java: Function<Integer, Integer> square = x -> x * x;
# Python: lambda更简洁
square = lambda x: x * x
print(f"square(5) = {square(5)}")

# 在列表操作中使用
numbers = [1, 2, 3, 4, 5]
squared = list[int[int][int]](map[int](lambda x: x * x, numbers))
print(f"Squared: {squared}")

# 过滤
even = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even: {even}")


# ===== 8. 类型提示（类似Java的方法签名） =====
from typing import List, Dict, Optional

def calculate_total(prices: List[float], discount: float = 0.0) -> float:
    """计算总价，支持折扣"""
    total = sum(prices)
    return total * (1 - discount)

def get_user_info(user_id: int) -> Optional[Dict[str, str]]:
    """获取用户信息，可能返回None"""
    if user_id > 0:
        return {"id": str(user_id), "name": "Alice"}
    return None

prices = [10.5, 20.0, 15.75]
total = calculate_total(prices, discount=0.1)
print(f"Total with 10% discount: {total}")


# ===== 9. 函数文档字符串（类似Java的JavaDoc） =====
def divide(a: float, b: float) -> float:
    """
    除法运算
    
    Args:
        a: 被除数
        b: 除数
        
    Returns:
        商
        
    Raises:
        ZeroDivisionError: 当除数为0时
        
    Example:
        >>> divide(10, 2)
        5.0
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

# 查看文档字符串
print(divide.__doc__)


# ===== 10. 高阶函数（函数作为参数） =====
def apply_operation(numbers: List[int], operation) -> List[int]:
    """应用操作到列表的每个元素"""
    return [operation(x) for x in numbers]

def double(x: int) -> int:
    return x * 2

def triple(x: int) -> int:
    return x * 3

numbers = [1, 2, 3, 4, 5]
doubled = apply_operation(numbers, double)
tripled = apply_operation(numbers, triple)
print(f"Doubled: {doubled}")
print(f"Tripled: {tripled}")


if __name__ == "__main__":
    print("\n=== Python函数示例完成 ===")

