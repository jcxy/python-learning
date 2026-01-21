"""
阶段2练习题参考解答
包含元类、描述符、标准库、异步编程、Pandas、测试等练习的完整实现
"""

# ============================================================
# 练习1: 高级特性
# ============================================================

import threading
from typing import TypeVar, Generic, List, Optional, Callable
from dataclasses import dataclass
from abc import ABC, abstractmethod


# ===== 1.1 描述符实现 =====

class BalanceDescriptor:
    """余额描述符：确保余额不能为负"""

    def __init__(self, name: str):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__.get(f'_{self.name}', 0)

    def __set__(self, instance, value):
        if not isinstance(value, (int, float)):
            raise TypeError(f"{self.name} must be a number")
        if value < 0:
            raise ValueError(f"{self.name} cannot be negative")
        instance.__dict__[f'_{self.name}'] = value

    def __delete__(self, instance):
        raise AttributeError(f"Cannot delete {self.name}")


class BankAccount:
    """银行账户类 - 使用描述符验证余额"""

    balance = BalanceDescriptor("balance")

    def __init__(self, owner: str, initial_balance: float = 0):
        self.owner = owner
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.balance = initial_balance

    def deposit(self, amount: float) -> float:
        """存款"""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        """取款"""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        return self.balance

    def __repr__(self):
        return f"BankAccount(owner='{self.owner}', balance={self.balance})"


# ===== 1.2 元类实现验证 =====

class ValidatedModelMeta(type):
    """元类：自动生成验证方法"""

    def __new__(mcs, name, bases, namespace):
        # 收集类型注解
        annotations = namespace.get('__annotations__', {})

        # 创建验证方法
        def validate(self):
            """验证所有字段"""
            errors = []

            for field_name, field_type in annotations.items():
                if not hasattr(self, field_name):
                    errors.append(f"Missing field: {field_name}")
                    continue

                value = getattr(self, field_name)

                # 类型检查
                if not isinstance(value, field_type):
                    errors.append(
                        f"Field '{field_name}' expected {field_type.__name__}, "
                        f"got {type(value).__name__}"
                    )

                # 字符串非空检查
                if field_type == str and len(value) == 0:
                    errors.append(f"Field '{field_name}' cannot be empty")

                # int范围检查
                if field_type == int and value <= 0:
                    errors.append(f"Field '{field_name}' must be positive")

            if errors:
                raise ValueError(f"Validation failed:\n" + "\n".join(errors))

            return True

        # 添加验证方法到类
        namespace['validate'] = validate

        return super().__new__(mcs, name, bases, namespace)


class ValidatedModel(metaclass=ValidatedModelMeta):
    """验证模型基类"""
    pass


    class User(ValidatedModel):
    """用户类 - 使用元类自动验证"""
    name: str
    age: int
    email: str

    def __init__(self, name: str, age: int, email: str):
        self.name = name
        self.age = age
        self.email = email

    def __repr__(self):
        return f"User(name='{self.name}', age={self.age}, email='{self.email}')"


# ===== 1.3 泛型容器 =====

T = TypeVar('T')


class ThreadSafeQueue(Generic[T]):
    """线程安全队列"""

    def __init__(self, max_size: int = 0):
        self.queue: List[T] = []
        self.max_size = max_size
        self.lock = threading.Lock()
        self.not_empty = threading.Condition(self.lock)
        self.not_full = threading.Condition(self.lock)

    def put(self, item: T) -> None:
        """放入元素"""
        with self.not_full:
            # 如果队列已满，等待
            while self.max_size > 0 and len(self.queue) >= self.max_size:
                self.not_full.wait()

            self.queue.append(item)
            self.not_empty.notify()

    def get(self) -> T:
        """取出元素"""
        with self.not_empty:
            # 如果队列为空，等待
            while len(self.queue) == 0:
                self.not_empty.wait()

            item = self.queue.pop(0)
            self.not_full.notify()
            return item

    def size(self) -> int:
        """获取队列大小"""
        with self.lock:
            return len(self.queue)

    def is_empty(self) -> bool:
        """判断队列是否为空"""
        with self.lock:
            return len(self.queue) == 0


# ============================================================
# 练习2: 标准库
# ============================================================

import os
import time
import logging
import json
from pathlib import Path
from typing import Callable, Dict, Any
from collections import defaultdict


# ===== 2.1 文件监控器 =====

