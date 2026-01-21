"""
Pytest单元测试示例
面向有Java经验的开发者，展示Python的测试框架

需要安装pytest：
pip install pytest pytest-asyncio

运行测试：
pytest 05-testing.py -v
"""

import pytest
from typing import List, Optional
from dataclasses import dataclass
from datetime import datetime


# ============================================================
# 被测试的代码
# ============================================================

class Calculator:
    """简单计算器类"""

    @staticmethod
    def add(a: float, b: float) -> float:
        """加法"""
        return a + b

    @staticmethod
    def subtract(a: float, b: float) -> float:
        """减法"""
        return a - b

    @staticmethod
    def multiply(a: float, b: float) -> float:
        """乘法"""
        return a * b

    @staticmethod
    def divide(a: float, b: float) -> float:
        """除法"""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b


@dataclass
class User:
    """用户类"""
    id: int
    name: str
    email: str

    def validate(self) -> bool:
        """验证用户数据"""
        return (
            self.id > 0 and
            len(self.name) > 0 and
            "@" in self.email
        )


class UserRepository:
    """用户仓储类"""

    def __init__(self):
        self.users: List[User] = []

    def add(self, user: User) -> User:
        """添加用户"""
        if not user.validate():
            raise ValueError("Invalid user data")
        self.users.append(user)
        return user

    def find_by_id(self, user_id: int) -> Optional[User]:
        """根据ID查找用户"""
        for user in self.users:
            if user.id == user_id:
                return user
        return None

    def delete(self, user_id: int) -> bool:
        """删除用户"""
        user = self.find_by_id(user_id)
        if user:
            self.users.remove(user)
            return True
        return False

    def count(self) -> int:
        """用户总数"""
        return len(self.users)


# ============================================================
# 基础测试
# ============================================================

class TestCalculator:
    """计算器测试类（类似JUnit的测试类）"""

    def test_add(self):
        """测试加法"""
        calc = Calculator()
        assert calc.add(2, 3) == 5
        assert calc.add(-1, 1) == 0
        assert calc.add(0, 0) == 0

    def test_subtract(self):
        """测试减法"""
        calc = Calculator()
        assert calc.subtract(5, 3) == 2
        assert calc.subtract(0, 5) == -5

    def test_multiply(self):
        """测试乘法"""
        calc = Calculator()
        assert calc.multiply(2, 3) == 6
        assert calc.multiply(-2, 3) == -6

    def test_divide(self):
        """测试除法"""
        calc = Calculator()
        assert calc.divide(6, 2) == 3
        assert calc.divide(5, 2) == 2.5

    def test_divide_by_zero(self):
        """测试除零异常"""
        calc = Calculator()
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calc.divide(1, 0)


# ============================================================
# 参数化测试
# ============================================================

class TestParameterized:
    """参数化测试示例"""

    @pytest.mark.parametrize("a,b,expected", [
        (1, 2, 3),
        (0, 0, 0),
        (-1, 1, 0),
        (100, 200, 300),
    ])
    def test_add_multiple_cases(self, a, b, expected):
        """使用多组参数测试加法"""
        calc = Calculator()
        assert calc.add(a, b) == expected

    @pytest.mark.parametrize("input,expected", [
        ("hello", 5),
        ("world", 5),
        ("", 0),
        ("python", 6),
    ])
    def test_string_length(self, input, expected):
        """测试字符串长度"""
        assert len(input) == expected


# ============================================================
# Fixture（测试夹具）
# ============================================================

@pytest.fixture
def sample_user():
    """创建测试用户"""
    return User(id=1, name="Alice", email="alice@example.com")


@pytest.fixture
def user_repository():
    """创建用户仓储"""
    return UserRepository()


@pytest.fixture
def repository_with_users(user_repository):
    """创建包含用户的仓储"""
    user_repository.add(User(id=1, name="Alice", email="alice@example.com"))
    user_repository.add(User(id=2, name="Bob", email="bob@example.com"))
    return user_repository


class TestUserRepository:
    """用户仓储测试类"""

    def test_add_user(self, user_repository, sample_user):
        """测试添加用户"""
        user = user_repository.add(sample_user)
        assert user.id == 1
        assert user_repository.count() == 1

    def test_add_invalid_user(self, user_repository):
        """测试添加无效用户"""
        invalid_user = User(id=0, name="", email="invalid")
        with pytest.raises(ValueError):
            user_repository.add(invalid_user)

    def test_find_by_id(self, repository_with_users):
        """测试查找用户"""
        user = repository_with_users.find_by_id(1)
        assert user is not None
        assert user.name == "Alice"

    def test_find_by_id_not_found(self, repository_with_users):
        """测试查找不存在的用户"""
        user = repository_with_users.find_by_id(999)
        assert user is None

    def test_delete_user(self, repository_with_users):
        """测试删除用户"""
        result = repository_with_users.delete(1)
        assert result is True
        assert repository_with_users.count() == 1

    def test_delete_user_not_found(self, repository_with_users):
        """测试删除不存在的用户"""
        result = repository_with_users.delete(999)
        assert result is False


# ============================================================
# 异常测试
# ============================================================

class TestExceptions:
    """异常测试示例"""

    def test_raise_exception(self):
        """测试抛出异常"""
        with pytest.raises(ValueError):
            raise ValueError("Some error")

    def test_exception_message(self):
        """测试异常消息"""
        with pytest.raises(ValueError, match="must be positive"):
            raise ValueError("Number must be positive")

    def test_exception_attributes(self):
        """测试异常属性"""
        with pytest.raises(ValueError) as excinfo:
            raise ValueError("Error message")

        assert str(excinfo.value) == "Error message"


