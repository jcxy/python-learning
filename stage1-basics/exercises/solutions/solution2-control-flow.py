"""
练习2参考答案：控制流

本文件包含练习2的完整解答
"""


# ===== 练习2.1：条件判断 =====
def get_grade(score: int) -> str:
    """
    练习2.1答案：根据分数返回等级
    """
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
    练习2.2答案(1)：使用for循环打印1到100之间所有能被3和5整除的数
    """
    print("能被3和5整除的数:")
    for i in range(1, 101):
        if i % 3 == 0 and i % 5 == 0:
            print(i, end=" ")
    print()


def factorial(n: int) -> int:
    """
    练习2.2答案(2)：使用while循环计算1到n的阶乘
    """
    if n < 0:
        raise ValueError("阶乘只能计算非负整数")
    if n == 0 or n == 1:
        return 1

    result = 1
    i = 2
    while i <= n:
        result *= i
        i += 1
    return result


def is_prime(n: int) -> bool:
    """
    练习2.2答案(3)：判断一个数是否为质数
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    # 检查从3到sqrt(n)的奇数
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


# ===== 练习2.3：FizzBuzz问题 =====
def fizzbuzz(n: int = 100):
    """
    练习2.3答案：FizzBuzz问题
    """
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)