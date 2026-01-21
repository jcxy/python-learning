"""
练习6参考答案：综合练习

本文件包含练习6的完整解答
"""


# ===== 练习6.1：计算器类 =====
class Calculator:
    """练习6.1答案：支持链式调用的计算器"""

    def __init__(self, initial_value: float = 0):
        self._value = initial_value

    def add(self, n: float):
        """加法"""
        self._value += n
        return self

    def subtract(self, n: float):
        """减法"""
        self._value -= n
        return self

    def multiply(self, n: float):
        """乘法"""
        self._value *= n
        return self

    def divide(self, n: float):
        """除法"""
        if n == 0:
            raise ValueError("除数不能为零")
        self._value /= n
        return self

    @property
    def value(self):
        """获取当前值"""
        return self._value


# ===== 练习6.2：学生管理系统 =====
class Student:
    """学生类"""

    def __init__(self, name: str, age: int, student_id: str):
        self.name = name
        self.age = age
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade: float):
        """添加成绩"""
        if 0 <= grade <= 100:
            self.grades.append(grade)
        else:
            raise ValueError("成绩必须在0-100之间")

    def get_average(self):
        """计算平均分"""
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"Student({self.name}, {self.age}岁, 学号:{self.student_id}, 平均分:{self.get_average():.2f})"


class StudentManager:
    """学生管理器类"""

    def __init__(self):
        self.students = []

    def add_student(self, student: Student):
        """添加学生"""
        if student not in self.students:
            self.students.append(student)

    def find_student(self, student_id: str):
        """根据学号查找学生"""
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def get_class_average(self):
        """计算班级所有学生的平均分"""
        if not self.students:
            return 0
        total = sum(student.get_average() for student in self.students)
        return total / len(self.students)

    def get_top_student(self):
        """获取成绩最高的学生"""
        if not self.students:
            return None
        return max(self.students, key=lambda s: s.get_average())

    def list_all_students(self):
        """列出所有学生信息"""
        for student in self.students:
            print(student)


# ===== 练习6.3：文件处理工具 =====
class FileProcessor:
    """练习6.3答案：文件处理工具类"""

    @staticmethod
    def read_file(filepath: str) -> str:
        """读取文件内容"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            raise FileNotFoundError(f"文件 {filepath} 不存在")

    @staticmethod
    def write_file(filepath: str, content: str):
        """写入文件内容"""
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    @staticmethod
    def count_words(filepath: str) -> int:
        """统计文件中的单词数量"""
        content = FileProcessor.read_file(filepath)
        words = content.split()
        return len(words)

    @staticmethod
    def find_and_replace(filepath: str, old_text: str, new_text: str):
        """查找并替换文件中的文本"""
        content = FileProcessor.read_file(filepath)
        content = content.replace(old_text, new_text)
        FileProcessor.write_file(filepath, content)