class FileEvent:
    """文件事件"""

    def __init__(self, event_type: str, path: Path):
        self.event_type = event_type  # created, modified, deleted
        self.path = path
        self.timestamp = time.time()


class FileWatcher:
    """文件监控器"""

    def __init__(self, path: Path, callback: Callable[[FileEvent], None], recursive: bool = True):
        self.path = Path(path)
        self.callback = callback
        self.recursive = recursive
        self.file_states: Dict[Path, float] = {}
        self.running = False

    def _scan_files(self) -> Dict[Path, float]:
        """扫描目录下所有文件及其修改时间"""
        files = {}
        if self.recursive:
            for item in self.path.rglob('*'):
                if item.is_file():
                    files[item] = item.stat().st_mtime
        else:
            for item in self.path.iterdir():
                if item.is_file():
                    files[item] = item.stat().st_mtime
        return files

    def _check_changes(self):
        """检查文件变化"""
        current_states = self._scan_files()

        # 检查新建和修改的文件
        for filepath, mtime in current_states.items():
            if filepath not in self.file_states:
                # 新建
                self.callback(FileEvent("created", filepath))
            elif mtime != self.file_states[filepath]:
                # 修改
                self.callback(FileEvent("modified", filepath))

        # 检查删除的文件
        for filepath in self.file_states:
            if filepath not in current_states:
                self.callback(FileEvent("deleted", filepath))

        self.file_states = current_states

    def watch(self, interval: float = 1.0):
        """开始监控（阻塞）"""
        self.running = True
        self.file_states = self._scan_files()

        try:
            while self.running:
                self._check_changes()
                time.sleep(interval)
        except KeyboardInterrupt:
            self.stop()

    def stop(self):
        """停止监控"""
        self.running = False


# ===== 2.2 日志管理器 =====

class LogManager:
    """日志管理器"""

    def __init__(self, name: str, level: str = "INFO"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(getattr(logging, level.upper()))
        self.logger.handlers.clear()  # 清除现有handler

    def add_file_handler(self, filename: str, level: str = "INFO") -> 'LogManager':
        """添加文件处理器"""
        filepath = Path(filename)
        filepath.parent.mkdir(parents=True, exist_ok=True)

        handler = logging.FileHandler(filepath, encoding='utf-8')
        handler.setLevel(getattr(logging, level.upper()))

        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)

        self.logger.addHandler(handler)
        return self

    def add_console_handler(self, level: str = "DEBUG") -> 'LogManager':
        """添加控制台处理器"""
        handler = logging.StreamHandler()
        handler.setLevel(getattr(logging, level.upper()))

        formatter = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)

        self.logger.addHandler(handler)
        return self

    def log(self, level: str, message: str):
        """记录日志"""
        log_func = getattr(self.logger, level.lower(), None)
        if log_func:
            log_func(message)

    def info(self, message: str):
        self.log("INFO", message)

    def error(self, message: str):
        self.log("ERROR", message)

    def warning(self, message: str):
        self.log("WARNING", message)

    def debug(self, message: str):
        self.log("DEBUG", message)


# ===== 2.3 配置管理 =====

class HierarchicalConfig:
    """层级配置系统"""

    def __init__(self, base_file: str):
        self.base_file = Path(base_file)
        self.base_config: Dict[str, Any] = {}
        self.env_config: Dict[str, Any] = {}

        if self.base_file.exists():
            self._load_config(self.base_file, self.base_config)

    def _load_config(self, filepath: Path, config_dict: Dict[str, Any]):
        """加载配置文件"""
        with open(filepath, 'r', encoding='utf-8') as f:
            config_dict.update(json.load(f))

    def load_env_config(self, env_file: str):
        """加载环境特定配置（覆盖基础配置）"""
        filepath = Path(env_file)
        if filepath.exists():
            self._load_config(filepath, self.env_config)

    def get(self, key: str, default=None):
        """获取配置（环境配置覆盖基础配置）"""
        # 先检查环境配置
        if key in self.env_config:
            return self.env_config[key]

        # 再检查基础配置
        keys = key.split('.')
        value = self.base_config

        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default

        return value

    def set(self, key: str, value: Any):
        """设置配置"""
        keys = key.split('.')
        config = self.base_config

        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]

        config[keys[-1]] = value

    def save(self, filepath: Optional[Path] = None):
        """保存配置"""
        filepath = filepath or self.base_file
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.base_config, f, indent=2, ensure_ascii=False)


