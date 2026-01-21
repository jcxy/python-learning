# 阶段二练习题

## 练习1: 高级特性

### 1.1 描述符实现

创建一个`BankAccount`类，使用描述符实现以下功能：

```python
class BalanceDescriptor:
    """余额描述符"""
    # 实现描述符协议

class BankAccount:
    balance = BalanceDescriptor()  # 余额不能为负

    def __init__(self, owner, initial_balance):
        self.owner = owner
        # 初始化余额

# 要求：
# 1. balance不能为负数，否则抛出ValueError
# 2. 使用@property实现balance的getter和setter
# 3. 添加deposit和withdraw方法
```

### 1.2 元类实现验证

使用元类实现一个`ValidatedModel`基类，自动验证子类的字段类型：

```python
class ValidatedModelMeta(type):
    """元类：自动生成验证方法"""
    # 实现元类

class ValidatedModel(metaclass=ValidatedModelMeta):
    pass

class User(ValidatedModel):
    # 定义字段和类型
    name: str
    age: int
    email: str

# 要求：
# 1. 元类自动收集类型注解
# 2. 生成validate方法验证字段类型
# 3. 支持自定义验证器
```

### 1.3 泛型容器

实现一个线程安全的泛型队列：

```python
from typing import TypeVar, Generic, List
import threading

T = TypeVar('T')

class ThreadSafeQueue(Generic[T]):
    """线程安全队列"""

    def __init__(self, max_size: int = 0):
        pass

    def put(self, item: T) -> None:
        pass

    def get(self) -> T:
        pass

    def size(self) -> int:
        pass
```

---

## 练习2: 标准库

### 2.1 文件监控器

使用`pathlib`和`time`实现一个简单的文件监控器：

```python
class FileWatcher:
    """文件监控器"""

    def __init__(self, path: Path, callback: Callable):
        pass

    def watch(self, interval: float = 1.0):
        """开始监控"""
        pass

    def stop(self):
        """停止监控"""
        pass

# 要求：
# 1. 检测文件的创建、修改、删除
# 2. 支持递归监控子目录
# 3. 回调函数接收事件信息
```

### 2.2 日志管理器

实现一个支持多种输出目标的日志管理器：

```python
class LogManager:
    """日志管理器"""

    def __init__(self, name: str):
        pass

    def add_file_handler(self, filename: str, level: str = "INFO"):
        pass

    def add_console_handler(self, level: str = "DEBUG"):
        pass

    def log(self, level: str, message: str):
        pass
```

### 2.3 配置管理

实现一个层级配置系统：

```python
class HierarchicalConfig:
    """层级配置"""

    def __init__(self, base_file: str):
        pass

    def load_env_config(self, env_file: str):
        """加载环境特定配置"""
        pass

    def get(self, key: str, default=None):
        """获取配置（环境配置覆盖基础配置）"""
        pass

    def set(self, key: str, value):
        pass
```

---

## 练习3: 异步编程

### 3.1 异步HTTP客户端

使用`aiohttp`实现一个支持重试和超时的异步HTTP客户端：

```python
import aiohttp
import asyncio

class AsyncHTTPClient:
    """异步HTTP客户端"""

    def __init__(self, timeout: int = 30, max_retries: int = 3):
        pass

    async def get(self, url: str) -> dict:
        """GET请求"""
        pass

    async def post(self, url: str, data: dict) -> dict:
        """POST请求"""
        pass

    async def fetch_multiple(self, urls: List[str]) -> List[dict]:
        """并发获取多个URL"""
        pass
```

### 3.2 异步任务队列

实现一个带优先级的异步任务队列：

```python
import asyncio
from dataclasses import dataclass, field
from typing import Callable

@dataclass(order=True)
class Task:
    priority: int
    func: Callable = field(compare=False)
    args: tuple = field(compare=False, default_factory=tuple)

class AsyncTaskQueue:
    """异步任务队列"""

    def __init__(self, max_workers: int = 5):
        pass

    async def submit(self, task: Task):
        """提交任务"""
        pass

    async def process(self):
        """处理任务"""
        pass

    async def shutdown(self):
        """关闭队列"""
        pass
```

### 3.3 异步上下文管理器

实现一个异步数据库连接池：

```python
class AsyncConnectionPool:
    """异步连接池"""

    def __init__(self, connection_string: str, pool_size: int = 5):
        pass

    async def __aenter__(self):
        pass

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        pass

    async def acquire(self):
        """获取连接"""
        pass

    async def release(self, connection):
        """释放连接"""
        pass
```

---

## 练习4: Pandas数据处理

