"""
装饰器练习项目 - 参考解答
涵盖闭包、装饰器、类装饰器、装饰器堆叠等Python高级特性
import time
import random
from functools import wraps
from typing import Any, Callable, Dict, List, Optional, Type


# ==================== 任务1: 基础装饰器 ====================
def log_decorator(func: Callable) -> Callable:
    """日志装饰器：记录函数调用、返回值和执行时间"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        # 记录调用信息
        args_str = ", ".join(repr(arg) for arg in args)
        kwargs_str = ", ".join(f"{k}={v!r}" for k, v in kwargs.items())
        all_args = ", ".join(filter(None, [args_str, kwargs_str]))
        print(f"Calling {func.__name__}({all_args})")

        # 记录开始时间
        start_time = time.time()

        # 执行函数
        try:
            result = func(*args, **kwargs)
            print(f"{func.__name__} returned: {result!r}")
        except Exception as e:
            print(f"{func.__name__} raised: {type(e).__name__}: {e}")
            raise

        # 记录执行时间
        end_time = time.time()
        execution_time = end_time - start_time
        print(f"Execution time: {execution_time:.4f}s")

        return result

    return wrapper


# ==================== 任务2: 带参数的装饰器 ====================
def retry(max_attempts: int = 3, delay: float = 1) -> Callable:
    """重试装饰器工厂"""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt < max_attempts:
                        print(f"Attempt {attempt} failed, retrying in {delay}s...")
                        time.sleep(delay)
                    else:
                        print(f"All {max_attempts} attempts failed.")
            raise last_exception
        return wrapper
    return decorator


# ==================== 任务3: 性能监控装饰器 ====================
class PerformanceMonitor:
    """性能监控类装饰器"""

    def __init__(self, func: Callable):
        self.func = func
        self.call_count = 0
        self.total_time = 0
        self.min_time = float('inf')
        self.max_time = 0

    def __call__(self, *args, **kwargs):
        """调用时执行监控逻辑"""
        start_time = time.time()
        result = self.func(*args, **kwargs)
        end_time = time.time()

        execution_time = end_time - start_time
        self.call_count += 1
        self.total_time += execution_time
        self.min_time = min(self.min_time, execution_time)
        self.max_time = max(self.max_time, execution_time)

        return result

    def report(self) -> None:
        """打印性能报告"""
        if self.call_count == 0:
            print("Function never called.")
            return

        avg_time = self.total_time / self.call_count
        print(f"\nPerformance Report for {self.func.__name__}:")
        print(f"  Call count: {self.call_count}")
        print(f"  Total time: {self.total_time:.4f}s")
        print(f"  Average time: {avg_time:.4f}s")
        print(f"  Min time: {self.min_time:.4f}s")
        print(f"  Max time: {self.max_time:.4f}s")


# ==================== 任务4: 缓存装饰器 ====================
def cache(max_size: int = 128) -> Callable:
    """LRU缓存装饰器"""
    cache_dict: Dict = {}
    cache_order: List = []

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            # 创建缓存键（args + kwargs的有序表示）
            key = (args, tuple(sorted(kwargs.items())))

            # 检查缓存
            if key in cache_dict:
                # 更新顺序（移到末尾）
                cache_order.remove(key)
                cache_order.append(key)
                return cache_dict[key]

            # 执行函数
            result = func(*args, **kwargs)

            # 存入缓存
            cache_dict[key] = result
            cache_order.append(key)

            # 检查缓存大小
            if len(cache_order) > max_size:
                # 移除最旧的缓存项
                oldest_key = cache_order.pop(0)
                del cache_dict[oldest_key]

            return result

        def clear_cache() -> None:
            """清除缓存"""
            cache_dict.clear()
            cache_order.clear()
            print(f"Cache cleared for {func.__name__}")

        wrapper.clear = clear_cache
        return wrapper

    return decorator


# ==================== 任务5: 类型检查装饰器 ====================
def type_check(*param_types: Type, return_type: Optional[Type] = None) -> Callable:
    """类型检查装饰器"""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            # 检查位置参数类型
            for i, (arg, expected_type) in enumerate(zip(args, param_types)):
                if not isinstance(arg, expected_type):
                    raise TypeError(
                        f"Argument {i} expected {expected_type.__name__}, "
                        f"got {type(arg).__name__}"
                    )

            # 检查关键字参数类型（需要从函数签名获取）
            # 这里简化处理，只检查位置参数

            # 执行函数
            result = func(*args, **kwargs)

            # 检查返回值类型
            if return_type is not None and not isinstance(result, return_type):
                raise TypeError(
                    f"Return value expected {return_type.__name__}, "
                    f"got {type(result).__name__}"
                )

            return result
        return wrapper
    return decorator


# ==================== 任务6: 权限验证装饰器 ====================
class User:
    """用户类"""
    def __init__(self, username: str, roles: Optional[List[str]] = None):
        self.username = username
        self.roles = roles or []

    def has_role(self, role: str) -> bool:
        return role in self.roles


# 全局当前用户上下文
_current_user: Optional[User] = None


def get_current_user() -> Optional[User]:
    """获取当前登录用户"""
    return _current_user


def set_current_user(user: Optional[User]) -> None:
    """设置当前登录用户"""
    global _current_user
    _current_user = user


