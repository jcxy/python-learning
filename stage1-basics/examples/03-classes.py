"""
Python类和对象示例
对比Java的OOP实现
"""

# ===== 1. 基本类定义 =====
# Java: public class Person { private String name; ... }
# Python: 更简洁，使用__init__作为构造函数
class Person:
    def __init__(self, name, age):
        """构造函数（类似Java的构造函数）"""
        self.name = name  # self类似Java的this
        self.age = age
    
    def introduce(self):
        """实例方法"""
        return f"My name is {self.name} and I'm {self.age} years old."

# 创建对象（无需new关键字）
person = Person("Alice", 30)
print(person.introduce())


# ===== 2. 私有属性和属性访问器 =====
class BankAccount:
    def __init__(self, account_number, balance=0.0):
        self.account_number = account_number
        self._balance = balance  # 单下划线表示"受保护"（约定，不是强制）
        self.__secret = "secret"  # 双下划线表示"私有"（会被名称修饰）
    
    def get_balance(self):
        """获取余额（类似Java的getter）"""
        return self._balance
    
    def deposit(self, amount):
        """存款"""
        if amount > 0:
            self._balance += amount
            return True
        return False
    
    def withdraw(self, amount):
        """取款"""
        if 0 < amount <= self._balance:
            self._balance -= amount
            return True
        return False

account = BankAccount("12345", 1000.0)
account.deposit(500)
print(f"Balance: {account.get_balance()}")


# ===== 3. 使用@property装饰器（Pythonic的getter/setter） =====
class Circle:
    def __init__(self, radius):
        self._radius = radius
    
    @property
    def radius(self):
        """半径的getter"""
        return self._radius
    
    @radius.setter
    def radius(self, value):
        """半径的setter"""
        if value < 0:
            raise ValueError("Radius cannot be negative")
        self._radius = value
    
    @property
    def area(self):
        """面积（只读属性）"""
        import math
        return math.pi * self._radius ** 2

circle = Circle(5)
print(f"Radius: {circle.radius}, Area: {circle.area:.2f}")
circle.radius = 10
print(f"New radius: {circle.radius}, New area: {circle.area:.2f}")


# ===== 4. 类方法和静态方法 =====
class MathUtils:
    # 类变量（类似Java的static变量）
    PI = 3.14159
    
    @staticmethod
    def add(a, b):
        """静态方法（类似Java的static方法）"""
        return a + b
    
    @classmethod
    def get_pi(cls):
        """类方法（可以访问类变量）"""
        return cls.PI

print(f"Add: {MathUtils.add(3, 5)}")
print(f"PI: {MathUtils.get_pi()}")


# ===== 5. 继承 =====
# Java: public class Student extends Person { }
# Python: class Student(Person):
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)  # 调用父类构造函数（类似Java的super()）
        self.student_id = student_id
    
    def introduce(self):
        """重写父类方法"""
        base_intro = super().introduce()
        return f"{base_intro} My student ID is {self.student_id}."

student = Student("Bob", 20, "S12345")
print(student.introduce())


# ===== 6. 多重继承 =====
class Flyable:
    def fly(self):
        return "Flying..."

class Swimmable:
    def swim(self):
        return "Swimming..."

class Duck(Flyable, Swimmable):
    def __init__(self, name):
        self.name = name

duck = Duck("Donald")
print(f"{duck.name} can {duck.fly()} and {duck.swim()}")


# ===== 7. 特殊方法（魔术方法） =====
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        """字符串表示（类似Java的toString()）"""
        return f"Point({self.x}, {self.y})"
    
    def __repr__(self):
        """开发者字符串表示"""
        return f"Point(x={self.x}, y={self.y})"
    
    def __eq__(self, other):
        """相等性比较（类似Java的equals()）"""
        if not isinstance(other, Point):
            return False
        return self.x == other.x and self.y == other.y
    
    def __add__(self, other):
        """加法运算符重载"""
        return Point(self.x + other.x, self.y + other.y)
    
    def __len__(self):
        """长度（不太常用，但展示概念）"""
        return int((self.x ** 2 + self.y ** 2) ** 0.5)

p1 = Point(1, 2)
p2 = Point(3, 4)
print(f"p1: {p1}")
print(f"p2: {p2}")
print(f"p1 + p2: {p1 + p2}")
print(f"p1 == p2: {p1 == p2}")


# ===== 8. 抽象基类（类似Java的抽象类和接口） =====
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        """抽象方法（必须被子类实现）"""
        pass
    
    def sleep(self):
        """普通方法"""
        return "Sleeping..."

class Dog(Animal):
    def make_sound(self):
        return "Woof! Woof!"

class Cat(Animal):
    def make_sound(self):
        return "Meow! Meow!"

dog = Dog()
cat = Cat()
print(f"Dog: {dog.make_sound()}, {dog.sleep()}")
print(f"Cat: {cat.make_sound()}, {cat.sleep()}")


# ===== 9. 数据类（Python 3.7+，简化类定义） =====
from dataclasses import dataclass

@dataclass
class Point3D:
    """数据类自动生成__init__、__repr__、__eq__等方法"""
    x: float
    y: float
    z: float
    
    def distance_from_origin(self) -> float:
        """计算到原点的距离"""
        return (self.x ** 2 + self.y ** 2 + self.z ** 2) ** 0.5

p3d = Point3D(1.0, 2.0, 3.0)
print(f"Point3D: {p3d}")
print(f"Distance: {p3d.distance_from_origin():.2f}")


if __name__ == "__main__":
    print("\n=== Python类和对象示例完成 ===")

