"""
Python标准库示例 - 常用模块
面向有Java经验的开发者，展示Python标准库的强大功能
"""

import os
import sys
import json
import logging
import hashlib
import tempfile
import shutil
from pathlib import Path
from datetime import datetime, timedelta
from typing import Any, Dict, List
from urllib.parse import urlparse, parse_qs


# ============================================================
# 1. os 模块 - 系统操作
# ============================================================

def demo_os():
    """演示os模块的使用"""
    print("=" * 50)
    print("os模块示例")
    print("=" * 50)

    # 获取当前工作目录
    print(f"当前目录: {os.getcwd()}")

    # 环境变量
    print(f"用户名: {os.getenv('USERNAME', 'Unknown')}")
    os.environ['MY_VAR'] = 'test_value'
    print(f"自定义变量: {os.getenv('MY_VAR')}")

    # 路径操作
    print(f"\n路径操作:")
    path = os.path.join('folder', 'subfolder', 'file.txt')
    print(f"拼接路径: {path}")
    print(f"绝对路径: {os.path.abspath(path)}")
    print(f"目录名: {os.path.dirname(path)}")
    print(f"文件名: {os.path.basename(path)}")
    print(f"文件扩展名: {os.path.splitext(path)[1]}")

    # 文件操作
    print(f"\n文件操作:")
    print(f"当前目录下的文件: {os.listdir('.')[:5]}...")  # 只显示前5个

    # 创建临时目录
    temp_dir = tempfile.mkdtemp()
    print(f"创建临时目录: {temp_dir}")
    os.rmdir(temp_dir)  # 清理


# ============================================================
# 2. sys 模块 - 系统相关
# ============================================================

def demo_sys():
    """演示sys模块的使用"""
    print("\n" + "=" * 50)
    print("sys模块示例")
    print("=" * 50)

    # Python版本
    print(f"Python版本: {sys.version}")
    print(f"版本信息: {sys.version_info}")

    # 系统平台
    print(f"操作系统: {sys.platform}")

    # 路径信息
    print(f"Python可执行文件: {sys.executable}")
    print(f"模块搜索路径: {sys.path[:3]}...")

    # 命令行参数
    print(f"\n命令行参数: {sys.argv}")

    # 递归限制
    print(f"递归深度限制: {sys.getrecursionlimit()}")


# ============================================================
# 3. pathlib - 面向对象的路径操作（推荐）
# ============================================================

def demo_pathlib():
    """演示pathlib的使用"""
    print("\n" + "=" * 50)
    print("pathlib模块示例")
    print("=" * 50)

    # 创建Path对象
    current_dir = Path('.')
    print(f"当前目录: {current_dir}")
    print(f"绝对路径: {current_dir.absolute()}")

    # 路径拼接
    new_path = current_dir / 'subfolder' / 'file.txt'
    print(f"拼接路径: {new_path}")

    # 路径信息
    print(f"父目录: {new_path.parent}")
    print(f"文件名: {new_path.name}")
    print(f"文件名（不含扩展名）: {new_path.stem}")
    print(f"扩展名: {new_path.suffix}")

    # 文件操作
    print(f"\n当前目录下的.py文件:")
    py_files = list(current_dir.glob('*.py'))[:5]
    for file in py_files:
        print(f"  - {file.name}")

    # 检查路径
    print(f"\n路径检查:")
    print(f"当前目录存在: {current_dir.exists()}")
    print(f"当前目录是目录: {current_dir.is_dir()}")

    # 创建目录
    temp_dir = Path('temp_test_dir')
    temp_dir.mkdir(exist_ok=True)
    print(f"创建目录: {temp_dir}")
    temp_dir.rmdir()  # 清理


# ============================================================
# 4. json 模块 - JSON处理
# ============================================================

def demo_json():
    """演示json模块的使用"""
    print("\n" + "=" * 50)
    print("json模块示例")
    print("=" * 50)

    # Python对象转JSON
    data = {
        "name": "Alice",
        "age": 30,
        "skills": ["Python", "Java", "Go"],
        "active": True,
        "address": {
            "city": "Beijing",
            "zip": "100000"
        }
    }

    # 序列化
    json_str = json.dumps(data, indent=2, ensure_ascii=False)
    print("JSON字符串:")
    print(json_str)

    # 反序列化
    parsed = json.loads(json_str)
    print(f"\n解析后: {parsed['name']}, {parsed['age']}岁")

    # 文件操作
    json_file = Path('temp_data.json')
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    with open(json_file, 'r', encoding='utf-8') as f:
        loaded = json.load(f)
    print(f"\n从文件加载: {loaded['name']}")

    json_file.unlink()  # 清理


# ============================================================
# 5. logging 模块 - 日志记录
# ============================================================

def demo_logging():
    """演示logging模块的使用"""
    print("\n" + "=" * 50)
    print("logging模块示例")
    print("=" * 50)

    # 配置日志
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('app.log', encoding='utf-8'),
            logging.StreamHandler()
        ]
    )

    logger = logging.getLogger(__name__)

    # 不同级别的日志
    logger.debug("这是调试信息")
    logger.info("这是普通信息")
    logger.warning("这是警告信息")
    logger.error("这是错误信息")
    logger.critical("这是严重错误")

    print("\n日志已写入app.log文件")

    # 清理
    Path('app.log').unlink(missing_ok=True)


# ============================================================
# 6. datetime 模块 - 日期时间处理
# ============================================================

