# 猜数字游戏项目

## 项目目标

开发一个交互式猜数字游戏，综合运用阶段一所学的Python核心特性。

## 学习要点

这个项目将综合练习以下内容：
- **类和对象**: 游戏逻辑封装
- **列表推导式**: 数据处理
- **装饰器**: 游戏功能增强
- **上下文管理器**: 资源管理
- **异常处理**: 错误处理
- **字符串操作**: 输入输出处理

## 项目需求

### 基础版本

实现一个简单的猜数字游戏：

```python
# 要求：
# 1. 随机生成1-100之间的数字
# 2. 玩家输入猜测，提示"太大"或"太小"
# 3. 记录猜测次数
# 4. 猜中后显示恭喜信息和尝试次数
# 5. 支持多次游戏（Y/N继续）

# 示例输出：
# ================================
# 欢迎来到猜数字游戏！
# 我已经想好了一个1-100之间的数字。
# ================================
# 请输入你的猜测 (1-100): 50
# 太小了！再大一点。
# 请输入你的猜测 (1-100): 75
# 太大了！再小一点。
# 请输入你的猜测 (1-100): 63
# 恭喜你猜对了！
# 答案是 63，你用了 3 次猜测。
# ================================
```

### 进阶版本

添加更多游戏特性：

1. **难度选择**: 简单(1-50)、中等(1-100)、困难(1-200)
2. **最大尝试次数**: 根据难度设置限制
3. **计分系统**: 基于尝试次数计分
4. **历史记录**: 保存游戏历史到JSON文件
5. **排行榜**: 显示最佳成绩
6. **提示系统**: 每次游戏可使用有限次数的提示

### 高级特性

1. **计时器**: 记录每局游戏用时
2. **成就系统**: 解锁各种成就
3. **统计信息**: 显示游戏统计数据
4. **多人模式**: 支持多个玩家
5. **装饰器增强**: 日志、性能监控等

## 项目结构

```
guess-game/
├── README.md
├── solution.py           # 参考实现
├── game.py               # 你要实现的游戏类
├── decorators.py         # 游戏装饰器
├── models.py             # 数据模型
├── utils.py              # 工具函数
└── game_data/            # 游戏数据目录
    ├── history.json      # 游戏历史
    └── leaderboard.json  # 排行榜
```

## 类设计建议

### 游戏配置类
```python
@dataclass
class GameConfig:
    """游戏配置"""
    min_number: int = 1
    max_number: int = 100
    max_attempts: int = 10
    hints_allowed: int = 3
    difficulty: str = "medium"
```

### 游戏记录类
```python
@dataclass
class GameRecord:
    """游戏记录"""
    player_name: str
    difficulty: str
    target_number: int
    attempts: int
    time_taken: float
    score: int
    timestamp: str
    success: bool
```

### 游戏主类
```python
class GuessNumberGame:
    """猜数字游戏主类"""

    def __init__(self, config: GameConfig = None):
        pass

    def start(self):
        """开始游戏"""
        pass

    def play_round(self) -> GameRecord:
        """进行一局游戏"""
        pass

    def get_hint(self, guess: int) -> str:
        """获取提示"""
        pass

    def calculate_score(self, attempts: int, time_taken: float) -> int:
        """计算得分"""
        pass
```

### 历史管理器
```python
class GameHistory:
    """游戏历史管理器"""

    def save_record(self, record: GameRecord):
        """保存游戏记录"""
        pass

    def get_leaderboard(self, limit: int = 10) -> List[GameRecord]:
        """获取排行榜"""
        pass

    def get_player_stats(self, player_name: str) -> dict:
        """获取玩家统计"""
        pass

    def get_best_scores(self, difficulty: str = None) -> List[GameRecord]:
        """获取最佳成绩"""
        pass
```

## 装饰器应用

### 日志装饰器
```python
def log_game(func):
    """记录游戏过程"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[{datetime.now()}] Starting game...")
        result = func(*args, **kwargs)
        print(f"[{datetime.now()}] Game ended.")
        return result
    return wrapper

@log_game
def play_game():
    pass
```

### 性能监控装饰器
```python
def measure_time(func):
    """测量执行时间"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"Time taken: {elapsed:.2f}s")
        return result
    return wrapper
```

### 输入验证装饰器
```python
def validate_input(func):
    """验证用户输入"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        while True:
            try:
                user_input = input("Enter your guess: ")
                guess = int(user_input)
                if 1 <= guess <= 100:
                    return func(guess, *args, **kwargs)
                else:
                    print("Please enter a number between 1 and 100.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    return wrapper
```

## 实现提示

### 随机数生成
```python
import random

number = random.randint(1, 100)
```

