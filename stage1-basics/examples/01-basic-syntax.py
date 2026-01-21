"""
Python基础语法示例
对比Java和Python的语法差异
"""

# ===== 1. 变量和数据类型 =====
# Java: String name = "Python";
# Python: 无需声明类型，动态类型
name = "Python"
age = 30
height = 1.75
is_student = True

print(f"Name: {name}, Age: {age}, Height: {height}, Student: {is_student}")

# Python的类型提示（类似Java的类型声明，但可选）

def greet(name: str, age: int) -> str:
    return f"Hello, {name}! You are {age} years old."


# ===== 2. 列表和字典（类似Java的List和Map） =====
# Java: List<String> fruits = new ArrayList<>(); fruits.add("apple");
# Python: 更简洁的语法
fruits = ["apple", "banana", "orange"]
fruits.append("grape")  # 添加元素

# Java: Map<String, Integer> scores = new HashMap<>(); scores.put("Alice", 95);
# Python: 字典
scores = {"Alice": 95, "Bob": 87, "Charlie": 92}
scores["David"] = 88  # 添加元素

print(f"Fruits: {fruits}")
print(f"Scores: {scores}")


# ===== 3. 控制流 =====
# if语句 - 类似Java，但更简洁
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:  # Python使用elif，不是else if
    grade = "B"
else:
    grade = "C"

print(f"Grade: {grade}")

# for循环 - Python更灵活
# Java: for (String fruit : fruits) { System.out.println(fruit); }
# Python:
for fruit in fruits:
    print(f"Fruit: {fruit}")

# 带索引的循环
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")

# range函数（类似Java的for (int i = 0; i < 10; i++)）
for i in range(5):
    print(f"Number: {i}")


# ===== 4. 列表推导式（Python特有，Java Stream的简化版） =====
# Java: list.stream().map(x -> x * 2).collect(Collectors.toList())
# Python: 列表推导式更简洁
numbers = [1, 2, 3, 4, 5]
squared = [x * x for x in numbers]
print(f"Squared: {squared}")

# 带条件的列表推导式
even_squared = [x * x for x in numbers if x % 2 == 0]
print(f"Even squared: {even_squared}")


# ===== 5. 字符串操作 =====
# Python的字符串操作很强大
text = "  Hello, Python!  "
print(f"Original: '{text}'")
print(f"Strip: '{text.strip()}'")
print(f"Upper: '{text.upper()}'")
print(f"Replace: '{text.replace('Python', 'World')}'")

# f-string格式化（类似Java的String.format，但更简洁）
name = "Alice"
age = 30
message = f"My name is {name} and I'm {age} years old."
print(message)


# ===== 6. 异常处理 =====
# Java: try { } catch (Exception e) { }
# Python: try: ... except Exception as e:
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error: {e}")
finally:
    print("This always executes")

# 多个异常处理
try:
    value = int("abc")
except ValueError as e:
    print(f"ValueError: {e}")
except Exception as e:
    print(f"Other error: {e}")


# ===== 7. 文件操作 =====
# Python的文件操作使用with语句（自动关闭）
# Java: try (FileWriter writer = new FileWriter("file.txt")) { }
# Python:
with open("example.txt", "w", encoding="utf-8") as f:
    f.write("Hello, Python!\n")
    f.write("This is a test file.\n")

# 读取文件
try:
    with open("example.txt", "r", encoding="utf-8") as f:
        content = f.read()
        print("File content:")
        print(content)
except FileNotFoundError:
    print("File not found")


if __name__ == "__main__":
    print("\n=== Python基础语法示例完成 ===")

