"""
练习1：基础语法和数据类型

本练习包含：
1.1 变量和类型
1.2 字符串操作
1.3 列表操作
"""

# ===== 练习1.1：变量和类型 =====
# TODO: 定义不同类型的变量并打印它们的类型和值
# 要求：定义字符串、整数、浮点数、布尔值、列表、字典类型的变量
def exercise_1_1():
    """练习1.1：定义不同类型的变量并打印类型和值"""
    # TODO: 在这里定义变量
    text = "Python学习"           # 字符串
    age = 25                     # 整数
    price = 19.99                # 浮点数
    is_student = True            # 布尔值
    fruits = ["苹果", "香蕉", "橙子"]  # 列表
    person = {"name": "张三", "age": 30}  # 字典

    print(f"text: {text}, type: {type(text)}")
    print(f"age: {age}, type: {type(age)}")
    print(f"price: {price}, type: {type(price)}")
    print(f"is_student: {is_student}, type: {type(is_student)}")
    print(f"fruits: {fruits}, type: {type(fruits)}")
    print(f"person: {person}, type: {type(person)}")
    # 示例（请删除并自己实现）：
    # name = "Python"
    # print(f"name: {name}, type: {type(name)}")
    
    pass


# ===== 练习1.2：字符串操作 =====
def string_operations(text: str):
    """
    练习1.2：实现字符串操作函数
    
    要求实现以下功能：
    - 反转字符串
    - 统计单词数量
    - 将字符串转换为标题格式（每个单词首字母大写）
    - 移除字符串中的所有空格
    
    Args:
        text: 输入的字符串
        
    Returns:
        dict: 包含所有操作结果的字典
    """
    # TODO: 实现字符串反转

    reversed_text = text[::-1]
    
    # TODO: 统计单词数量
    word_count = len(text.split())
    
    # TODO: 转换为标题格式
    title_text = text.title()
    
    # TODO: 移除所有空格
    no_spaces_text = text.replace(" ","")
    
    return {
        "reversed": reversed_text,
        "word_count": word_count,
        "title": title_text,
        "no_spaces": no_spaces_text
    }


# ===== 练习1.3：列表操作 =====
def exercise_1_3():
    """
    练习1.3：使用列表推导式操作列表
    
    给定数字列表 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]，要求：
    1. 使用列表推导式创建只包含偶数的列表
    2. 创建每个元素的平方列表
    3. 创建只包含大于5的偶数的平方列表
    """
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    # TODO: 创建只包含偶数的列表
    even_numbers = [x for x in numbers if x % 2 == 0]
    
    # TODO: 创建每个元素的平方列表
    squared_numbers = [x * x for x in numbers]
    
    # TODO: 创建只包含大于5的偶数的平方列表
    filtered_squared = [x * x for x in numbers if x % 2 == 0 and x > 5]
    
    return {
        "even_numbers": even_numbers,
        "squared_numbers": squared_numbers,
        "filtered_squared": filtered_squared
    }


# ===== 测试代码 =====
def test_exercise_1_2():
    """测试字符串操作函数"""
    test_text = "Hello World Python"
    result = string_operations(test_text)
    print("字符串操作测试:")
    print(f"原字符串: {test_text}")
    print(f"反转: {result['reversed']}")
    print(f"单词数: {result['word_count']}")
    print(f"标题格式: {result['title']}")
    print(f"无空格: {result['no_spaces']}")


def test_exercise_1_3():
    """测试列表操作"""
    result = exercise_1_3()
    print("\n列表操作测试:")
    print(f"偶数列表: {result['even_numbers']}")
    print(f"平方列表: {result['squared_numbers']}")
    print(f"大于5的偶数平方: {result['filtered_squared']}")


if __name__ == "__main__":
    print("=" * 50)
    print("练习1：基础语法和数据类型")
    print("=" * 50)
    
    # 运行练习1.1
    print("\n--- 练习1.1：变量和类型 ---")
    exercise_1_1()
    
    # 运行练习1.2（需要先实现）
    print("\n--- 练习1.2：字符串操作 ---")
    test_exercise_1_2()
    
    # 运行练习1.3（需要先实现）
    print("\n--- 练习1.3：列表操作 ---")
    test_exercise_1_3()
    