# ============================================================
# 练习3: 异步编程
# ============================================================

import asyncio
import aiohttp


# ===== 3.1 异步HTTP客户端 =====

class AsyncHTTPClient:
    """异步HTTP客户端"""

    def __init__(self, timeout: int = 30, max_retries: int = 3):
        self.timeout = aiohttp.ClientTimeout(total=timeout)
        self.max_retries = max_retries
        self.session: Optional[aiohttp.ClientSession] = None

    async def __aenter__(self):
        self.session = aiohttp.ClientSession(timeout=self.timeout)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()

    async def _request_with_retry(self, method: str, url: str, **kwargs) -> dict:
        """带重试的请求"""
        last_error = None

        for attempt in range(self.max_retries):
            try:
                async with self.session.request(method, url, **kwargs) as response:
                    data = await response.json()
                    return {
                        'status': response.status,
                        'data': data
                    }
            except (aiohttp.ClientError, asyncio.TimeoutError) as e:
                last_error = e
                if attempt < self.max_retries - 1:
                    await asyncio.sleep(2 ** attempt)  # 指数退避
                continue

        raise last_error or Exception("Max retries exceeded")

    async def get(self, url: str, params: dict = None) -> dict:
        """GET请求"""
        return await self._request_with_retry("GET", url, params=params)

    async def post(self, url: str, data: dict) -> dict:
        """POST请求"""
        return await self._request_with_retry("POST", url, json=data)

    async def fetch_multiple(self, urls: list) -> list:
        """并发获取多个URL"""
        tasks = [self.get(url) for url in urls]
        return await asyncio.gather(*tasks, return_exceptions=True)


# ===== 3.2 异步任务队列 =====

from dataclasses import dataclass, field
from typing import Awaitable
import heapq


@dataclass(order=True)
class Task:
    """任务"""
    priority: int
    func: Callable = field(compare=False)
    args: tuple = field(compare=False, default_factory=tuple)
    kwargs: dict = field(compare=False, default_factory=dict)

    async def execute(self):
        """执行任务"""
        if asyncio.iscoroutinefunction(self.func):
            return await self.func(*self.args, **self.kwargs)
        else:
            return self.func(*self.args, **self.kwargs)


class AsyncTaskQueue:
    """异步任务队列"""

    def __init__(self, max_workers: int = 5):
        self.queue: list = []
        self.max_workers = max_workers
        self.workers: list = []
        self.running = False
        self.results: list = []

    def submit(self, task: Task):
        """提交任务"""
        heapq.heappush(self.queue, task)

    async def _worker(self, worker_id: int):
        """工作协程"""
        while self.running:
            if self.queue:
                task = heapq.heappop(self.queue)
                try:
                    result = await task.execute()
                    self.results.append(result)
                except Exception as e:
                    self.results.append(e)
            else:
                await asyncio.sleep(0.1)

    async def process(self):
        """处理任务"""
        self.running = True
        self.workers = [
            asyncio.create_task(self._worker(i))
            for i in range(self.max_workers)
        ]

    async def shutdown(self):
        """关闭队列"""
        self.running = False
        for worker in self.workers:
            worker.cancel()
        await asyncio.gather(*self.workers, return_exceptions=True)


# ===== 3.3 异步连接池 =====

class AsyncConnectionPool:
    """异步连接池"""

    def __init__(self, connection_string: str, pool_size: int = 5):
        self.connection_string = connection_string
        self.pool_size = pool_size
        self.pool: asyncio.Queue = asyncio.Queue(maxsize=pool_size)
        self.created = 0

    async def __aenter__(self):
        """进入上下文"""
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """退出上下文"""
        await self._close_all()

    async def _create_connection(self):
        """创建新连接"""
        self.created += 1
        # 模拟创建连接
        await asyncio.sleep(0.1)
        return f"Connection_{self.created} to {self.connection_string}"

    async def acquire(self):
        """获取连接"""
        if self.pool.empty() and self.pool.qsize() < self.pool_size:
            conn = await self._create_connection()
        else:
            conn = await self.pool.get()
        return conn

    async def release(self, connection):
        """释放连接"""
        await self.pool.put(connection)

    async def _close_all(self):
        """关闭所有连接"""
        while not self.pool.empty():
            conn = await self.pool.get()
            # 模拟关闭连接
            print(f"Closing: {conn}")


