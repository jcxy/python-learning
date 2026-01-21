"""
练习5参考答案：Python特有特性

本文件包含练习5的完整解答
"""
import time


# ===== 练习5.1：列表推导式 =====
def exercise_5_1():
    """练习5.1答案：列表推导式"""

    # 生成1到20之间所有偶数的平方列表
    even_squares = [x ** 2 for x in range(1, 21) if x % 2 == 0]

    # 从字符串列表中提取长度大于5的字符串
    strings = ["apple", "banana", "kiwi", "orange", "pear", "grapefruit"]
    long_strings = [s for s in strings if len(s) > 5]

    # 创建字典，键为1-10，值为键的平方
    square_dict = {x: x ** 2 for x in range(1, 11)}

    return {
        "even_squares": even_squares,
        "long_strings": long_strings,
        "square_dict": square_dict
    }


# ===== 练习5.2：生成器 =====
def fibonacci(n):
    """练习5.2答案：生成前n个斐波那契数的生成器"""
    a, b = 0, 1
    for _ in range(n):
        yield b
        a, b = b, a + b


# ===== 练习5.3：装饰器 =====
def count_calls(func):
    """练习5.3答案：统计函数被调用次数的装饰器"""

    def wrapper(*args, **kwargs):
        # 增加调用计数
        wrapper.call_count += 1
        # 打印调用信息
        print(f"[调用 #{wrapper.call_count}] {func.__name__}({args}, {kwargs})")
        # 调用原函数
        return func(*args, **kwargs)

    # 初始化调用计数
    wrapper.call_count = 0
    return wrapper


@count_calls
def calculate_sum(n):
    """计算1到n的和"""
    return sum(range(1, n + 1))


# ===== 练习5.4：上下文管理器 =====
class Timer:
    """练习5.4答案：测量代码块执行时间的上下文管理器"""

    def __enter__(self):
        """进入上下文时记录开始时间"""
        self.start_time = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """退出上下文时打印执行时间"""
        end_time = time.time()
        elapsed_time = end_time - self.start_time
        print(f"执行时间: {elapsed_time:.4f} 秒")
        return False