def demo_datetime():
    """演示datetime模块的使用"""
    print("\n" + "=" * 50)
    print("datetime模块示例")
    print("=" * 50)

    # 当前时间
    now = datetime.now()
    print(f"当前时间: {now}")
    print(f"格式化: {now.strftime('%Y-%m-%d %H:%M:%S')}")

    # 创建日期
    specific_date = datetime(2024, 1, 1, 12, 0, 0)
    print(f"\n指定时间: {specific_date}")

    # 时间差
    delta = now - specific_date
    print(f"时间差: {delta.days}天")

    # 时间计算
    tomorrow = now + timedelta(days=1)
    next_week = now + timedelta(weeks=1)
    print(f"\n明天: {tomorrow.strftime('%Y-%m-%d')}")
    print(f"下周: {next_week.strftime('%Y-%m-%d')}")

    # 字符串解析
    date_str = "2024-01-15 14:30:00"
    parsed_date = datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S')
    print(f"\n解析时间: {parsed_date}")

    # 时间戳
    timestamp = now.timestamp()
    print(f"时间戳: {timestamp}")
    print(f"从时间戳恢复: {datetime.fromtimestamp(timestamp)}")


# ============================================================
# 7. hashlib - 哈希和加密
# ============================================================

def demo_hashlib():
    """演示hashlib模块的使用"""
    print("\n" + "=" * 50)
    print("hashlib模块示例")
    print("=" * 50)

    # MD5
    text = "Hello, World!"
    md5_hash = hashlib.md5(text.encode()).hexdigest()
    print(f"MD5: {md5_hash}")

    # SHA-256
    sha256_hash = hashlib.sha256(text.encode()).hexdigest()
    print(f"SHA-256: {sha256_hash}")

    # 文件哈希
    temp_file = Path('temp_hash_test.txt')
    temp_file.write_text(text)
    with open(temp_file, 'rb') as f:
        file_hash = hashlib.sha256(f.read()).hexdigest()
    print(f"文件SHA-256: {file_hash}")

    temp_file.unlink()  # 清理


# ============================================================
# 8. urllib.parse - URL解析
# ============================================================

def demo_urllib():
    """演示urllib.parse模块的使用"""
    print("\n" + "=" * 50)
    print("urllib.parse模块示例")
    print("=" * 50)

    url = "https://example.com:8080/path/to/page?name=John&age=30#section"

    # 解析URL
    parsed = urlparse(url)
    print(f"URL解析:")
    print(f"  scheme: {parsed.scheme}")
    print(f"  netloc: {parsed.netloc}")
    print(f"  path: {parsed.path}")
    print(f"  params: {parsed.params}")
    print(f"  query: {parsed.query}")
    print(f"  fragment: {parsed.fragment}")

    # 解析查询参数
    query_dict = parse_qs(parsed.query)
    print(f"\n查询参数: {query_dict}")


# ============================================================
# 9. 文件操作综合示例
# ============================================================

class FileProcessor:
    """文件处理器类"""

    def __init__(self, base_dir: str = "."):
        self.base_dir = Path(base_dir)

    def find_files_by_extension(self, extension: str) -> List[Path]:
        """按扩展名查找文件"""
        return list(self.base_dir.glob(f"*.{extension}"))

    def get_file_info(self, filepath: Path) -> Dict[str, Any]:
        """获取文件信息"""
        stat = filepath.stat()
        return {
            "name": filepath.name,
            "size": stat.st_size,
            "created": datetime.fromtimestamp(stat.st_ctime),
            "modified": datetime.fromtimestamp(stat.st_mtime),
        }

    def create_backup(self, filepath: Path, backup_dir: str = "backup") -> Path:
        """创建备份"""
        backup_path = Path(backup_dir)
        backup_path.mkdir(exist_ok=True)
        backup_file = backup_path / f"{filepath.stem}_backup{filepath.suffix}"
        shutil.copy2(filepath, backup_file)
        return backup_file


def demo_file_operations():
    """演示文件操作"""
    print("\n" + "=" * 50)
    print("文件操作示例")
    print("=" * 50)

    processor = FileProcessor()

    # 查找Python文件
    py_files = processor.find_files_by_extension("py")[:3]
    print(f"找到{len(py_files)}个Python文件")
    for file in py_files:
        info = processor.get_file_info(file)
        print(f"  {info['name']}: {info['size']} bytes")


# ============================================================
# 10. 配置文件处理
# ============================================================

class ConfigManager:
    """配置管理器"""

    def __init__(self, config_file: str = "config.json"):
        self.config_file = Path(config_file)
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """加载配置"""
        if self.config_file.exists():
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"version": "1.0", "debug": False}

    def save_config(self):
        """保存配置"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)

    def get(self, key: str, default: Any = None) -> Any:
        """获取配置项"""
        return self.config.get(key, default)

    def set(self, key: str, value: Any):
        """设置配置项"""
        self.config[key] = value


def demo_config():
    """演示配置管理"""
    print("\n" + "=" * 50)
    print("配置管理示例")
    print("=" * 50)

    # 创建配置文件
    config = ConfigManager('temp_config.json')
    config.set('app_name', 'MyApp')
    config.set('version', '2.0')
    config.set('features', ['feature1', 'feature2'])
    config.save_config()

    # 读取配置
    print(f"应用名称: {config.get('app_name')}")
    print(f"版本: {config.get('version')}")

    # 清理
    Path('temp_config.json').unlink(missing_ok=True)


# ============================================================
# 主函数
# ============================================================

def main():
    """运行所有示例"""
    demo_os()
    demo_sys()
    demo_pathlib()
    demo_json()
    demo_logging()
    demo_datetime()
    demo_hashlib()
    demo_urllib()
    demo_file_operations()
    demo_config()

    print("\n" + "=" * 50)
    print("所有示例运行完成！")
    print("=" * 50)


if __name__ == '__main__':
    main()