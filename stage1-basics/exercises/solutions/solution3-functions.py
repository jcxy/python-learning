"""
练习3参考答案：函数

本文件包含练习3的完整解答
"""


# ===== 练习3.1：基本函数 =====
from typing import Any


def add(a: float, b: float) -> float:
    """返回两个数的和"""
    return a + b


def multiply(a: float, b: float) -> float:
    """返回两个数的积"""
    return a * b


def power(base: float, exponent: int) -> float:
    """返回base的exponent次方（不使用**运算符）"""
    if exponent < 0:
        raise ValueError("指数必须是非负整数")
    if exponent == 0:
        return 1

    result = 1
    for _ in range(exponent):
        result *= base
    return result


# ===== 练习3.2：默认参数和关键字参数 =====
def create_email(name: str, domain: str = "company.com", prefix: str = "") -> str:
    """生成邮箱地址"""
    if prefix:
        return f"{prefix}.{name}@{domain}"
    return f"{name}@{domain}"


# ===== 练习3.3：可变参数 =====
def calculate_average(*numbers: float) -> float:
    """计算任意数量数字的平均值"""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def merge_dicts(**dicts) -> dict:
    """合并多个字典"""
    return dict[str, Any](**dicts)


# ===== 练习3.4：Lambda函数 =====
# Lambda函数实现
add_lambda = lambda a, b: a + b
is_even_lambda = lambda n: n % 2 == 0
to_upper_lambda = lambda s: s.upper()