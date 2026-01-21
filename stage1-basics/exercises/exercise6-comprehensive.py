"""
练习6：综合练习

本练习包含多个综合项目，综合运用前面所学的知识。
包含：
6.1 计算器类（链式调用）
6.2 学生管理系统
6.3 文件处理工具
"""


# ===== 练习6.1：计算器类 =====
from re import S


class Calculator:
    """
    练习6.1：支持链式调用的计算器

    示例用法：
        calc = Calculator(10)
        result = calc.add(5).multiply(2).subtract(3).value
        # 结果: (10 + 5) * 2 - 3 = 27
    """

    def __init__(self, initial_value: float = 0):
        # TODO: 初始化计算器
        self._value = initial_value
    def add(self, n: float):
        """加法，返回self以支持链式调用"""
        # TODO: 实现加法
        self._value += n
        return self

    def subtract(self, n: float):
        """减法，返回self以支持链式调用"""
        # TODO: 实现减法
        self._value -= n
        return self

    def multiply(self, n: float):
        """乘法，返回self以支持链式调用"""
        # TODO: 实现乘法
        self._value *= n
        return self

    def divide(self, n: float):
        """除法，返回self以支持链式调用"""
        # TODO: 实现除法（注意除零错误）
        if n == 0:
            raise ValueError("除数不能为零")
        self._value /= n
        return self

    @property
    def value(self):
        """获取当前值"""
        # TODO: 返回当前值
        return self._value


# ===== 练习6.2：学生管理系统 =====
class Student:
    """
    学生类

    属性：
        name: 姓名
        age: 年龄
        student_id: 学号
        grades: 成绩列表
    """

    def __init__(self, name: str, age: int, student_id: str):
        # TODO: 初始化学生属性
        self.name = name
        self.age = age
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade: float):
        """添加成绩"""
        # TODO: 实现添加成绩
        if 0 <= grade <= 100:
            self.grades.append(grade)
        else:
            raise ValueError("成绩不合法")

    def get_average(self):
        """计算平均分"""
        # TODO: 计算并返回平均分
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        """返回学生信息的字符串表示"""
        # TODO: 返回格式化的学生信息
        return f"student({self.name},{self.age}岁，学号{self.student_id}，平均分：{self.get_average()})"


class StudentManager:
    """
    学生管理器类

    功能：
    - 添加学生
    - 查找学生
    - 计算所有学生的平均分
    - 找出成绩最高的学生
    """

    def __init__(self):
        # TODO: 初始化学生列表
        self.students = []

    def add_student(self, student: Student):
        """添加学生"""
        # TODO: 添加学生到列表
        self.students.append(student)

    def find_student(self, student_id: str):
        """根据学号查找学生"""
        # TODO: 查找并返回学生，找不到返回None
        for student in self.students:
            if student.student_id == student_id:
                return student
            else:
                return None

    def get_class_average(self):
        """计算班级所有学生的平均分"""
        # TODO: 计算所有学生的平均分
        if not self.students:
            return 0
        total = sum(student.get_average() for student in self.studnets)
        return total / len(self.students)
    def get_top_student(self):
        """获取成绩最高的学生"""
        # TODO: 返回平均分最高的学生
        if not self.students:
            return 0
        return max(self.students,key=lambda s: s.get_average())

    def list_all_students(self):
        """列出所有学生信息"""
        # TODO: 打印所有学生信息
        for student in self.students:
            print(student)


# ===== 练习6.3：文件处理工具 =====
class FileProcessor:
    """
    练习6.3：文件处理工具类

    功能：
    - 读取文件内容
    - 写入文件内容
    - 统计文件中的单词数量
    - 查找并替换文件中的文本
    """

    @staticmethod
    def read_file(filepath: str) -> str:
        """读取文件内容"""
        # TODO: 实现文件读取
        try:
            with open(filepath,'r',encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            raise FileNotFoundError(f"文件{filepath}不存在")

    @staticmethod
    def write_file(filepath: str, content: str):
        """写入文件内容"""
        # TODO: 实现文件写入
        with open(filepath,'w',encodinng = 'utf-8') as f:
            f.write(content)

    @staticmethod
    def count_words(filepath: str) -> int:
        """统计文件中的单词数量"""
        # TODO: 读取文件并统计单词数
        content = FileProcessor.read_file(filepath)
        words = content.split()
        return len(words)

    @staticmethod
    def find_and_replace(filepath: str, old_text: str, new_text: str):
        """查找并替换文件中的文本"""
        # TODO: 读取文件，替换文本，写回文件
        content = FileProcessor.read_file(filepath)
        content = content.replace(old_text,new_text)
        FileProcessor.write_file(filepath,content)


# ===== 测试代码 =====
def test_calculator():
    """测试计算器"""
    print("计算器测试:")
    calc = Calculator(10)
    result = calc.add(5).multiply(2).subtract(3).value
    print(f"计算结果: (10 + 5) * 2 - 3 = {result}")

    calc2 = Calculator(20)
    result2 = calc2.divide(2).add(3).multiply(4).value
    print(f"计算结果2: (20 / 2 + 3) * 4 = {result2}")


def test_student_manager():
    """测试学生管理系统"""
    print("\n学生管理系统测试:")
    manager = StudentManager()

    # 添加学生
    student1 = Student("张三", 18, "S001")
    student1.add_grade(85)
    student1.add_grade(90)
    student1.add_grade(88)

    student2 = Student("李四", 19, "S002")
    student2.add_grade(92)
    student2.add_grade(95)
    student2.add_grade(89)

    student3 = Student("王五", 18, "S003")
    student3.add_grade(78)
    student3.add_grade(82)
    student3.add_grade(80)

    manager.add_student(student1)
    manager.add_student(student2)
    manager.add_student(student3)

    # 测试各项功能
    print("\n所有学生:")
    manager.list_all_students()

    print(f"\n查找学生 S001: {manager.find_student('S001')}")
    print(f"班级平均分: {manager.get_class_average():.2f}")
    print(f"成绩最高的学生: {manager.get_top_student()}")


def test_file_processor():
    """测试文件处理工具"""
    print("\n文件处理工具测试:")

    # 创建测试文件
    test_file = "test_file.txt"
    FileProcessor.write_file(test_file, "Hello Python World\nPython is great\nHello World")

    # 读取文件
    content = FileProcessor.read_file(test_file)
    print(f"文件内容:\n{content}")

    # 统计单词
    word_count = FileProcessor.count_words(test_file)
    print(f"单词数量: {word_count}")

    # 查找替换
    FileProcessor.find_and_replace(test_file, "Hello", "Hi")
    print("替换后的文件内容:")
    print(FileProcessor.read_file(test_file))


if __name__ == "__main__":
    print("=" * 50)
    print("练习6：综合练习")
    print("=" * 50)

    # 运行测试（需要先完成TODO）
    test_calculator()
    test_student_manager()
    # test_file_processor()

    print("\n提示：完成TODO部分后取消注释测试代码")