def require_auth(func: Callable) -> Callable:
    """要求登录装饰器"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        user = get_current_user()
        if user is None:
            raise PermissionError("Authentication required. Please login first.")
        return func(*args, **kwargs)
    return wrapper


def require_roles(*roles: str) -> Callable:
    """要求特定角色装饰器"""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            user = get_current_user()
            if user is None:
                raise PermissionError("Authentication required.")
            if not any(user.has_role(role) for role in roles):
                raise PermissionError(
                    f"Permission denied. Required roles: {', '.join(roles)}"
                )
            return func(*args, **kwargs)
        return wrapper
    return decorator


# ==================== 任务7: 单例装饰器 ====================
def singleton(cls: type) -> Callable:
    """单例类装饰器"""
    instances: Dict = {}

    @wraps(cls)
    def get_instance(*args, **kwargs):
        # 创建唯一键（基于参数）
        key = (cls, args, tuple(sorted(kwargs.items())))

        if key not in instances:
            instances[key] = cls(*args, **kwargs)
        return instances[key]

    @classmethod
    def reset(cls_instance, *args, **kwargs):
        """重置单例"""
        key = (cls, args, tuple(sorted(kwargs.items())))
        if key in instances:
            del instances[key]

    get_instance.reset = reset
    return get_instance


# ==================== 任务8: 异常处理装饰器 ====================
def handle_exceptions(*exception_types: Type, default: Any = None, log: bool = True) -> Callable:
    """异常处理装饰器"""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except exception_types as e:
                if log:
                    print(f"Exception in {func.__name__}: {type(e).__name__}: {e}")
                return default
        return wrapper
    return decorator


# ==================== 测试和演示 ====================
@log_decorator
def add(a: int, b: int) -> int:
    """两数相加"""
    return a + b


@retry(max_attempts=3, delay=0.5)
def unstable_function() -> str:
    """可能失败的不稳定函数"""
    if random.random() < 0.5:
        raise Exception("Random failure!")
    return "Success"


@PerformanceMonitor
def factorial(n: int) -> int:
    """计算阶乘"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


@cache(max_size=3)
def fibonacci(n: int) -> int:
    """计算斐波那契数列"""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


@type_check(int, int, return_type=int)
def multiply(a: int, b: int) -> int:
    return a * b


@require_auth
def get_profile() -> str:
    user = get_current_user()
    return f"Profile data for {user.username}"


@require_roles('admin', 'moderator')
def delete_user(user_id: int) -> str:
    return f"User {user_id} deleted"


@singleton
class Database:
    """数据库连接类（单例）"""

    def __init__(self, connection_string: str = "default"):
        print(f"Creating database connection: {connection_string}")
        self.connection_string = connection_string

    def query(self, sql: str) -> str:
        return f"Executing: {sql}"


@handle_exceptions(ZeroDivisionError, TypeError, default=0)
def safe_divide(a: float, b: float) -> float:
    return a / b


def main():
    """运行所有装饰器示例"""

    print("=" * 70)
    print("任务1: 基础日志装饰器")
    print("=" * 70)
    result = add(10, 20)

    print("\n" + "=" * 70)
    print("任务2: 重试装饰器")
    print("=" * 70)
    try:
        result = unstable_function()
        print(f"Result: {result}")
    except Exception as e:
        print(f"Finally failed: {e}")

    print("\n" + "=" * 70)
    print("任务3: 性能监控装饰器")
    print("=" * 70)
    for i in range(5):
        factorial(10)
    factorial.report()

    print("\n" + "=" * 70)
    print("任务4: 缓存装饰器")
    print("=" * 70)
    print("Calculating fibonacci(30) with cache:")
    start = time.time()
    result = fibonacci(30)
    elapsed = time.time() - start
    print(f"Result: {result}, Time: {elapsed:.4f}s")

    print("\n" + "=" * 70)
    print("任务5: 类型检查装饰器")
    print("=" * 70)
    print(f"multiply(3, 4) = {multiply(3, 4)}")
    try:
        multiply("3", 4)
    except TypeError as e:
        print(f"Error: {e}")

    print("\n" + "=" * 70)
    print("任务6: 权限验证装饰器")
    print("=" * 70)

    # 未登录
    try:
        get_profile()
    except PermissionError as e:
        print(f"Error: {e}")

    # 普通用户登录
    set_current_user(User("alice", ["user"]))
    print(f"get_profile(): {get_profile()}")

    # 普通用户尝试删除
    try:
        delete_user(123)
    except PermissionError as e:
        print(f"Error: {e}")

    # 管理员登录
    set_current_user(User("admin", ["admin", "user"]))
    print(f"delete_user(123): {delete_user(123)}")

    print("\n" + "=" * 70)
    print("任务7: 单例装饰器")
    print("=" * 70)
    db1 = Database("server1")
    db2 = Database("server1")
    db3 = Database("server2")
    print(f"db1 is db2: {db1 is db2}")
    print(f"db1 is db3: {db1 is db3}")

    print("\n" + "=" * 70)
    print("任务8: 异常处理装饰器")
    print("=" * 70)
    print(f"safe_divide(10, 2) = {safe_divide(10, 2)}")
    print(f"safe_divide(10, 0) = {safe_divide(10, 0)}")
    print(f"safe_divide('10', 2) = {safe_divide('10', 2)}")


if __name__ == '__main__':
    main()