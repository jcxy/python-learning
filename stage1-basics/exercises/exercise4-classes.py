"""
练习4：类和对象

本练习包含：
4.1 基本类
4.2 继承
4.3 特殊方法
"""


# ===== 练习4.1：基本类 =====
import math


class Rectangle:
    """
    矩形类

    属性：
        width: 宽度
        height: 高度

    方法：
        area(): 计算面积
        perimeter(): 计算周长
    """

    def __init__(self, width: float, height: float):
        # TODO: 初始化宽度和高度属性
        self.width = width
        self.height = height

    # TODO: 实现 area() 方法
    def area(self):
        return self.width * self.height

    # TODO: 实现 perimeter() 方法
    def perimeter(self):
        return (self.width + self.height) * 2

    # TODO: 使用@property装饰器实现对角线属性（只读）
    # 提示：对角线 = sqrt(width^2 + height^2)
    @property
    def diagonal(self):
        return math.sqrt(self.width ** 2 + self.height ** 2)

# ===== 练习4.2：继承 =====
from abc import ABC, abstractmethod


class Shape(ABC):
    """
    形状基类（抽象类）
    """

    # TODO: 定义抽象方法 area()
    @abstractmethod
    def area(self):
        pass

    # TODO: 定义抽象方法 perimeter()
    @abstractmethod
    def perimeter(self):
        pass


class Circle(Shape):
    """
    圆形类（继承自Shape）

    属性：
        radius: 半径
    """

    def __init__(self, radius: float):
        # TODO: 初始化半径
        self.radius = radius

    # TODO: 实现 area() 方法（面积 = π * r^2）
    def area(self):
        return math.pi * self.radius ** 2

    # TODO: 实现 perimeter() 方法（周长 = 2 * π * r）
    def perimeter(self):
        return 2 * math.pi * self.radius


class RectangleShape(Shape):
    """
    矩形类（继承自Shape）

    属性：
        width: 宽度
        height: 高度
    """

    def __init__(self, width: float, height: float):
        # TODO: 初始化宽度和高度
        self.width = width
        self.height = height

    # TODO: 实现 area() 方法
    def area(self):
        return self.width * self.height

    # TODO: 实现 perimeter() 方法
    def perimeter(self):
        return 2 * (self.width + self.height)


# ===== 练习4.3：特殊方法 =====
class AdvancedRectangle:
    """
    高级矩形类（实现特殊方法）

    要求实现：
    - __str__(): 返回可读的字符串表示
    - __eq__(): 比较两个矩形是否相等（面积相等）
    - __add__(): 两个矩形相加（返回新矩形，宽度和高度分别相加）
    """

    def __init__(self, width: float, height: float):
        # TODO: 初始化
        self.width = width
        self.height = height 

    # TODO: 实现 __str__() 方法
    # 返回格式：f"Rectangle({width}x{height})"
    def __str__(self):
        return f"Rectangle({self.width}*{self.height})"

    # TODO: 实现 __eq__() 方法
    def __eq__(self, other):
        if not isinstance(other,AdvancedRectangle):
            return False
        return self.area() == other.area() 

    # TODO: 实现 __add__() 方法
    def __add__(self, other):
        if not isinstance(other,AdvancedRectangle):
            raise TypeError("想通类型才能相加")
        return AdvancedRectangle(self.width + other.width,self.height + other.height)

    # 辅助方法：计算面积
    def area(self):
        return self.width * self.height


# ===== 测试代码 =====
def test_basic_rectangle():
    """测试基本矩形类"""
    print("基本矩形类测试:")
    rect = Rectangle(5, 3)
    print(f"宽度: {rect.width}, 高度: {rect.height}")
    print(f"面积: {rect.area()}")
    print(f"周长: {rect.perimeter()}")
    print(f"对角线: {rect.diagonal}")


def test_inheritance():
    """测试继承"""
    print("\n继承测试:")
    circle = Circle(5)
    print(f"圆形 - 半径: {circle.radius}, 面积: {circle.area():.2f}, 周长: {circle.perimeter():.2f}")

    rect = RectangleShape(4, 6)
    print(f"矩形 - 宽度: {rect.width}, 高度: {rect.height}, 面积: {rect.area()}, 周长: {rect.perimeter()}")


def test_special_methods():
    """测试特殊方法"""
    print("\n特殊方法测试:")
    rect1 = AdvancedRectangle(3, 4)
    rect2 = AdvancedRectangle(2, 6)
    rect3 = AdvancedRectangle(3, 4)

    print(f"rect1: {rect1}")
    print(f"rect2: {rect2}")
    print(f"rect1 == rect3: {rect1 == rect3}")
    print(f"rect1 == rect2: {rect1 == rect2}")

    rect4 = rect1 + rect2
    print(f"rect1 + rect2: {rect4}")


if __name__ == "__main__":
    print("=" * 50)
    print("练习4：类和对象")
    print("=" * 50)

    # 运行测试（需要先完成TODO）
    test_basic_rectangle()
    test_inheritance()
    test_special_methods()

    print("\n提示：完成TODO部分后取消注释测试代码")