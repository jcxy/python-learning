"""
练习1参考答案：基础语法和数据类型

本文件包含练习1的完整解答
"""


# ===== 练习1.1：变量和类型 =====
def exercise_1_1():
    """练习1.1答案：定义不同类型的变量并打印类型和值"""
    # 定义不同类型的变量
    text = "Python学习"           # 字符串
    age = 25                     # 整数
    price = 19.99                # 浮点数
    is_student = True            # 布尔值
    fruits = ["苹果", "香蕉", "橙子"]  # 列表
    person = {"name": "张三", "age": 30}  # 字典

    # 打印类型和值
    print(f"text: {text}, type: {type(text)}")
    print(f"age: {age}, type: {type(age)}")
    print(f"price: {price}, type: {type(price)}")
    print(f"is_student: {is_student}, type: {type(is_student)}")
    print(f"fruits: {fruits}, type: {type(fruits)}")
    print(f"person: {person}, type: {type(person)}")


# ===== 练习1.2：字符串操作 =====
def string_operations(text: str):
    """
    练习1.2答案：实现字符串操作函数
    """
    # 反转字符串（使用切片）
    reversed_text = text[::-1]

    # 统计单词数量（使用split）
    word_count = len(text.split())

    # 转换为标题格式
    title_text = text.title()

    # 移除所有空格（使用replace）
    no_spaces_text = text.replace(" ", "")

    return {
        "reversed": reversed_text,
        "word_count": word_count,
        "title": title_text,
        "no_spaces": no_spaces_text
    }


# ===== 练习1.3：列表操作 =====
def exercise_1_3():
    """
    练习1.3答案：使用列表推导式操作列表
    """
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    # 创建只包含偶数的列表
    even_numbers = [n for n in numbers if n % 2 == 0]

    # 创建每个元素的平方列表
    squared_numbers = [n ** 2 for n in numbers]

    # 创建只包含大于5的偶数的平方列表
    filtered_squared = [n ** 2 for n in numbers if n % 2 == 0 and n > 5]

    return {
        "even_numbers": even_numbers,
        "squared_numbers": squared_numbers,
        "filtered_squared": filtered_squared
    }