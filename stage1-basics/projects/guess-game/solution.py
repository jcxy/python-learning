"""
猜数字游戏项目 - 参考解答
综合运用类、装饰器、上下文管理器、异常处理等Python核心特性
import random
import time
import json
from pathlib import Path
from datetime import datetime
from dataclasses import dataclass, asdict
from typing import List, Callable, Optional
from functools import wraps


# ==================== 数据模型 ====================
@dataclass
class GameConfig:
    """游戏配置"""
    min_number: int = 1
    max_number: int = 100
    max_attempts: int = 10
    hints_allowed: int = 3
    difficulty: str = "medium"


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


# ==================== 装饰器 ====================
def log_game(func):
    """记录游戏过程"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 游戏开始")
        result = func(*args, **kwargs)
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 游戏结束")
        return result
    return wrapper


def measure_time(func):
    """测量执行时间"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        elapsed_time = time.time() - start_time
        print(f"\n用时: {elapsed_time:.2f}秒")
        return result, elapsed_time
    return wrapper


def validate_range(min_val: int, max_val: int):
    """验证输入范围的装饰器"""
    def decorator(func):
        @wraps(func)
        def wrapper(guess: int, *args, **kwargs):
            if not (min_val <= guess <= max_val):
                print(f"请输入{min_val}-{max_val}之间的数字！")
                return None
            return func(guess, *args, **kwargs)
        return wrapper
    return decorator


# ==================== 成就系统 ====================
class Achievement:
    """成就类"""

    def __init__(self, name: str, description: str, condition: Callable[[GameRecord], bool]):
        self.name = name
        self.description = description
        self.condition = condition
        self.unlocked = False

    def check(self, record: GameRecord) -> bool:
        """检查是否解锁成就"""
        if not self.unlocked and self.condition(record):
            self.unlocked = True
            return True
        return False


class AchievementManager:
    """成就管理器"""

    def __init__(self):
        self.achievements = [
            Achievement("初出茅庐", "完成第一局游戏", lambda r: True),
            Achievement("一击即中", "第一次尝试就猜中", lambda r: r.attempts == 1),
            Achievement("神射手", "3次或更少猜中", lambda r: r.attempts <= 3),
            Achievement("坚持不懈", "尝试10次才猜中", lambda r: r.attempts >= 10),
            Achievement("速度之星", "10秒内猜中", lambda r: r.time_taken <= 10),
            Achievement("完美主义", "中等难度满分", lambda r: r.difficulty == "medium" and r.score >= 900),
            Achievement("困难征服者", "完成困难难度", lambda r: r.difficulty == "hard" and r.success),
        ]

    def check_unlocks(self, record: GameRecord) -> List[Achievement]:
        """检查并返回新解锁的成就"""
        unlocked = []
        for achievement in self.achievements:
            if achievement.check(record):
                unlocked.append(achievement)
        return unlocked

    def show_achievements(self):
        """显示所有成就"""
        print("\n" + "=" * 50)
        print("成就列表:")
        print("=" * 50)
        for achievement in self.achievements:
            status = "[✓]" if achievement.unlocked else "[ ]"
            print(f"{status} {achievement.name}: {achievement.description}")


# ==================== 游戏历史管理器 ====================
class GameHistory:
    """游戏历史管理器"""

    def __init__(self, data_dir: str = "game_data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        self.history_file = self.data_dir / "history.json"
        self.leaderboard_file = self.data_dir / "leaderboard.json"

    def save_record(self, record: GameRecord):
        """保存游戏记录"""
        records = self._load_json(self.history_file, "records", [])
        records.append(asdict(record))
        self._save_json(self.history_file, {"records": records})

    def get_leaderboard(self, difficulty: str = None, limit: int = 10) -> List[GameRecord]:
        """获取排行榜"""
        data = self._load_json(self.leaderboard_file, "scores", [])
        scores = data.copy()

        if difficulty:
            scores = [s for s in scores if s["difficulty"] == difficulty]

        # 按得分降序排序
        scores.sort(key=lambda x: x["score"], reverse=True)
        scores = scores[:limit]

        return [GameRecord(**s) for s in scores]

    def update_leaderboard(self, record: GameRecord):
        """更新排行榜"""
        scores_data = self._load_json(self.leaderboard_file, "scores", [])
        scores_data.append(asdict(record))

        # 只保留每个玩家的最高分
        player_scores = {}
        for score in scores_data:
            player = score["player_name"]
            if player not in player_scores or score["score"] > player_scores[player]["score"]:
                player_scores[player] = score

        self._save_json(self.leaderboard_file, {"scores": list(player_scores.values())})

    def get_player_stats(self, player_name: str) -> dict:
        """获取玩家统计"""
        records = self._load_json(self.history_file, "records", [])
        player_records = [r for r in records if r["player_name"] == player_name]

        if not player_records:
            return {"games_played": 0}

        return {
            "games_played": len(player_records),
            "games_won": sum(1 for r in player_records if r["success"]),
            "best_score": max(r["score"] for r in player_records),
            "total_attempts": sum(r["attempts"] for r in player_records),
            "avg_attempts": sum(r["attempts"] for r in player_records) / len(player_records),
        }

    def _load_json(self, filepath: Path, key: str, default):
        """从JSON文件加载数据"""
        if filepath.exists():
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return data.get(key, default)
            except (json.JSONDecodeError, IOError):
                return default
        return default

    def _save_json(self, filepath: Path, data: dict):
        """保存数据到JSON文件"""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)


# ==================== 游戏主类 ====================
class GuessNumberGame:
    """猜数字游戏主类"""

    def __init__(self, config: GameConfig = None):
        self.config = config or GameConfig()
        self.history = GameHistory()
        self.achievements = AchievementManager()

    @log_game
    @measure_time
    def play_round(self, player_name: str) -> tuple:
        """进行一局游戏"""
        target = random.randint(self.config.min_number, self.config.max_number)
        attempts = 0
        hints_used = 0
        start_time = time.time()

        print(f"\n{'=' * 50}")
        print(f"游戏开始！难度: {self.config.difficulty}")
        print(f"我已经想好了一个{self.config.min_number}-{self.config.max_number}之间的数字。")
        print(f"你有最多{self.config.max_attempts}次猜测机会。")
        print(f"提示次数: {self.config.hints_allowed}")
        print(f"{'=' * 50}\n")

        while attempts < self.config.max_attempts:
            remaining_attempts = self.config.max_attempts - attempts
            print(f"剩余尝试次数: {remaining_attempts}")

            user_input = input(f"请输入你的猜测 ({self.config.min_number}-{self.config.max_number}): ").strip().lower()

            # 检查是否请求提示
            if user_input == "hint":
                if hints_used < self.config.hints_allowed:
                    hint = self._generate_hint(target)
                    print(f"提示: {hint}")
                    hints_used += 1
                    print(f"剩余提示次数: {self.config.hints_allowed - hints_used}")
                else:
                    print("提示次数已用完！")
                continue

            # 验证输入
            try:
                guess = int(user_input)
            except ValueError:
                print("无效输入！请输入数字或'hint'获取提示。")
                continue

            if not (self.config.min_number <= guess <= self.config.max_number):
                print(f"请输入{self.config.min_number}-{self.config.max_number}之间的数字！")
                continue

            attempts += 1

            # 检查猜测
            if guess == target:
                time_taken = time.time() - start_time
                score = self._calculate_score(attempts, time_taken)

                print(f"\n{'=' * 50}")
                print(f"恭喜你猜对了！")
                print(f"答案是 {target}")
                print(f"尝试次数: {attempts}")
                print(f"得分: {score}")
                print(f"{'=' * 50}")

                # 创建记录
                record = GameRecord(
                    player_name=player_name,
                    difficulty=self.config.difficulty,
                    target_number=target,
                    attempts=attempts,
                    time_taken=time_taken,
                    score=score,
                    timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    success=True
                )

                # 保存记录和更新排行榜
                self.history.save_record(record)
                self.history.update_leaderboard(record)

                # 检查成就
                unlocked = self.achievements.check_unlocks(record)
                if unlocked:
                    print("\n解锁新成就！")
                    for achievement in unlocked:
                        print(f"[🏆] {achievement.name}: {achievement.description}")

                return record, time_taken

            elif guess < target:
                print("太小了！再大一点。")
            else:
                print("太大了！再小一点。")

        # 用完所有尝试次数
        print(f"\n很遗憾，你没有在{self.config.max_attempts}次内猜中。")
        print(f"正确答案是: {target}")

        record = GameRecord(
            player_name=player_name,
            difficulty=self.config.difficulty,
            target_number=target,
            attempts=attempts,
            time_taken=time.time() - start_time,
            score=0,
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            success=False
        )

        self.history.save_record(record)
        return record, time.time() - start_time

    def _generate_hint(self, target: int) -> str:
        """生成提示"""
        hints = [
            f"答案的个位数是{target % 10}",
            f"答案是{'偶数' if target % 2 == 0 else '奇数'}",
            f"答案{'大于' if target > 50 else '小于或等于'}50",
            f"答案{'大于' if target > (self.config.max_number + self.config.min_number) // 2 else '小于或等于'}{(self.config.max_number + self.config.min_number) // 2}",
        ]
        return random.choice(hints)

    def _calculate_score(self, attempts: int, time_taken: float) -> int:
        """计算得分"""
        base_score = 1000
        time_penalty = int(time_taken)
        attempt_penalty = (attempts - 1) * 50
        score = max(0, base_score - time_penalty - attempt_penalty)

        # 难度加成
        difficulty_bonus = {"easy": 1.0, "medium": 1.2, "hard": 1.5}
        score = int(score * difficulty_bonus.get(self.config.difficulty, 1.0))

        return score

    def show_leaderboard(self, difficulty: str = None):
        """显示排行榜"""
        print(f"\n{'=' * 50}")
        print(f"排行榜{' - ' + difficulty if difficulty else ''}")
        print(f"{'=' * 50}")

        leaderboard = self.history.get_leaderboard(difficulty, limit=10)

        if not leaderboard:
            print("暂无记录")
            return

        print(f"{'排名':<5}{'玩家':<15}{'难度':<10}{'得分':<10}{'尝试次数':<10}")
        print("-" * 50)

        for i, record in enumerate(leaderboard, 1):
            print(f"{i:<5}{record.player_name:<15}{record.difficulty:<10}{record.score:<10}{record.attempts:<10}")

    def show_player_stats(self, player_name: str):
        """显示玩家统计"""
        stats = self.history.get_player_stats(player_name)

        print(f"\n{'=' * 50}")
        print(f"玩家统计: {player_name}")
        print(f"{'=' * 50}")
        print(f"游戏局数: {stats['games_played']}")
        print(f"获胜局数: {stats['games_won']}")
        if stats['games_played'] > 0:
            print(f"胜率: {stats['games_won'] / stats['games_played'] * 100:.1f}%")
            print(f"最高得分: {stats['best_score']}")
            print(f"平均尝试次数: {stats['avg_attempts']:.1f}")


# ==================== 主菜单 ====================
def get_difficulty_config() -> GameConfig:
    """获取难度配置"""
    print("\n请选择难度:")
    print("1. 简单 (1-50, 15次尝试)")
    print("2. 中等 (1-100, 10次尝试)")
    print("3. 困难 (1-200, 8次尝试)")

    while True:
        choice = input("请选择 (1-3): ").strip()
        if choice == "1":
            return GameConfig(1, 50, 15, 3, "easy")
        elif choice == "2":
            return GameConfig(1, 100, 10, 3, "medium")
        elif choice == "3":
            return GameConfig(1, 200, 8, 2, "hard")
        else:
            print("无效选择，请重新输入。")


def main():
    """主函数"""
    print("=" * 50)
    print("   猜数字游戏 v1.0")
    print("=" * 50)

    # 获取玩家名字
    player_name = input("请输入你的名字: ").strip() or "玩家"

    # 游戏主循环
    while True:
        print("\n" + "=" * 50)
        print("1. 开始游戏")
        print("2. 查看排行榜")
        print("3. 查看个人统计")
        print("4. 查看成就")
        print("5. 退出")
        print("=" * 50)

        choice = input("请选择 (1-5): ").strip()

        if choice == "1":
            config = get_difficulty_config()
            game = GuessNumberGame(config)
            game.play_round(player_name)

        elif choice == "2":
            print("\n请选择要查看的难度:")
            print("1. 全部")
            print("2. 简单")
            print("3. 中等")
            print("4. 困难")

            diff_choice = input("请选择 (1-4): ").strip()
            difficulty_map = {"2": "easy", "3": "medium", "4": "hard"}
            difficulty = difficulty_map.get(diff_choice)

            game = GuessNumberGame()
            game.show_leaderboard(difficulty)

        elif choice == "3":
            game = GuessNumberGame()
            game.show_player_stats(player_name)

        elif choice == "4":
            game = GuessNumberGame()
            game.achievements.show_achievements()

        elif choice == "5":
            print("\n谢谢游玩！再见！")
            break

        else:
            print("无效选择，请重新输入。")


if __name__ == '__main__':
    main()