"""
练习2：控制流

本练习包含：
2.1 条件判断
2.2 循环练习
2.3 FizzBuzz问题
"""


# ===== 练习2.1：条件判断 =====
from unittest import result


def get_grade(score: int) -> str:
    """
    根据分数返回等级
    
    等级划分：
    - 90-100: A
    - 80-89: B
    - 70-79: C
    - 60-69: D
    - 0-59: F
    
    Args:
        score: 分数（0-100）
        
    Returns:
        str: 等级（A/B/C/D/F）
    """
    # TODO: 实现分数到等级的转换
    # 提示：使用 if-elif-else 语句
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"



# ===== 练习2.2：循环练习 =====
def print_divisible_by_3_and_5():
    """
    使用for循环打印1到100之间所有能被3和5整除的数
    """
    # TODO: 实现循环打印
    for i in range(1,100):
        if i % 3 == 0 and i % 5 == 0:
            print(i)


def factorial(n: int) -> int:
    """
    使用while循环计算1到n的阶乘
    
    Args:
        n: 正整数
        
    Returns:
        int: n的阶乘
    """
    # TODO: 使用while循环实现阶乘计算
    if n < 0:
        raise ValueError("阶乘只能计算非负整数")
    if n == 0 or n == 1:
        return 1
    result = 1
    i = 2
    while i <= n:
        result *= i
        i +=1
    return result

def is_prime(n: int) -> bool:
    """
    判断一个数是否为质数
    
    质数：大于1的自然数，除了1和它本身外没有其他因数
    
    Args:
        n: 要判断的数
        
    Returns:
        bool: 如果是质数返回True，否则返回False
    """
    # TODO: 实现质数判断
    # 提示：检查2到sqrt(n)之间是否有因数
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2:
        return True
    i = 3
    while i * i <=n:
        if n % i == 0:
            return False
        i +=2
    return False


# ===== 练习2.3：FizzBuzz问题 =====
def fizzbuzz(n: int = 100):
    """
    FizzBuzz问题
    
    打印1到n的数字，规则：
    - 如果数字能被3整除，打印"Fizz"
    - 如果数字能被5整除，打印"Buzz"
    - 如果数字能同时被3和5整除，打印"FizzBuzz"
    - 否则打印数字本身
    
    Args:
        n: 打印到n（默认100）
    """
    # TODO: 实现FizzBuzz逻辑
    for i in range(1,n+1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 5 == 0:
            print("Fizz")
        else:
            print(i)


# ===== 测试代码 =====
def test_get_grade():
    """测试等级函数"""
    print("等级函数测试:")
    test_cases = [95, 85, 75, 65, 55, 100, 0]
    for score in test_cases:
        grade = get_grade(score)
        print(f"分数 {score}: {grade}")


def test_factorial():
    """测试阶乘函数"""
    print("\n阶乘函数测试:")
    test_cases = [5, 10, 0, 1]
    for n in test_cases:
        result = factorial(n)
        print(f"{n}! = {result}")


def test_is_prime():
    """测试质数判断"""
    print("\n质数判断测试:")
    test_cases = [2, 3, 4, 17, 20, 97, 100]
    for n in test_cases:
        result = is_prime(n)
        print(f"{n} 是质数: {result}")


if __name__ == "__main__":
    print("=" * 50)
    print("练习2：控制流")
    print("=" * 50)
    
    # 运行练习2.1
    print("\n--- 练习2.1：条件判断 ---")
    test_get_grade()
    
    # 运行练习2.2
    print("\n--- 练习2.2：循环练习 ---")
    print_divisible_by_3_and_5()
    test_factorial()
    test_is_prime()
    
    # 运行练习2.3
    print("\n--- 练习2.3：FizzBuzz问题 ---")
    fizzbuzz(20)  # 先测试前20个
    
    print("\n提示：完成TODO部分后取消注释测试代码")

