"""
数据处理练习项目 - 参考解答
涵盖列表推导式、lambda、高阶函数、生成器等Python特性
from typing import List, Dict, Any
from functools import reduce


# ==================== 任务1: 数据过滤与转换 ====================
def task1_list_comprehension():
    """使用列表推导式处理数字列表"""
    numbers = list(range(1, 11))

    # 列表推导式：筛选偶数并平方
    result = [x ** 2 for x in numbers if x % 2 == 0]
    print(f"列表推导式结果: {result}")

    # lambda + map + filter 实现
    result_lambda = list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, numbers)))
    print(f"lambda + map + filter结果: {result_lambda}")


# ==================== 任务2: 字典数据转换 ====================
def task2_dict_operations():
    """使用字典推导式和lambda处理学生数据"""
    students = [
        {"name": "张三", "age": 18, "score": 85},
        {"name": "李四", "age": 19, "score": 92},
        {"name": "王五", "age": 18, "score": 78},
        {"name": "赵六", "age": 20, "score": 88}
    ]

    # 字典推导式：创建 {姓名: 成绩} 字典
    name_score = {s["name"]: s["score"] for s in students}
    print(f"姓名-成绩字典: {name_score}")

    # 筛选成绩>=85的学生
    excellent_students = {s["name"]: s["score"] for s in students if s["score"] >= 85}
    print(f"优秀学生: {excellent_students}")

    # 按成绩降序排序（使用lambda作为key）
    sorted_students = sorted(students, key=lambda s: s["score"], reverse=True)
    print(f"按成绩降序: {[s['name'] + ':' + str(s['score']) for s in sorted_students]}")


# ==================== 任务3: 文本处理 ====================
def task3_text_processing():
    """使用列表推导式和高阶函数处理文本"""
    text = "Python is a powerful programming language"
    words = text.split()

    # 列表推导式：每个单词首字母大写
    capitalized = [word.capitalize() for word in words]
    print(f"首字母大写: {' '.join(capitalized)}")

    # 生成器表达式：统计单词总长度
    total_length = sum(len(word) for word in words)
    print(f"单词总长度: {total_length}")

    # filter过滤长度<5的单词
    long_words = list(filter(lambda w: len(w) >= 5, words))
    print(f"长单词(>=5): {long_words}")

    # reduce计算所有单词长度之和
    total_length_reduce = reduce(lambda acc, w: acc + len(w), words, 0)
    print(f"reduce计算总长度: {total_length_reduce}")


# ==================== 任务4: 数据分组 ====================
def task4_data_grouping():
    """使用字典实现group by功能"""
    products = [
        {"name": "苹果", "category": "水果", "price": 5.5},
        {"name": "香蕉", "category": "水果", "price": 3.0},
        {"name": "胡萝卜", "category": "蔬菜", "price": 2.5},
        {"name": "白菜", "category": "蔬菜", "price": 1.8},
        {"name": "牛奶", "category": "饮料", "price": 6.0}
    ]

    # 按category分组
    grouped = {}
    for p in products:
        category = p["category"]
        if category not in grouped:
            grouped[category] = []
        grouped[category].append(p)

    # 使用setdefault或defaultdict更Pythonic的方式
    from collections import defaultdict
    grouped_default = defaultdict(list)
    for p in products:
        grouped_default[p["category"]].append(p)

    print("分组结果:")
    for category, items in grouped_default.items():
        print(f"  {category}: {[p['name'] for p in items]}")

    # 计算每个分类的平均价格
    avg_prices = {
        category: sum(p["price"] for p in items) / len(items)
        for category, items in grouped_default.items()
    }
    print(f"平均价格: {avg_prices}")

    # 找出每个分类最贵的产品
    most_expensive = {
        category: max(items, key=lambda p: p["price"])
        for category, items in grouped_default.items()
    }
    print(f"最贵产品: {[(cat, p['name'], p['price']) for cat, p in most_expensive.items()]}")


# ==================== 任务5: 生成器练习 ====================
def read_lines(filename: str):
    """生成器：逐行读取文件"""
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            yield line.strip()


def filter_lines(lines, keyword: str):
    """生成器：过滤包含关键词的行"""
    for line in lines:
        if keyword in line:
            yield line


def transform_lines(lines):
    """生成器：转换数据格式（转为大写并添加前缀）"""
    for line in lines:
        yield f">>> {line.upper()}"


def task5_generators():
    """演示生成器数据处理管道"""
    # 先创建一个测试文件
    test_file = "test_data.txt"
    with open(test_file, 'w', encoding='utf-8') as f:
        f.write("Python is great\n")
        f.write("Java is also good\n")
        f.write("Python programming\n")
        f.write("JavaScript is popular\n")

    # 创建数据处理管道（惰性求值，不立即加载所有数据）
    pipeline = transform_lines(filter_lines(read_lines(test_file), "Python"))

    print("数据处理管道结果:")
    for line in pipeline:
        print(f"  {line}")


# ==================== 任务6: flat_map实现 ====================
def flat_map(func, data):
    """类似Java Stream.flatMap的功能"""
    for item in data:
        yield from func(item)


def task6_flat_map():
    """演示flat_map功能"""
    data = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]

    # 列表推导式展平
    flattened = [item for sublist in data for item in sublist]
    print(f"列表推导式展平: {flattened}")

    # 生成器惰性展平
    def flatten_generator(nested_list):
        for sublist in nested_list:
            for item in sublist:
                yield item

    flattened_gen = list(flatten_generator(data))
    print(f"生成器展平: {flattened_gen}")

    # flat_map通用实现
    # 例如：将每个数字平方后再展平
    result = list(flat_map(lambda lst: (x ** 2 for x in lst), data))
    print(f"flat_map平方后展平: {result}")


# ==================== 额外示例：集合推导式 ====================
def demo_set_comprehension():
    """演示集合推导式的使用"""
    # 集合推导式自动去重
    numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
    unique_squares = {x ** 2 for x in numbers}
    print(f"唯一平方数（集合）: {unique_squares}")

    # 找出两个列表的共同元素
    list1 = [1, 2, 3, 4, 5]
    list2 = [4, 5, 6, 7, 8]
    common = {x for x in list1 if x in list2}
    print(f"共同元素: {common}")


def main():
    """运行所有任务示例"""
    print("=" * 50)
    print("任务1: 数据过滤与转换")
    print("=" * 50)
    task1_list_comprehension()

    print("\n" + "=" * 50)
    print("任务2: 字典数据转换")
    print("=" * 50)
    task2_dict_operations()

    print("\n" + "=" * 50)
    print("任务3: 文本处理")
    print("=" * 50)
    task3_text_processing()

    print("\n" + "=" * 50)
    print("任务4: 数据分组")
    print("=" * 50)
    task4_data_grouping()

    print("\n" + "=" * 50)
    print("任务5: 生成器练习")
    print("=" * 50)
    task5_generators()

    print("\n" + "=" * 50)
    print("任务6: flat_map实现")
    print("=" * 50)
    task6_flat_map()

    print("\n" + "=" * 50)
    print("集合推导式示例")
    print("=" * 50)
    demo_set_comprehension()

    # 清理测试文件
    import os
    if os.path.exists("test_data.txt"):
        os.remove("test_data.txt")


if __name__ == '__main__':
    main()