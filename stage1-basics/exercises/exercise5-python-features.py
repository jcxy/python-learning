"""
练习5：Python特有特性

本练习包含：
5.1 列表推导式
5.2 生成器
5.3 装饰器
5.4 上下文管理器
"""


# ===== 练习5.1：列表推导式 =====
def exercise_5_1():
    """
    练习5.1：列表推导式

    要求：
    1. 生成1到20之间所有偶数的平方列表
    2. 从一个字符串列表中提取长度大于5的字符串
    3. 创建一个字典，键为1-10，值为键的平方
    """
    # TODO: 生成1到20之间所有偶数的平方列表
    even_squares = [x ** 2 for x in range(1,21) if x % 2 == 0 ]

    # TODO: 从字符串列表中提取长度大于5的字符串
    strings = ["apple", "banana", "kiwi", "orange", "pear", "grapefruit"]
    long_strings = [s for s in strings if len(s) > 5]

    # TODO: 创建字典，键为1-10，值为键的平方
    square_dict = {x: x ** 2 for x in range(1,11)}

    return {
        "even_squares": even_squares,
        "long_strings": long_strings,
        "square_dict": square_dict
    }


# ===== 练习5.2：生成器 =====
def fibonacci(n):
    """
    练习5.2：生成前n个斐波那契数的生成器

    斐波那契数列：1, 1, 2, 3, 5, 8, 13, 21, ...
    规则：每个数是前两个数之和

    Args:
        n: 生成的个数

    Yields:
        int: 斐波那契数
    """
    # TODO: 使用yield实现斐波那契生成器
    a,b = 0,1
    for _ in range(n):
        yield b
        a , b = b , a + b


# ===== 练习5.3：装饰器 =====
def count_calls(func):
    """
    练习5.3：统计函数被调用次数的装饰器

    要求：
    - 记录函数被调用的次数
    - 每次调用时打印调用信息
    - 可以通过函数属性访问调用次数
    """
    # TODO: 实现装饰器
    # 提示：使用嵌套函数和函数属性
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        print(f"[调用 #{wrapper.call_count}]{func.__name__}({args},{kwargs})")
        return func(*args,**kwargs)
    wrapper.call_count = 0
    return wrapper


# 使用装饰器的示例函数
@count_calls
def calculate_sum(n):
    """计算1到n的和"""
    return sum(range(1, n + 1))


# ===== 练习5.4：上下文管理器 =====
import time


class Timer:
    """
    练习5.4：测量代码块执行时间的上下文管理器

    要求：
    - 进入上下文时记录开始时间
    - 退出上下文时打印执行时间
    - 支持with语句
    """

    def __enter__(self):
        # TODO: 实现进入上下文时的逻辑
        self.start_time = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        # TODO: 实现退出上下文时的逻辑
        end_time = time.time()
        elapsed_time = end_time - self.start_time
        print(f"执行时间：{elapsed_time:.4f}秒")

# ===== 测试代码 =====
def test_list_comprehensions():
    """测试列表推导式"""
    print("列表推导式测试:")
    result = exercise_5_1()
    print(f"偶数的平方: {result['even_squares']}")
    print(f"长字符串: {result['long_strings']}")
    print(f"平方字典: {result['square_dict']}")


def test_generator():
    """测试生成器"""
    print("\n生成器测试（斐波那契数列）:")
    # 生成前10个斐波那契数
    for i, num in enumerate(fibonacci(10), 1):
        print(f"第{i}个: {num}")


def test_decorator():
    """测试装饰器"""
    print("\n装饰器测试:")
    calculate_sum(10)
    calculate_sum(100)
    calculate_sum(1000)
    # TODO: 打印函数调用次数
    print(f"calculate_sum 被调用了 {calculate_sum.call_count} 次")


def test_context_manager():
    """测试上下文管理器"""
    print("\n上下文管理器测试:")
    with Timer():
        # 模拟耗时操作
        sum(range(10000000))


if __name__ == "__main__":
    print("=" * 50)
    print("练习5：Python特有特性")
    print("=" * 50)

    # 运行测试（需要先完成TODO）
    test_list_comprehensions()
    test_generator()
    test_decorator()
    test_context_manager()

    print("\n提示：完成TODO部分后取消注释测试代码")