"""
Python高级特性示例 - 元类、描述符、类型注解
面向有Java经验的开发者，展示Python的元编程能力
"""

# ============================================================
# 1. 类型注解 (Type Hints)
# ============================================================
# 对比Java：
# Java: List<String> names = new ArrayList<>();
# Python: names: List[str] = []

from typing import List, Dict, Optional, Union, Callable, Any, TypeVar, Generic
from dataclasses import dataclass
from enum import Enum


# 基本类型注解
def greet(name: str, age: int) -> str:
    """带类型注解的函数"""
    return f"Hello {name}, you are {age} years old"


# 可选类型
def find_user(user_id: int) -> Optional[Dict[str, Any]]:
    """返回用户字典或None"""
    if user_id == 1:
        return {"id": user_id, "name": "Alice"}
    return None


# 联合类型
def process_value(value: Union[int, str]) -> str:
    """接受int或str"""
    return f"Value: {value}"


# 泛型
T = TypeVar('T')


def first(items: List[T]) -> Optional[T]:
    """返回列表第一个元素"""
    return items[0] if items else None


# 使用dataclass代替POJO
@dataclass
class User:
    """用户类（类似Java的Record）"""
    id: int
    name: str
    email: str
    active: bool = True

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "active": self.active
        }


# 泛型类
class Container(Generic[T]):
    """泛型容器类"""

    def __init__(self, value: T):
        self.value = value

    def get(self) -> T:
        return self.value


# ============================================================
# 2. 描述符 (Descriptors)
# ============================================================
# 描述符是Python中实现属性管理的强大机制
# 对比Java：类似Java的getter/setter，但更强大和灵活


class ValidationDescriptor:
    """验证描述符：确保属性值符合要求"""

    def __init__(self, name: str, type_: type, validator: Optional[Callable] = None):
        self.name = name
        self.type = type_
        self.validator = validator

    def __get__(self, instance, owner):
        """获取属性值"""
        if instance is None:
            return self
        return instance.__dict__.get(f"_{self.name}")

    def __set__(self, instance, value):
        """设置属性值"""
        # 类型检查
        if not isinstance(value, self.type):
            raise TypeError(f"{self.name} must be {self.type.__name__}")

        # 自定义验证
        if self.validator and not self.validator(value):
            raise ValueError(f"Invalid value for {self.name}: {value}")

        instance.__dict__[f"_{self.name}"] = value

    def __delete__(self, instance):
        """删除属性"""
        raise AttributeError(f"Cannot delete {self.name}")


# 使用描述符的类
class Person:
    """使用描述符进行属性验证的Person类"""

    name = ValidationDescriptor("name", str, lambda x: len(x) > 0)
    age = ValidationDescriptor("age", int, lambda x: x >= 0 and x <= 150)
    email = ValidationDescriptor("email", str, lambda x: "@" in x)

    def __init__(self, name: str, age: int, email: str):
        self.name = name
        self.age = age
        self.email = email


# 描述符示例2：懒加载
class LazyProperty:
    """懒加载描述符：只在首次访问时计算值"""

    def __init__(self, func: Callable):
        self.func = func
        self.name = func.__name__

    def __get__(self, instance, owner):
        if instance is None:
            return self
        # 计算并缓存值
        value = self.func(instance)
        setattr(instance, self.name, value)
        return value


class Database:
    """数据库连接类（懒加载示例）"""

    def __init__(self, connection_string: str):
        self.connection_string = connection_string

    @LazyProperty
    def connection(self):
        """懒加载：只在首次访问时建立连接"""
        print(f"Connecting to database: {self.connection_string}...")
        # 模拟建立连接
        return f"Connection to {self.connection_string}"


# ============================================================
# 3. 元类 (Metaclasses)
# ============================================================
# 元类是创建类的"类"
# 对比Java：类似Java的注解处理器，但更强大


class SingletonMeta(type):
    """单例模式元类"""

    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class DatabaseConnection(metaclass=SingletonMeta):
    """使用元类实现单例模式的数据库连接类"""

    def __init__(self):
        print("Creating database connection...")

    def query(self, sql: str):
        return f"Executing: {sql}"


# 元类示例2：自动注册
class RegisteredMeta(type):
    """自动将类注册到字典中的元类"""

    registry = {}

    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        if name != "BaseModel":  # 不注册基类
            mcs.registry[name] = cls
        return cls


class BaseModel(metaclass=RegisteredMeta):
    """所有模型继承此基类，会自动注册"""

    pass


class User(BaseModel):
    pass


class Product(BaseModel):
    pass


