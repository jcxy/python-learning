"""
阶段2练习题参考解答
包含元类、描述符、标准库、异步编程、Pandas、测试等练习的完整实现
"""
# ============================================================
# 练习1: 高级特性
# ============================================================
from argparse import Namespace
from pyexpat import errors


class BalanceDescriptor:
    """余额描述符"""
    # 实现描述符协议
    def __init__(self,name : str):
        self.name = name
    def __get__(self,instance,owner):
        if instance is None:
            return self
        return instance.__dict__.get(f'_{self.name}',0)
    def __set__(self,instance,value):
        if not isinstance(value,(int,float)):
            raise TypeError(f"{self.name} must be a number")
        if value < 0:
            raise ValueError(f"{self.name} cannot be negative")
        instance.__dict__[f'_{self.name}'] = value

class BankAccount:
    balance = BalanceDescriptor("balance")  # 余额不能为负

    def __init__(self, owner, initial_balance: float = 0):
        self.owner = owner
        if initial_balance < 0:
            raise ValueError("initial bance cannot be negative")
        self.balance = initial_balance
    def deposit(self,amount: float) -> float:
        if amount <= 0:
            raise ValueError("Deposit amount must not positive")
        self.balance += amount
    def withdraw(self,amount: float) -> float:
        if amount <= 0:
            raise ValueError("Withdraw amount must not positive")
        if amount > self.balance:
            raise ValueError("money not enough")
        return self.balance - amount

# 要求：
# 1. balance不能为负数，否则抛出ValueError
# 2. 使用@property实现balance的getter和setter
# 3. 添加deposit和withdraw方法

class ValidatedModelMeta(type):
    def __new__(mcs, name, bases, namespace):
        # 收集类型注解
        annotations = namespace.get('__annotations__', {})

        # 创建验证方法
        def validate(self):
            """验证所有字段"""
            errors = []

            for field_name, field_type in annotations.items():
                if not hasattr(self, field_name):
                    errors.append(f"Missing field: {field_name}")
                    continue

                value = getattr(self, field_name)

                # 类型检查
                if not isinstance(value, field_type):
                    errors.append(
                        f"Field '{field_name}' expected {field_type.__name__}, "
                        f"got {type(value).__name__}"
                    )

                # 字符串非空检查
                if field_type == str and len(value) == 0:
                    errors.append(f"Field '{field_name}' cannot be empty")

                # int范围检查
                if field_type == int and value <= 0:
                    errors.append(f"Field '{field_name}' must be positive")

            if errors:
                raise ValueError(f"Validation failed:\n" + "\n".join(errors))

            return True

        # 添加验证方法到类
        namespace['validate'] = validate

        return super().__new__(mcs, name, bases, namespace)


class ValidatedModel(metaclass=ValidatedModelMeta):
    pass

class User(ValidatedModel):
    # 定义字段和类型
    name: str
    age: int
    email: str

# 要求：
# 1. 元类自动收集类型注解
# 2. 生成validate方法验证字段类型
# 3. 支持自定义验证器