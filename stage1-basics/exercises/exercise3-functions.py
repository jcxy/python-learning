"""
练习3：函数

本练习包含：
3.1 基本函数
3.2 默认参数和关键字参数
3.3 可变参数
3.4 Lambda函数
"""


# ===== 练习3.1：基本函数 =====
from cProfile import label
from typing import Any
from unittest import result


def add(a: float, b: float) -> float:
    """
    返回两个数的和
    
    Args:
        a: 第一个数
        b: 第二个数
        
    Returns:
        float: 两数之和
    """
    # TODO: 实现加法
    return a + b


def multiply(a: float, b: float) -> float:
    """
    返回两个数的积
    
    Args:
        a: 第一个数
        b: 第二个数
        
    Returns:
        float: 两数之积
    """
    # TODO: 实现乘法
    return a * b


def power(base: float, exponent: int) -> float:
    """
    返回base的exponent次方（不使用**运算符）
    
    Args:
        base: 底数
        exponent: 指数（非负整数）
        
    Returns:
        float: base的exponent次方
    """
    # TODO: 实现幂运算（不使用**运算符）
    # 提示：使用循环
    if exponent < 0:
        raise ValueError("指数必须是负数")
    if exponent == 0:
        return 1
    result = 1
    for _ in range(exponent):
        result *= base
    return result
    


# ===== 练习3.2：默认参数和关键字参数 =====
def create_email(name: str, domain: str = "company.com", prefix: str = "") -> str:
    """
    生成邮箱地址
    
    规则：
    - 如果prefix为空，邮箱为 name@domain
    - 如果prefix不为空，邮箱为 prefix.name@domain
    
    示例：
    - create_email("alice") -> "alice@company.com"
    - create_email("bob", "gmail.com") -> "bob@gmail.com"
    - create_email("charlie", prefix="admin") -> "admin.charlie@company.com"
    
    Args:
        name: 用户名
        domain: 域名（默认"company.com"）
        prefix: 前缀（默认空字符串）
        
    Returns:
        str: 邮箱地址
    """
    # TODO: 实现邮箱地址生成
    if prefix:
        return f"{prefix}.{name}@{domain}"
    return f"{name}@{domain}"


# ===== 练习3.3：可变参数 =====
def calculate_average(*numbers: float) -> float:
    """
    计算任意数量数字的平均值
    
    Args:
        *numbers: 可变数量的数字参数
        
    Returns:
        float: 平均值
    """
    # TODO: 实现平均值计算
    # 提示：使用*args
    if not numbers:
        return 0
    return sum(numbers)/len(numbers) 


def merge_dicts(**dicts) -> dict:
    """
    合并多个字典（使用**kwargs）
    
    注意：如果多个字典有相同的键，后面的值会覆盖前面的值
    
    Args:
        **dicts: 可变数量的字典参数
        
    Returns:
        dict: 合并后的字典
    """
    # TODO: 实现字典合并
    # 提示：使用**kwargs
    return dict[str,Any](**dicts);


# ===== 练习3.4：Lambda函数 =====
# TODO: 使用lambda函数实现以下功能：

# 1. 计算两个数的和
add_lambda = lambda a,b: a + b  # TODO: 使用lambda实现

# 2. 判断一个数是否为偶数
is_even_lambda = lambda a: a % 2 == 0  # TODO: 使用lambda实现

# 3. 将一个字符串转换为大写
to_upper_lambda = lambda s: s.upper()  # TODO: 使用lambda实现


# ===== 测试代码 =====
def test_basic_functions():
    """测试基本函数"""
    print("基本函数测试:")
    print(f"add(3, 5) = {add(3, 5)}")
    print(f"multiply(4, 7) = {multiply(4, 7)}")
    print(f"power(2, 8) = {power(2, 8)}")


def test_create_email():
    """测试邮箱生成"""
    print("\n邮箱生成测试:")
    print(f"create_email('alice') = {create_email('alice')}")
    print(f"create_email('bob', 'gmail.com') = {create_email('bob', 'gmail.com')}")
    print(f"create_email('charlie', prefix='admin') = {create_email('charlie', prefix='admin')}")


def test_variable_args():
    """测试可变参数"""
    print("\n可变参数测试:")
    print(f"calculate_average(1, 2, 3, 4, 5) = {calculate_average(1, 2, 3, 4, 5)}")
    print(f"calculate_average(10, 20, 30) = {calculate_average(10, 20, 30)}")
    
    dict1 = {"a": 1, "b": 2}
    dict2 = {"c": 3, "d": 4}
    dict3 = {"a": 10, "e": 5}
    merged = merge_dicts(**dict1, **dict2, **dict3)
    print(f"merge_dicts: {merged}")


def test_lambda():
    """测试Lambda函数"""
    print("\nLambda函数测试:")
    if add_lambda:
        print(f"add_lambda(3, 5) = {add_lambda(3, 5)}")
    if is_even_lambda:
        print(f"is_even_lambda(4) = {is_even_lambda(4)}")
        print(f"is_even_lambda(5) = {is_even_lambda(5)}")
    if to_upper_lambda:
        print(f"to_upper_lambda('hello') = {to_upper_lambda('hello')}")


if __name__ == "__main__":
    print("=" * 50)
    print("练习3：函数")
    print("=" * 50)
    
    # 运行测试（需要先完成TODO）
    # test_basic_functions()
    # test_create_email()
    # test_variable_args()
    # test_lambda()
    
    print("\n提示：完成TODO部分后取消注释测试代码")

