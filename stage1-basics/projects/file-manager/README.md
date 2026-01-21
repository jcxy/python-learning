# 文件管理器项目

## 项目目标

开发一个文件管理工具，练习Python的上下文管理器（with语句）、异常处理、文件操作等核心特性。

## 学习要点

- **上下文管理器**: __enter__和__exit__，contextlib模块
- **异常处理**: try/except/else/finally，自定义异常
- **文件操作**: pathlib，os，shutil模块
- **资源管理**: 确保文件、锁等资源正确释放
- **Python vs Java**: with语句 vs try-finally块

## 上下文管理器应用场景

| 场景 | Python | Java |
|------|--------|------|
| 文件操作 | `with open(...)` | try-finally |
| 数据库连接 | `with Database()` | try-with-resources |
| 线程锁 | `with lock:` | synchronized/ReentrantLock |
| 临时目录 | `with tempfile()` | Files.createTempDirectory |
| 计时器 | `with timer():` | StopWatch |

## 练习任务

### 任务1: 自定义上下文管理器

实现文件操作的上下文管理器：

```python
# 要求：
# 1. 实现一个SafeFile类，支持读写操作
# 2. 自动处理文件编码
# 3. 记录操作日志
# 4. 处理各种异常情况

class SafeFile:
    """安全的文件操作上下文管理器"""

    def __init__(self, filepath, mode='r', encoding='utf-8'):
        pass

    def __enter__(self):
        # 进入上下文
        pass

    def __exit__(self, exc_type, exc_val, exc_tb):
        # 退出上下文，清理资源
        pass

# 使用示例
with SafeFile('data.txt', 'w', encoding='utf-8') as f:
    f.write("Hello, World!")
```

### 任务2: 使用contextlib装饰器

使用@contextmanager简化上下文管理器：

```python
# 要求：
# 1. 使用contextlib.contextmanager装饰器
# 2. 实现临时目录管理
# 3. 实现计时器上下文管理器
# 4. 实现数据库连接管理（模拟）

from contextlib import contextmanager

@contextmanager
def temp_directory():
    """创建临时目录的上下文管理器"""
    pass

@contextmanager
def timer(name="Operation"):
    """计时器上下文管理器"""
    pass

# 使用示例
with timer("Data processing"):
    # 你的代码
    time.sleep(1)
    # 输出: Data processing took 1.00s
```

### 任务3: 文件备份工具

实现带备份的文件写入器：

```python
# 要求：
# 1. 写入前自动备份原文件
# 2. 写入失败时自动恢复备份
# 3. 支持多版本备份
# 4. 压缩旧备份（可选）

class FileWriterWithBackup:
    """带备份的文件写入器"""

    def __init__(self, filepath, backup_count=3):
        pass

    def write(self, content):
        pass

    def __enter__(self):
        pass

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass
```

### 任务4: 异常处理最佳实践

实现完善的异常处理：

```python
# 要求：
# 1. 定义自定义异常类
# 2. 使用try-except-else-finally
# 3. 异常链（raise ... from ...）
# 4. 记录异常日志

class FileOperationError(Exception):
    """文件操作异常"""
    pass

class FileCorruptedError(FileOperationError):
    """文件损坏异常"""
    pass

def process_file(filepath):
    """处理文件，展示异常处理的最佳实践"""
    pass
```

### 任务5: 批量文件处理

实现安全的批量文件处理器：

```python
# 要求：
# 1. 批量处理文件，一个失败不影响其他
# 2. 收集所有异常，最后统一报告
# 3. 支持并行处理（可选）
# 4. 显示处理进度

class BatchFileProcessor:
    """批量文件处理器"""

    def __init__(self, file_paths, processor_func):
        pass

    def process_all(self):
        pass

    def get_report(self):
        pass
```

### 任务6: 文件监控器

实现文件变化监控器：

```python
# 要求：
# 1. 监控文件或目录的变化
# 2. 检测创建、修改、删除事件
# 3. 支持回调函数
# 4. 使用上下文管理器启动/停止监控

class FileWatcher:
    """文件监控器"""

    def __init__(self, path, callback):
        pass

    def __enter__(self):
        pass

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass

# 使用示例
def on_change(event):
    print(f"File {event.filepath} was {event.event_type}")

with FileWatcher('/path/to/watch', on_change):
    time.sleep(60)  # 监控60秒
```