# ============================================================
# 练习4: Pandas数据处理
# ============================================================

import pandas as pd
import numpy as np
from typing import List


# ===== 4.1 数据清洗Pipeline =====

class DataCleaningPipeline:
    """数据清洗Pipeline"""

    def __init__(self, df: pd.DataFrame):
        self.original_df = df.copy()
        self.df = df.copy()

    def remove_duplicates(self, subset: List[str] = None):
        """移除重复行"""
        before = len(self.df)
        self.df = self.df.drop_duplicates(subset=subset)
        removed = before - len(self.df)
        print(f"Removed {removed} duplicate rows")
        return self

    def handle_missing_values(self, strategy: str = "mean"):
        """处理缺失值"""
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns

        for col in numeric_cols:
            if self.df[col].isna().any():
                if strategy == "mean":
                    self.df[col].fillna(self.df[col].mean(), inplace=True)
                elif strategy == "median":
                    self.df[col].fillna(self.df[col].median(), inplace=True)
                elif strategy == "mode":
                    self.df[col].fillna(self.df[col].mode()[0], inplace=True)
                elif strategy == "drop":
                    self.df.dropna(subset=[col], inplace=True)

        return self

    def remove_outliers(self, column: str, method: str = "iqr"):
        """移除异常值"""
        if method == "iqr":
            Q1 = self.df[column].quantile(0.25)
            Q3 = self.df[column].quantile(0.75)
            IQR = Q3 - Q1
            lower = Q1 - 1.5 * IQR
            upper = Q3 + 1.5 * IQR
            self.df = self.df[(self.df[column] >= lower) & (self.df[column] <= upper)]
        elif method == "zscore":
            z_scores = np.abs((self.df[column] - self.df[column].mean()) / self.df[column].std())
            self.df = self.df[z_scores < 3]

        return self

    def normalize(self, columns: List[str], method: str = "minmax"):
        """归一化"""
        for col in columns:
            if method == "minmax":
                self.df[col] = (self.df[col] - self.df[col].min()) / (self.df[col].max() - self.df[col].min())
            elif method == "zscore":
                self.df[col] = (self.df[col] - self.df[col].mean()) / self.df[col].std()

        return self

    def execute(self) -> pd.DataFrame:
        """执行Pipeline并返回结果"""
        return self.df


# ===== 4.2 数据分析工具 =====

class DataAnalyzer:
    """数据分析工具"""

    def __init__(self, df: pd.DataFrame):
        self.df = df

    def summary_statistics(self) -> pd.DataFrame:
        """生成汇总统计"""
        numeric_df = self.df.select_dtypes(include=[np.number])
        return numeric_df.describe()

    def correlation_analysis(self, method: str = "pearson") -> pd.DataFrame:
        """相关性分析"""
        numeric_df = self.df.select_dtypes(include=[np.number])
        return numeric_df.corr(method=method)

    def distribution_analysis(self, column: str) -> dict:
        """分布分析"""
        if column not in self.df.columns:
            raise ValueError(f"Column '{column}' not found")

        return {
            'mean': self.df[column].mean(),
            'median': self.df[column].median(),
            'mode': self.df[column].mode().tolist(),
            'std': self.df[column].std(),
            'min': self.df[column].min(),
            'max': self.df[column].max(),
            'q25': self.df[column].quantile(0.25),
            'q75': self.df[column].quantile(0.75),
            'skewness': self.df[column].skew(),
            'kurtosis': self.df[column].kurtosis()
        }

    def outlier_detection(self, column: str) -> pd.Series:
        """异常值检测"""
        if column not in self.df.columns:
            raise ValueError(f"Column '{column}' not found")

        Q1 = self.df[column].quantile(0.25)
        Q3 = self.df[column].quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        outliers = (self.df[column] < lower) | (self.df[column] > upper)
        return outliers


# ============================================================
# 练习5: 测试
# ============================================================

from unittest.mock import Mock, MagicMock
from dataclasses import dataclass


# ===== 5.1 测试替身实现 =====

@dataclass
class User:
    """用户模型"""
    id: int
    username: str
    email: str