# ============================================================
# 跳过和标记测试
# ============================================================

class TestSkipped:
    """跳过和标记测试示例"""

    @pytest.mark.skip(reason="Not implemented yet")
    def test_not_ready(self):
        """这个测试会被跳过"""
        assert False

    @pytest.mark.skipif(True, reason="Condition not met")
    def test_skip_condition(self):
        """条件跳过"""
        assert False

    @pytest.mark.slow
    def test_marked_as_slow(self):
        """标记为慢速测试"""
        import time
        time.sleep(0.1)
        assert True

    @pytest.mark.unit
    def test_marked_as_unit(self):
        """标记为单元测试"""
        assert True


# ============================================================
# Mock和Patch
# ============================================================

from unittest.mock import Mock, patch, MagicMock


class TestMock:
    """Mock测试示例"""

    def test_mock_return_value(self):
        """测试Mock返回值"""
        mock_func = Mock(return_value=42)
        assert mock_func() == 42
        assert mock_func(1, 2, 3) == 42

    def test_mock_side_effect(self):
        """测试Mock副作用"""
        mock_func = Mock(side_effect=[1, 2, 3])
        assert mock_func() == 1
        assert mock_func() == 2
        assert mock_func() == 3

    def test_mock_with_patch(self):
        """测试使用patch"""
        # 创建一个简单的类用于测试patch
        class TestClass:
            def get_length(self, string):
                return len(string)

        # patch TestClass的get_length方法
        with patch.object(TestClass, 'get_length', return_value=999):
            test_obj = TestClass()
            assert test_obj.get_length("hello") == 999

        # patch结束后恢复正常
        test_obj = TestClass()
        assert test_obj.get_length("hello") == 5

    def test_mock_object(self):
        """测试Mock对象"""
        mock_user = Mock()
        mock_user.name = "Alice"
        mock_user.age = 30

        assert mock_user.name == "Alice"
        assert mock_user.age == 30
        mock_user.some_method.assert_not_called()


# ============================================================
# 异步测试
# ============================================================

import asyncio


class AsyncCalculator:
    """异步计算器"""

    async def async_add(self, a: float, b: float) -> float:
        """异步加法"""
        await asyncio.sleep(0.01)  # 模拟异步操作
        return a + b


@pytest.mark.asyncio
class TestAsync:
    """异步测试示例"""

    async def test_async_add(self):
        """测试异步加法"""
        calc = AsyncCalculator()
        result = await calc.async_add(2, 3)
        assert result == 5

    async def test_async_multiple(self):
        """测试多个异步操作"""
        calc = AsyncCalculator()
        results = await asyncio.gather(
            calc.async_add(1, 2),
            calc.async_add(3, 4),
            calc.async_add(5, 6)
        )
        assert results == [3, 7, 11]


# ============================================================
# Setup和Teardown
# ============================================================

class TestLifecycle:
    """测试生命周期示例"""

    def setup_method(self):
        """每个测试方法前执行（类似JUnit的@Before）"""
        print("\nSetting up test method")
        self.calculator = Calculator()

    def teardown_method(self):
        """每个测试方法后执行（类似JUnit的@After）"""
        print("Tearing down test method")

    def setup_class(self):
        """测试类开始前执行（类似JUnit的@BeforeClass）"""
        print("\nSetting up test class")

    def teardown_class(self):
        """测试类结束后执行（类似JUnit的@AfterClass）"""
        print("Tearing down test class")

    def test_one(self):
        """测试1"""
        assert self.calculator.add(1, 2) == 3

    def test_two(self):
        """测试2"""
        assert self.calculator.subtract(5, 3) == 2


# ============================================================
# 自定义断言
# ============================================================

def assert_user_valid(user: User):
    """自定义断言：验证用户有效"""
    assert user.id > 0, f"User ID must be positive, got {user.id}"
    assert len(user.name) > 0, "User name must not be empty"
    assert "@" in user.email, f"Invalid email: {user.email}"


class TestCustomAssertions:
    """自定义断言测试"""

    def test_custom_assertion(self):
        """测试自定义断言"""
        user = User(id=1, name="Alice", email="alice@example.com")
        assert_user_valid(user)

    def test_custom_assertion_failure(self):
        """测试自定义断言失败"""
        user = User(id=0, name="", email="invalid")
        with pytest.raises(AssertionError):
            assert_user_valid(user)


# ============================================================
# 临时文件和目录测试
# ============================================================

class TestWithTmpPath:
    """使用临时目录的测试"""

    def test_with_tmp_path(self, tmp_path):
        """pytest内置的tmp_path fixture"""
        # 创建临时文件
        test_file = tmp_path / "test.txt"
        test_file.write_text("Hello, World!")

        # 读取并验证
        content = test_file.read_text()
        assert content == "Hello, World!"

        # 验证文件存在
        assert test_file.exists()

    # pytest会自动清理临时目录


# ============================================================
# 运行提示
# ============================================================

if __name__ == '__main__':
    print("""
Pytest测试示例
====================

运行所有测试:
    pytest 05-testing.py -v

运行特定测试类:
    pytest 05-testing.py::TestCalculator -v

运行带标记的测试:
    pytest 05-testing.py -m slow

运行并显示打印输出:
    pytest 05-testing.py -v -s

生成覆盖率报告（需要安装pytest-cov）:
    pytest 05-testing.py --cov=. --cov-report=html

注意：使用if __name__ == '__main__'时，pytest不会运行这里的代码
使用pytest命令运行测试，不要直接运行此文件
    """)