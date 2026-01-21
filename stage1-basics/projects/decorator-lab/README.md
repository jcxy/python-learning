# 装饰器练习项目

## 项目目标

深入理解Python装饰器（Decorators）的使用，掌握函数式编程和元编程技巧。

## 学习要点

- **闭包（Closures）**: 理解函数嵌套和变量作用域
- **装饰器基础**: @语法糖、wraps保留元信息
- **带参数装饰器**: 装饰器工厂模式
- **类装饰器**: 使用类实现装饰器
- **装饰器堆叠**: 多个装饰器的执行顺序

## 装饰器应用场景

| 场景 | 装饰器作用 | 类似Java概念 |
|------|-----------|-------------|
| 日志记录 | 记录函数调用信息 | AOP切面日志 |
| 性能监控 | 测量执行时间 | 性能监控拦截器 |
| 缓存 | 缓存返回结果 | @Cacheable注解 |
| 权限验证 | 检查调用权限 | @PreAuthorize注解 |
| 重试机制 | 失败自动重试 | @Retryable注解 |
| 单例模式 | 确保唯一实例 | Singleton模式 |
| 异常处理 | 统一异常处理 | @ExceptionHandler |

## 练习任务

### 任务1: 基础装饰器

实现日志装饰器：

```python
# 要求：
# 1. 记录函数调用前的参数
# 2. 记录函数返回值
# 3. 记录函数执行时间
# 4. 保留原函数的__name__和__doc__

def log_decorator(func):
    """日志装饰器"""
    def wrapper(*args, **kwargs):
        # 实现装饰逻辑
        pass
    return wrapper

# 使用示例
@log_decorator
def add(a, b):
    """两数相加"""
    return a + b

# 预期输出：
# Calling add with args=(1, 2), kwargs={}
# add returned: 3
# Execution time: 0.0001s
```

### 任务2: 带参数的装饰器

实现可配置的装饰器：

```python
# 要求：
# 1. 实现一个重试装饰器，可配置重试次数
# 2. 实现一个缓存装饰器，可配置缓存大小

def retry(max_attempts=3, delay=1):
    """重试装饰器工厂"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            # 实现重试逻辑
            pass
        return wrapper
    return decorator

@retry(max_attempts=5, delay=2)
def unstable_function():
    """可能失败的不稳定函数"""
    import random
    if random.random() < 0.7:
        raise Exception("Random failure!")
    return "Success"
```

### 任务3: 性能监控装饰器

实现函数性能分析：

```python
# 要求：
# 1. 测量函数执行时间
# 2. 统计函数调用次数
# 3. 记录最长/最短执行时间
# 4. 打印性能报告

class PerformanceMonitor:
    """性能监控类装饰器"""

    def __init__(self, func):
        self.func = func
        self.call_count = 0
        self.total_time = 0
        self.min_time = float('inf')
        self.max_time = 0

    def __call__(self, *args, **kwargs):
        # 实现性能监控逻辑
        pass

    def report(self):
        """打印性能报告"""
        pass
```

### 任务4: 缓存装饰器

实现LRU缓存装饰器：

```python
# 要求：
# 1. 缓存函数结果
# 2. 限制缓存大小
# 3. LRU（最近最少使用）淘汰策略
# 4. 支持清除缓存

def cache(max_size=128):
    """LRU缓存装饰器"""
    def decorator(func):
        cache_dict = {}
        cache_order = []

        def wrapper(*args, **kwargs):
            # 实现缓存逻辑
            pass

        def clear_cache():
            """清除缓存"""
            pass

        wrapper.clear = clear_cache
        return wrapper
    return decorator

@cache(max_size=3)
def fibonacci(n):
    """计算斐波那契数列"""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
```

### 任务5: 类型检查装饰器

实现运行时类型检查：

```python
# 要求：
# 1. 检查参数类型
# 2. 检查返回值类型
# 3. 类型不匹配时抛出TypeError

def type_check(*param_types, return_type=None):
    """类型检查装饰器"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            # 实现类型检查逻辑
            pass
        return wrapper
    return decorator

@type_check(int, int, return_type=int)
def multiply(a: int, b: int) -> int:
    return a * b

# 正确调用
multiply(3, 4)  # 12

# 错误调用（应该抛出异常）
multiply("3", 4)  # TypeError: Expected int, got str
```

### 任务6: 权限验证装饰器

实现简单的权限系统：