# 元类示例3：自动添加方法
class ValidatorMeta(type):
    """自动添加validate方法的元类"""

    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)

        # 为类添加validate方法
        def validate(self):
            """验证所有属性"""
            results = []
            for key, value in self.__dict__.items():
                if not key.startswith("_"):
                    results.append(f"{key}: {value}")
            return results

        cls.validate = validate
        return cls


class ValidatedModel(metaclass=ValidatorMeta):
    """自动获得validate方法"""

    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)


# ============================================================
# 4. 属性装饰器 (Property Decorator)
# ============================================================
# 类似Java的getter/setter，但更简洁


class Temperature:
    """温度类：演示@property装饰器"""

    def __init__(self, celsius: float):
        self._celsius = celsius

    @property
    def celsius(self) -> float:
        """获取摄氏度"""
        return self._celsius

    @celsius.setter
    def celsius(self, value: float):
        """设置摄氏度"""
        if value < -273.15:
            raise ValueError("Temperature below -273.15°C is not possible")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        """获取华氏度（计算属性）"""
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value: float):
        """设置华氏度"""
        self._celsius = (value - 32) * 5 / 9


# ============================================================
# 5. __slots__ 优化
# ============================================================
# __slots__可以节省内存，禁止动态添加属性


class SlottedClass:
    """使用__slots__的类"""
    __slots__ = ['x', 'y']  # 只允许x和y属性

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y


class RegularClass:
    """普通类"""

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y


# ============================================================
# 6. 上下文管理器 (Context Managers)
# ============================================================
# 对比Java：try-with-resources


class Timer:
    """计时器上下文管理器"""

    def __init__(self, name: str = "Operation"):
        self.name = name
        self.elapsed = 0.0

    def __enter__(self):
        import time
        self.start_time = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        import time
        self.elapsed = time.time() - self.start_time
        print(f"{self.name} took {self.elapsed:.4f} seconds")
        return False


# 使用contextlib简化
from contextlib import contextmanager


@contextmanager
def timer(name: str = "Operation"):
    """使用contextmanager装饰器创建上下文管理器"""
    import time
    start = time.time()
    yield
    elapsed = time.time() - start
    print(f"{name} took {elapsed:.4f} seconds")


# ============================================================
# 示例运行
# ============================================================


def demo_type_hints():
    """演示类型注解"""
    print("=" * 50)
    print("类型注解示例")
    print("=" * 50)

    print(greet("Alice", 30))
    print(f"Find user: {find_user(1)}")
    print(f"First item: {first([1, 2, 3])}")

    user = User(1, "Bob", "bob@example.com")
    print(f"User: {user}")
    print(f"User dict: {user.to_dict()}")


def demo_descriptors():
    """演示描述符"""
    print("\n" + "=" * 50)
    print("描述符示例")
    print("=" * 50)

    # 验证描述符
    try:
        person = Person("Alice", 30, "alice@example.com")
        print(f"Person created: {person.name}, {person.age}, {person.email}")
    except (TypeError, ValueError) as e:
        print(f"Error: {e}")

    # 懒加载描述符
    db = Database("postgresql://localhost/mydb")
    print("Database object created (not connected yet)")
    result = db.connection  # 首次访问时才连接
    print(f"Got connection: {result}")
    result2 = db.connection  # 使用缓存
    print(f"Got connection again: {result2}")


def demo_metaclasses():
    """演示元类"""
    print("\n" + "=" * 50)
    print("元类示例")
    print("=" * 50)

    # 单例模式
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    print(f"db1 is db2: {db1 is db2}")  # True

    # 自动注册
    print(f"Registered models: {list(RegisteredMeta.registry.keys())}")

    # 自动添加方法
    model = ValidatedModel(name="Test", value=123)
    print(f"Validated model: {model.validate()}")


def demo_properties():
    """演示属性装饰器"""
    print("\n" + "=" * 50)
    print("属性装饰器示例")
    print("=" * 50)

    temp = Temperature(25)
    print(f"Celsius: {temp.celsius}°C")
    print(f"Fahrenheit: {temp.fahrenheit}°F")

    temp.fahrenheit = 100
    print(f"After setting to 100°F: {temp.celsius}°C")


def demo_context_managers():
    """演示上下文管理器"""
    print("\n" + "=" * 50)
    print("上下文管理器示例")
    print("=" * 50)

    # 使用类方式
    with Timer("Data processing"):
        sum(range(1000000))

    # 使用装饰器方式
    with timer("List comprehension"):
        [x ** 2 for x in range(100000)]


def main():
    """运行所有示例"""
    demo_type_hints()
    demo_descriptors()
    demo_metaclasses()
    demo_properties()
    demo_context_managers()


if __name__ == '__main__':
    main()