### 任务7: 资源池管理

实现通用的资源池：

```python
# 要求：
# 1. 实现对象池模式
# 2. 支持获取/释放资源
# 3. 限制最大资源数
# 4. 超时处理

class ResourcePool:
    """通用资源池"""

    def __init__(self, resource_factory, max_size=10):
        pass

    @contextmanager
    def acquire(self, timeout=30):
        """获取资源的上下文管理器"""
        pass

# 使用示例
pool = ResourcePool(lambda: DatabaseConnection(), max_size=5)

with pool.acquire(timeout=5) as conn:
    conn.query("SELECT * FROM users")
# 连接自动返回池中
```

## 实现提示

### 自定义上下文管理器
```python
class MyContextManager:
    def __init__(self, resource):
        self.resource = resource

    def __enter__(self):
        """进入上下文时调用"""
        # 初始化资源
        return self.resource

    def __exit__(self, exc_type, exc_val, exc_tb):
        """退出上下文时调用"""
        # 清理资源
        # 返回True会抑制异常
        # 返回False或None会让异常继续传播
        if exc_type is not None:
            # 处理异常
            pass
        return False
```

### contextlib.contextmanager
```python
from contextlib import contextmanager

@contextmanager
def my_context():
    # 初始化代码（相当于__enter__）
    resource = acquire_resource()
    try:
        yield resource  # 返回资源给with块
    finally:
        # 清理代码（相当于__exit__）
        release_resource(resource)
```

### 异常处理最佳实践
```python
try:
    # 尝试执行的代码
    result = risky_operation()
except SpecificError as e:
    # 处理特定异常
    logger.error(f"Specific error: {e}")
    raise  # 重新抛出或处理
except Exception as e:
    # 处理其他异常
    logger.exception("Unexpected error")
    raise CustomError("Failed") from e  # 异常链
else:
    # 没有异常时执行
    logger.info("Success!")
finally:
    # 无论是否异常都执行
    cleanup()
```

### pathlib使用
```python
from pathlib import Path

# 创建路径
path = Path('data/test.txt')

# 检查存在
if path.exists():
    content = path.read_text()

# 写入文件
path.write_text('Hello')

# 遍历目录
for file in Path('.').glob('*.py'):
    print(file)
```

## Java vs Python 对比

### 资源管理
```java
// Java (try-with-resources)
try (FileReader reader = new FileReader("file.txt")) {
    // 使用资源
} catch (IOException e) {
    // 处理异常
}
```

```python
# Python (with语句)
with open('file.txt', 'r') as reader:
    # 使用资源
except IOError as e:
    # 处理异常
```

### 自定义资源管理
```java
// Java (实现AutoCloseable)
public class MyResource implements AutoCloseable {
    public void close() {
        // 清理资源
    }
}
```

```python
# Python (实现__enter__和__exit__)
class MyResource:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        # 清理资源
```

## 项目结构

```
file-manager/
├── README.md
├── solution.py           # 参考实现
├── file_manager.py       # 你要实现的类
├── custom_exceptions.py  # 自定义异常
└── test_data/            # 测试数据目录
```

## 验收标准

- [ ] 实现所有自定义上下文管理器
- [ ] 正确使用@contextmanager
- [ ] 完善的异常处理
- [ ] 资源正确释放
- [ ] 代码有适当的类型注解

## 扩展练习

1. 实现异步上下文管理器（__aenter__和__aexit__）
2. 实现嵌套上下文管理器（使用ExitStack）
3. 实现文件版本控制系统
4. 添加性能监控和统计
5. 实现分布式文件锁（使用redis）

## 常见错误

### 忘记返回资源
```python
# 错误：__enter__必须返回资源
def __enter__(self):
    self.open_file()

# 正确：返回资源对象
def __enter__(self):
    self.file = open(self.path, self.mode)
    return self.file
```

### __exit__中未处理异常
```python
def __exit__(self, exc_type, exc_val, exc_tb):
    self.close()
    # 返回None或False会传播异常
    # 返回True会抑制异常
```

### contextmanager中缺少try-finally
```python
# 错误：异常时资源不会释放
@contextmanager
def my_context():
    resource = acquire()
    yield resource
    release()  # 异常时不会执行

# 正确：使用try-finally
@contextmanager
def my_context():
    resource = acquire()
    try:
        yield resource
    finally:
        release()
```