```python
# 要求：
# 1. 检查用户是否登录
# 2. 检查用户是否有权限
# 3. 支持多个角色

class User:
    """用户类"""
    def __init__(self, username, roles=None):
        self.username = username
        self.roles = roles or []

# 当前用户上下文
current_user = None

def require_auth(func):
    """要求登录"""
    pass

def require_roles(*roles):
    """要求特定角色"""
    pass

@require_auth
def get_profile():
    return "Profile data"

@require_roles('admin', 'moderator')
def delete_user(user_id):
    return f"User {user_id} deleted"
```

### 任务7: 单例装饰器

实现单例模式：

```python
# 要求：
# 1. 确保类只有一个实例
# 2. 支持多线程安全（可选）
# 3. 支持重置单例

def singleton(cls):
    """单例类装饰器"""
    instances = {}

    def get_instance(*args, **kwargs):
        # 实现单例逻辑
        pass

    return get_instance

@singleton
class Database:
    """数据库连接类（应该是单例）"""
    def __init__(self):
        print("Creating database connection...")

    def query(self, sql):
        return f"Executing: {sql}"
```

### 任务8: 异常处理装饰器

实现统一异常处理：

```python
# 要求：
# 1. 捕获指定类型的异常
# 2. 记录异常信息
# 3. 返回默认值或重新抛出

def handle_exceptions(*exception_types, default=None, log=True):
    """异常处理装饰器"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            # 实现异常处理逻辑
            pass
        return wrapper
    return decorator

@handle_exceptions(ValueError, TypeError, default=0)
def safe_divide(a, b):
    return a / b

safe_divide(10, 0)  # 返回默认值0，不崩溃
safe_divide("10", 2)  # 返回默认值0
```

## 实现提示

### 装饰器基础结构
```python
from functools import wraps

def my_decorator(func):
    @wraps(func)  # 保留原函数的元信息
    def wrapper(*args, **kwargs):
        # 前置处理
        result = func(*args, **kwargs)
        # 后置处理
        return result
    return wrapper
```

### 带参数装饰器
```python
def decorator_with_args(arg1, arg2):
    def actual_decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # 可以使用arg1, arg2
            return func(*args, **kwargs)
        return wrapper
    return actual_decorator
```

### 类装饰器
```python
class ClassDecorator:
    def __init__(self, func):
        self.func = func
        self.call_count = 0

    def __call__(self, *args, **kwargs):
        self.call_count += 1
        return self.func(*args, **kwargs)
```

### 装饰器堆叠
```python
@decorator1
@decorator2
@decorator3
def my_function():
    pass

# 执行顺序：decorator3 -> decorator2 -> decorator1
# 从下到上应用，从上到下执行
```

## Java vs Python 对比

| Java | Python |
|------|--------|
| @Override 注解（编译时） | @decorator 函数（运行时） |
| @Transactional AOP | @transactional 装饰器 |
| @Cacheable 注解 | @lru_cache 装饰器 |
| 必须使用代理或AOP框架 | 内置装饰器语法 |
| 注解本身无逻辑 | 装饰器是可执行代码 |

## 项目结构

```
decorator-lab/
├── README.md
├── solution.py           # 参考实现
├── decorators.py         # 你要实现的装饰器
├── test_decorators.py    # 测试代码
└── examples/             # 使用示例
```

## 验收标准

- [ ] 实现所有8个装饰器
- [ ] 正确使用@wraps保留函数元信息
- [ ] 理解装饰器的执行顺序
- [ ] 代码有适当的类型注解
- [ ] 通过所有测试用例

## 扩展练习

1. 实现异步函数的装饰器（async/await）
2. 实现参数验证装饰器（类似Pydantic）
3. 实现函数调用链追踪装饰器
4. 实现性能瓶颈分析装饰器
5. 使用装饰器实现简单的依赖注入

## 学习资源

- PEP 318 - Decorators for Functions and Methods
- functools.wraps 文档
- Python装饰器高级用法

## 常见错误

### 忘记使用@wraps
```python
# 错误：丢失原函数信息
def bad_decorator(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

# 正确：保留原函数信息
from functools import wraps
def good_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper
```

### 装饰器执行顺序混淆
```python
@decorator_a
@decorator_b
def func():
    pass

# 应用顺序：decorator_b(decorator_a(func))
# 执行顺序：decorator_a的wrapper -> decorator_b的wrapper -> func
```