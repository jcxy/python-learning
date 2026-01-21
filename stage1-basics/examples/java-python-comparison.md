# Java vs Python 语法对比

本文档帮助有Java背景的开发者快速理解Python语法。

## 基本语法

### 变量声明

**Java:**
```java
String name = "Hello";
int age = 30;
boolean isActive = true;
```

**Python:**
```python
name = "Hello"
age = 30
is_active = True  # 注意：Python使用True/False，不是true/false
```

### 注释

**Java:**
```java
// 单行注释
/* 多行注释 */
```

**Python:**
```python
# 单行注释
# Python没有多行注释，使用多个#或三引号字符串
"""
这也可以作为
多行注释使用
"""
```

## 数据结构

### 列表/数组

**Java:**
```java
List<String> fruits = new ArrayList<>();
fruits.add("apple");
fruits.add("banana");
```

**Python:**
```python
fruits = ["apple", "banana"]
fruits.append("orange")  # 添加元素
# 或直接定义
fruits = ["apple", "banana", "orange"]
```

### 字典/Map

**Java:**
```java
Map<String, Integer> scores = new HashMap<>();
scores.put("Alice", 95);
int score = scores.get("Alice");
```

**Python:**
```python
scores = {"Alice": 95}
scores["Bob"] = 87  # 添加
score = scores["Alice"]  # 获取
```

### 集合/Set

**Java:**
```java
Set<String> unique = new HashSet<>();
unique.add("apple");
```

**Python:**
```python
unique = {"apple", "banana"}
unique.add("orange")
```

## 控制流

### if语句

**Java:**
```java
if (score >= 90) {
    grade = "A";
} else if (score >= 80) {
    grade = "B";
} else {
    grade = "C";
}
```

**Python:**
```python
if score >= 90:
    grade = "A"
elif score >= 80:  # 注意：elif不是else if
    grade = "B"
else:
    grade = "C"
```

### for循环

**Java:**
```java
for (String fruit : fruits) {
    System.out.println(fruit);
}

for (int i = 0; i < 10; i++) {
    System.out.println(i);
}
```

**Python:**
```python
for fruit in fruits:
    print(fruit)

for i in range(10):
    print(i)
```

### while循环

**Java:**
```java
int i = 0;
while (i < 10) {
    System.out.println(i);
    i++;
}
```

**Python:**
```python
i = 0
while i < 10:
    print(i)
    i += 1  # Python没有++运算符
```

## 函数/方法

### 函数定义

**Java:**
```java
public static int add(int a, int b) {
    return a + b;
}
```

**Python:**
```python
def add(a, b):
    return a + b

# 带类型提示（可选）
def add(a: int, b: int) -> int:
    return a + b
```

### 默认参数

**Java:**
```java
// Java不支持默认参数，需要方法重载
public void greet(String name) {
    greet(name, "Hello");
}

public void greet(String name, String greeting) {
    System.out.println(greeting + ", " + name);
}
```

**Python:**
```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}")

greet("Alice")  # 使用默认参数
greet("Bob", "Hi")  # 指定参数
```

### 可变参数

**Java:**
```java
public int sum(int... numbers) {
    int total = 0;
    for (int num : numbers) {
        total += num;
    }
    return total;
}
```

**Python:**
```python
def sum_all(*args):
    return sum(args)

# 或更简洁
def sum_all(*args):
    total = 0
    for num in args:
        total += num
    return total
```

## 类和对象

### 类定义

**Java:**
```java
public class Person {
    private String name;
    private int age;
    
    public Person(String name, int age) {
        this.name = name;
        this.age = age;
    }
    
    public String getName() {
        return name;
    }
    
    public void introduce() {
        System.out.println("My name is " + name);
    }
}
```

**Python:**
```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def introduce(self):
        print(f"My name is {self.name}")

# 使用property装饰器实现getter
class Person:
    def __init__(self, name):
        self._name = name
    
    @property
    def name(self):
        return self._name
```

### 继承

**Java:**
```java
public class Student extends Person {
    private String studentId;
    
    public Student(String name, int age, String studentId) {
        super(name, age);
        this.studentId = studentId;
    }
}
```

**Python:**
```python
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
```

## 异常处理

**Java:**
```java
try {
    int result = 10 / 0;
} catch (ArithmeticException e) {
    System.out.println("Error: " + e.getMessage());
} finally {
    System.out.println("Always executes");
}
```

**Python:**
```python
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error: {e}")
finally:
    print("Always executes")
```

## 文件操作

**Java:**
```java
try (FileWriter writer = new FileWriter("file.txt")) {
    writer.write("Hello, World!");
}
```

**Python:**
```python
with open("file.txt", "w") as f:
    f.write("Hello, World!")
```

## 主要差异总结

1. **类型系统**：Java是静态类型，Python是动态类型
2. **代码块**：Java使用大括号{}，Python使用缩进
3. **分号**：Java需要分号，Python不需要
4. **关键字**：Python使用`def`而不是`function`，`elif`而不是`else if`
5. **对象创建**：Java使用`new`，Python直接调用类
6. **访问修饰符**：Java有`public`、`private`等，Python使用约定（单下划线、双下划线）
7. **字符串格式化**：Java使用`String.format()`，Python有f-string、format()等
8. **列表操作**：Python的列表推导式非常强大和简洁

## Python特有特性（Java没有）

1. **列表推导式**：`[x*2 for x in range(10)]`
2. **生成器**：使用`yield`关键字
3. **装饰器**：`@decorator`语法
4. **上下文管理器**：`with`语句
5. **多重继承**：一个类可以继承多个父类
6. **解包**：`a, b = (1, 2)`
7. **切片**：`list[1:5]`或`list[::-1]`