### 用户输入处理
```python
def get_user_input(prompt: str, input_type: type = int, validator=None):
    """获取并验证用户输入"""
    while True:
        try:
            user_input = input(prompt)
            value = input_type(user_input)
            if validator is None or validator(value):
                return value
            print("Invalid input. Please try again.")
        except ValueError:
            print(f"Invalid input. Expected {input_type.__name__}.")
```

### JSON文件操作
```python
import json
from pathlib import Path

def save_to_json(data: dict, filepath: str):
    """保存数据到JSON文件"""
    path = Path(filepath)
    path.parent.mkdir(exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def load_from_json(filepath: str) -> dict:
    """从JSON文件加载数据"""
    path = Path(filepath)
    if path.exists():
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}
```

### 时间处理
```python
from datetime import datetime

# 当前时间
now = datetime.now()
timestamp = now.strftime("%Y-%m-%d %H:%M:%S")

# 计时
import time
start_time = time.time()
# ... 游戏过程 ...
elapsed_time = time.time() - start_time
```

### 得分计算
```python
def calculate_score(attempts: int, time_taken: float, max_attempts: int) -> int:
    """计算得分
    基础分: 1000
    时间惩罚: 每秒-1分
    尝试惩罚: 每次多尝试-50分
    """
    base_score = 1000
    time_penalty = int(time_taken)
    attempt_penalty = (attempts - 1) * 50
    score = max(0, base_score - time_penalty - attempt_penalty)
    return score
```

## 成就系统设计

```python
class Achievement:
    """成就类"""
    def __init__(self, name: str, description: str, condition: Callable):
        self.name = name
        self.description = description
        self.condition = condition
        self.unlocked = False

# 示例成就
ACHIEVEMENTS = [
    Achievement("初出茅庐", "完成第一局游戏", lambda record: True),
    Achievement("一击即中", "第一次尝试就猜中", lambda r: r.attempts == 1),
    Achievement("神射手", "3次或更少猜中", lambda r: r.attempts <= 3),
    Achievement("坚持不懈", "尝试10次才猜中", lambda r: r.attempts == 10),
    Achievement("速度之星", "10秒内猜中", lambda r: r.time_taken <= 10),
    Achievement("完美主义", "中等难度满分", lambda r: r.difficulty == "medium" and r.score == 1000),
]
```

## Java vs Python 对比

### 数据类
```java
// Java
public class GameRecord {
    private String playerName;
    private int attempts;
    private int score;

    // 需要手写getter/setter/equals/hashCode
}
```

```python
# Python (dataclass)
from dataclasses import dataclass

@dataclass
class GameRecord:
    player_name: str
    attempts: int
    score: int
    # 自动生成__init__, __repr__, __eq__等
```

### 随机数
```java
// Java
Random random = new Random();
int number = random.nextInt(100) + 1;
```

```python
# Python
import random
number = random.randint(1, 100)
```

## 游戏流程示例

```
========================
   猜数字游戏 v1.0
========================

1. 开始游戏
2. 查看排行榜
3. 查看统计信息
4. 退出

请选择: 1

请选择难度:
1. 简单 (1-50)
2. 中等 (1-100)
3. 困难 (1-200)

请选择: 2

请输入你的名字: Alice

游戏开始！
我已经想好了一个1-100之间的数字。
你有最多10次猜测机会。

请输入你的猜测 (1-100): 50
太小了！再大一点。
剩余尝试次数: 9

请输入你的猜测 (1-100): 75
太大了！再小一点。
剩余尝试次数: 8

[输入hint获取提示]
请输入你的猜测 (1-100): hint
提示: 答案在50-75之间
剩余提示次数: 2

...
```

## 验收标准

- [ ] 基础游戏功能正常
- [ ] 至少实现3个进阶特性
- [ ] 使用装饰器增强功能
- [ ] 历史记录正确保存到JSON
- [ ] 代码结构清晰，有适当注释
- [ ] 处理各种异常情况
- [ ] 用户界面友好

## 扩展想法

1. **网络对战**: 实现多人在线对战（需要socket编程）
2. **AI对手**: 添加AI玩家，与人类比拼
3. **主题模式**: 不同主题有不同的数字范围和规则
4. **图形界面**: 使用tkinter或PyQt创建GUI版本
5. **声音效果**: 添加游戏音效
6. **动画效果**: 添加猜对时的庆祝动画

## 学习检查

完成此项目后，你应该能够：
- [ ] 熟练使用类和对象封装复杂逻辑
- [ ] 灵活运用装饰器增强功能
- [ ] 正确处理用户输入和异常
- [ ] 使用JSON进行数据持久化
- [ ] 设计清晰的项目结构
- [ ] 理解Pythonic代码风格