"""
练习4参考答案：类和对象

本文件包含练习4的完整解答
"""
import math
from abc import ABC, abstractmethod


# ===== 练习4.1：基本类 =====
class Rectangle:
    """矩形类"""

    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self):
        """计算面积"""
        return self.width * self.height

    def perimeter(self):
        """计算周长"""
        return 2 * (self.width + self.height)

    @property
    def diagonal(self):
        """计算对角线（只读属性）"""
        return math.sqrt(self.width ** 2 + self.height ** 2)


# ===== 练习4.2：继承 =====
class Shape(ABC):
    """形状基类（抽象类）"""

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


class Circle(Shape):
    """圆形类"""

    def __init__(self, radius: float):
        self.radius = radius

    def area(self):
        """面积 = π * r^2"""
        return math.pi * self.radius ** 2

    def perimeter(self):
        """周长 = 2 * π * r"""
        return 2 * math.pi * self.radius


class RectangleShape(Shape):
    """矩形类（继承自Shape）"""

    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


# ===== 练习4.3：特殊方法 =====
class AdvancedRectangle:
    """高级矩形类（实现特殊方法）"""

    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def __str__(self):
        return f"Rectangle({self.width}x{self.height})"

    def __eq__(self, other):
        if not isinstance(other, AdvancedRectangle):
            return False
        return self.area() == other.area()

    def __add__(self, other):
        if not isinstance(other, AdvancedRectangle):
            raise TypeError("只能与AdvancedRectangle相加")
        return AdvancedRectangle(self.width + other.width, self.height + other.height)

    def area(self):
        return self.width * self.height