class UserService:
    """用户服务"""

    def __init__(self, db, email_service):
        self.db = db
        self.email_service = email_service

    def register(self, username: str, email: str, password: str) -> User:
        """注册用户"""
        # 验证用户名不存在
        if self.db.find_by_username(username):
            raise ValueError(f"Username '{username}' already exists")

        # 验证邮箱不存在
        if self.db.find_by_email(email):
            raise ValueError(f"Email '{email}' already exists")

        # 创建用户
        user = User(
            id=self.db.next_id(),
            username=username,
            email=email
        )

        # 保存到数据库
        self.db.save(user)

        # 发送欢迎邮件
        self.email_service.send_welcome_email(email)

        return user

    def login(self, username: str, password: str) -> Optional[str]:
        """登录用户"""
        user = self.db.find_by_username(username)
        if not user:
            raise ValueError("User not found")

        if not self.db.verify_password(user, password):
            raise ValueError("Invalid password")

        # 生成token
        return self.db.generate_token(user)

    def reset_password(self, email: str) -> bool:
        """重置密码"""
        user = self.db.find_by_email(email)
        if not user:
            return False

        # 生成重置令牌
        token = self.db.generate_reset_token(user)

        # 发送重置邮件
        self.email_service.send_password_reset_email(email, token)

        return True


# ===== 使用示例和测试 =====

def demo_exercise_1():
    """演示练习1的解答"""
    print("=" * 50)
    print("练习1: 高级特性")
    print("=" * 50)

    # 1.1 描述符
    print("\n1.1 描述符 - BankAccount:")
    account = BankAccount("Alice", 1000)
    print(f"创建账户: {account}")
    account.deposit(500)
    print(f"存款500: {account}")
    account.withdraw(300)
    print(f"取款300: {account}")

    try:
        account.withdraw(2000)  # 会失败
    except ValueError as e:
        print(f"取款失败: {e}")

    # 1.2 元类
    print("\n1.2 元类 - ValidatedModel:")
    user = User("Bob", 25, "bob@example.com")
    user.validate()  # 通过验证
    print(f"用户验证通过: {user}")

    try:
        invalid_user = User("", -1, "invalid")
        invalid_user.validate()
    except ValueError as e:
        print(f"验证失败: {type(e).__name__}")

    # 1.3 泛型队列
    print("\n1.3 泛型容器 - ThreadSafeQueue:")
    queue = ThreadSafeQueue[int](max_size=3)

    def producer():
        for i in range(5):
            queue.put(i)
            print(f"生产: {i}")

    def consumer():
        for _ in range(5):
            item = queue.get()
            print(f"消费: {item}")

    import threading
    t1 = threading.Thread(target=producer)
    t2 = threading.Thread(target=consumer)
    t1.start()
    t2.start()
    t1.join()
    t2.join()


def demo_exercise_2():
    """演示练习2的解答"""
    print("\n" + "=" * 50)
    print("练习2: 标准库")
    print("=" * 50)

    # 2.1 文件监控器（演示，不实际运行）
    print("\n2.1 文件监控器:")
    print("class FileWatcher - 监控文件变化（需要实际运行）")

    # 2.2 日志管理器
    print("\n2.2 日志管理器:")
    log_manager = LogManager("MyApp", level="DEBUG")
    log_manager.add_console_handler("INFO")
    log_manager.info("这是一条info日志")
    log_manager.error("这是一条error日志")

    # 2.3 配置管理
    print("\n2.3 配置管理:")
    import tempfile
    import os

    # 创建临时配置文件
    temp_config = Path(tempfile.gettempdir()) / "test_config.json"
    config = HierarchicalConfig(str(temp_config))
    config.set("database.host", "localhost")
    config.set("database.port", 5432)
    config.set("app.name", "MyApp")
    config.save()

    # 加载并读取
    config2 = HierarchicalConfig(str(temp_config))
    print(f"数据库主机: {config2.get('database.host')}")
    print(f"应用名称: {config2.get('app.name')}")

    # 清理
    os.remove(temp_config)