### 4.1 数据清洗Pipeline

实现一个数据清洗Pipeline：

```python
class DataCleaningPipeline:
    """数据清洗Pipeline"""

    def __init__(self, df: pd.DataFrame):
        self.df = df

    def remove_duplicates(self, subset: List[str] = None):
        pass

    def handle_missing_values(self, strategy: str = "mean"):
        """strategy: mean, median, mode, drop"""
        pass

    def remove_outliers(self, column: str, method: str = "iqr"):
        """method: iqr, zscore"""
        pass

    def normalize(self, columns: List[str], method: str = "minmax"):
        """method: minmax, zscore"""
        pass

    def execute(self) -> pd.DataFrame:
        pass
```

### 4.2 数据分析工具

实现一个EDA（探索性数据分析）工具：

```python
class DataAnalyzer:
    """数据分析工具"""

    def __init__(self, df: pd.DataFrame):
        self.df = df

    def summary_statistics(self) -> pd.DataFrame:
        """生成汇总统计"""
        pass

    def correlation_analysis(self, method: str = "pearson") -> pd.DataFrame:
        """相关性分析"""
        pass

    def distribution_analysis(self, column: str) -> dict:
        """分布分析"""
        pass

    def outlier_detection(self, column: str) -> pd.Series:
        """异常值检测"""
        pass
```

### 4.3 数据可视化辅助

为DataFrame添加可视化辅助方法：

```python
class VisualizableDataFrame(pd.DataFrame):
    """可扩展的DataFrame"""

    def plot_correlation_heatmap(self):
        pass

    def plot_distribution(self, column: str):
        pass

    def plot_time_series(self, date_column: str, value_column: str):
        pass

    def plot_scatter_matrix(self, columns: List[str]):
        pass
```

---

## 练习5: 测试

### 5.1 测试替身（Test Doubles）

为以下代码编写完整的测试：

```python
class UserService:
    """用户服务"""

    def __init__(self, db, email_service):
        self.db = db
        self.email_service = email_service

    def register(self, username: str, email: str, password: str) -> User:
        pass

    def login(self, username: str, password: str) -> Optional[str]:
        pass

    def reset_password(self, email: str) -> bool:
        pass
```

要求：
- 使用Mock模拟数据库和邮件服务
- 测试正常流程和异常情况
- 使用parametrize测试多种输入

### 5.2 异步测试

为异步代码编写测试：

```python
class AsyncDataFetcher:
    """异步数据获取器"""

    async def fetch_user(self, user_id: int) -> dict:
        pass

    async def fetch_multiple_users(self, user_ids: List[int]) -> List[dict]:
        pass
```

### 5.3 性能测试

使用pytest-benchmark编写性能测试：

```python
def test_list_comprehension_vs_map(benchmark):
    """对比列表推导式和map的性能"""

    data = range(10000)

    def list_comp():
        return [x * 2 for x in data]

    def map_func():
        return list(map(lambda x: x * 2, data))

    # benchmark(list_comp)
    # benchmark(map_func)
```

---

## 综合项目建议

### 项目1: 异步数据爬虫

结合所有知识点，实现一个异步数据爬虫：

```
data-scraper/
├── scraper.py          # 异步爬虫
├── storage.py          # 数据存储（使用pandas）
├── config.py           # 配置管理（使用标准库）
├── models.py           # 数据模型（使用类型注解）
├── tests/              # 测试
└── README.md
```

功能要求：
1. 异步并发爬取多个页面
2. 使用pandas处理和清洗数据
3. 保存到JSON/CSV文件
4. 完整的单元测试
5. 日志记录

### 项目2: 日志分析系统

实现一个日志分析系统：

1. 读取和分析日志文件（使用pathlib）
2. 使用pandas进行统计分析
3. 使用描述符实现字段验证
4. 使用异步处理大文件
5. 生成分析报告

---

## 提交检查清单

完成所有练习后，你应该能够：

- [ ] 熟练使用描述符和元类
- [ ] 理解Python的类型系统
- [ ] 编写异步代码
- [ ] 使用pandas处理数据
- [ ] 编写完整的单元测试
- [ ] 使用常用标准库
- [ ] 理解Pythonic代码风格

---

## 额外挑战

1. **性能优化**: 使用cProfile分析代码性能，找出瓶颈并优化
2. **内存优化**: 使用memory_profiler分析内存使用
3. **并发安全**: 实现线程/协程安全的数据结构
4. **自定义异常**: 设计合理的异常层次结构
5. **上下文管理器**: 为资源管理创建上下文管理器