def demo_exercise_3():
    """演示练习3的解答"""
    print("\n" + "=" * 50)
    print("练习3: 异步编程")
    print("=" * 50)

    async def demo_http_client():
        """演示异步HTTP客户端"""
        print("\n3.1 异步HTTP客户端:")
        async with AsyncHTTPClient(timeout=10) as client:
            # 使用httpbin测试
            try:
                result = await client.get("https://httpbin.org/json")
                print(f"GET请求成功: {result['status']}")
            except Exception as e:
                print(f"请求失败: {e}")

    async def demo_task_queue():
        """演示任务队列"""
        print("\n3.2 异步任务队列:")

        async def task_func(name, delay):
            await asyncio.sleep(delay)
            return f"Task {name} completed"

        queue = AsyncTaskQueue(max_workers=2)

        # 添加任务
        queue.submit(Task(priority=1, func=task_func, args=("A", 0.1)))
        queue.submit(Task(priority=2, func=task_func, args=("B", 0.2)))
        queue.submit(Task(priority=3, func=task_func, args=("C", 0.1)))

        await queue.process()
        await asyncio.sleep(0.5)  # 等待任务完成
        await queue.shutdown()

        print(f"任务结果: {queue.results}")

    async def demo_connection_pool():
        """演示连接池"""
        print("\n3.3 异步连接池:")

        async with AsyncConnectionPool("test://db", pool_size=3) as pool:
            conn1 = await pool.acquire()
            print(f"获取连接1: {conn1}")

            conn2 = await pool.acquire()
            print(f"获取连接2: {conn2}")

            await pool.release(conn1)
            await pool.release(conn2)

    # 运行所有演示
    await demo_http_client()
    await demo_task_queue()
    await demo_connection_pool()


def demo_exercise_4():
    """演示练习4的解答"""
    print("\n" + "=" * 50)
    print("练习4: Pandas数据处理")
    print("=" * 50)

    # 创建示例数据
    data = pd.DataFrame({
        'name': ['Alice', 'Bob', 'Charlie', 'Alice', 'David'],
        'age': [25, 30, 35, 25, 28],
        'salary': [50000, 60000, 70000, 50000, 100000],  # 100000是异常值
        'department': ['IT', 'HR', 'IT', 'IT', None]
    })

    print("\n原始数据:")
    print(data)

    # 4.1 数据清洗Pipeline
    print("\n4.1 数据清洗Pipeline:")
    cleaned = (DataCleaningPipeline(data)
              .remove_duplicates()
              .handle_missing_values(strategy="drop")
              .remove_outliers("salary", method="iqr")
              .execute())
    print("\n清洗后:")
    print(cleaned)

    # 4.2 数据分析
    print("\n4.2 数据分析工具:")
    analyzer = DataAnalyzer(data)

    print("\n汇总统计:")
    print(analyzer.summary_statistics())

    print("\n相关性分析:")
    print(analyzer.correlation_analysis())

    print("\n年龄分布分析:")
    dist = analyzer.distribution_analysis('age')
    for key, value in dist.items():
        print(f"  {key}: {value:.2f}")

    print("\n薪水的异常值:")
    outliers = analyzer.outlier_detection('salary')
    print(data[outliers])


def demo_exercise_5():
    """演示练习5的解答"""
    print("\n" + "=" * 50)
    print("练习5: 测试")
    print("=" * 50)

    # 创建Mock对象
    print("\n5.1 使用Mock对象:")

    # Mock数据库
    mock_db = Mock()
    mock_db.find_by_username.return_value = None
    mock_db.find_by_email.return_value = None
    mock_db.next_id.return_value = 1
    mock_db.save.return_value = None

    # Mock邮件服务
    mock_email = Mock()
    mock_email.send_welcome_email.return_value = None

    # 创建服务
    service = UserService(mock_db, mock_email)

    # 测试注册
    user = service.register("alice", "alice@example.com", "password123")
    print(f"注册用户: {user}")

    # 验证调用
    mock_db.save.assert_called_once()
    mock_email.send_welcome_email.assert_called_once_with("alice@example.com")

    # 测试登录
    mock_db.find_by_username.return_value = user
    mock_db.verify_password.return_value = True
    mock_db.generate_token.return_value = "test_token_123"

    token = service.login("alice", "password123")
    print(f"登录token: {token}")

    # 测试重置密码
    mock_db.find_by_email.return_value = user
    mock_db.generate_reset_token.return_value = "reset_token_456"

    result = service.reset_password("alice@example.com")
    print(f"密码重置: {result}")


# ============================================================
# 主函数
# ============================================================

def main():
    """运行所有练习演示"""
    demo_exercise_1()
    demo_exercise_2()

    # 异步演示需要特殊处理
    print("\n运行异步演示...")
    asyncio.run(demo_exercise_3())

    demo_exercise_4()
    demo_exercise_5()

    print("\n" + "=" * 50)
    print("所有练习演示完成！")
    print("=" * 50)


if __name__ == '__main__':
    main()
