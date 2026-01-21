from ast import Dict, List
import shutil
import tempfile
from typing import Any

# ============================================================
# 1. os 模块 - 系统操作
# ============================================================
import os
def demo_os():
    print("="*50)
    print("os模块示例")
    print("="*50)

    # 获取当前工作目录
    print(f"当前目录：{os.getcwd()}")
    # 环境变量
    print(f"用户名：{os.getenv('USERNAME', '未设置')}")
    os.environ['MY_VAR'] = 'Hello, World!'
    print(f"MY_VAR: {os.getenv('MY_VAR', '未设置')}")
    
    # 路径操作
    path = os.path.join('dir1', 'dir2', 'file.txt')
    print(f"路径拼接结果：{path}")
    print(f"路径是否存在：{os.path.exists(path)}")
    print(f"路径是否为目录：{os.path.isdir(path)}")
    print(f"路径是否为文件：{os.path.isfile(path)}")
    print(f"绝对路径：{os.path.abspath(path)}")
    print(f"目录名：{os.path.dirname(path)}")
    print(f"文件名：{os.path.basename(path)}")
    print(f"文件扩展名：{os.path.splitext(path)[1]}")

    # 文件操作
    print(f"文件是否可执行：{os.access(path, os.X_OK)}")
    print(f"文件是否可读：{os.access(path, os.R_OK)}")
    print(f"文件是否可写：{os.access(path, os.W_OK)}")
    try:
        print(f"文件大小：{os.path.getsize(path)} 字节")
    except FileNotFoundError:
        print("文件大小：文件不存在")
    print(f"当前目录下的文件：{os.listdir('.')[:5]}...")

    # 创建临时目录
    temp_dir = tempfile.mkdtemp()
    print(f"创建的临时目录：{temp_dir}")

# ============================================================
# 2. sys 模块 - 系统相关
# ============================================================
import sys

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
import pathlib

def demo_pathlib():
    """演示pathlib模块的使用"""
    print("\n" + "=" * 50)
    print("pathlib模块示例")
    print("=" * 50)

    # 当前目录
    current_dir = pathlib.Path('.')
    print(f"当前目录: {current_dir}")
    print(f"是否为目录: {current_dir.is_dir()}")
    print(f"是否为文件: {current_dir.is_file()}")

    # 路径拼接
    joined_path = current_dir / 'dir1' / 'dir2' / 'file.txt'
    print(f"路径拼接结果: {joined_path}")
    print(f"路径是否存在: {joined_path.exists()}")

    # 目录遍历
    print("\n当前目录下的文件:")
    for item in current_dir.iterdir():
        print(item)

# ============================================================
# 4. json 模块 - JSON处理
# ============================================================
import json

def demo_json():
    """演示json模块的使用"""
    print("\n" + "=" * 50)
    print("json模块示例")
    print("=" * 50)

    # 示例数据
    data = {
        "name": "张三",
        "age": 30,
        "is_student": False,
        "courses": ["Math", "Science"]
    }

    # 序列化（Python对象 -> JSON字符串）
    json_str = json.dumps(data, ensure_ascii=False, indent=2)
    print("序列化后的JSON字符串:")
    print(json_str)

    # 反序列化（JSON字符串 -> Python对象）
    parsed_data = json.loads(json_str)
    print("\n反序列化后的Python对象:")
    print(parsed_data)
    print(f"姓名: {parsed_data['name']}")
    print(f"课程列表: {parsed_data['courses']}")

# ============================================================
# 5. logging 模块 - 日志记录
# ============================================================
import logging

def demo_logging():
    """演示logging模块的使用"""
    print("\n" + "=" * 50)
    print("logging模块示例")
    print("=" * 50)

    # 配置日志记录
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # 创建日志记录器
    logger = logging.getLogger(__name__)

    # 记录不同级别的日志
    logger.debug("这是一条调试信息")
    logger.info("这是一条信息")
    logger.warning("这是一条警告")
    logger.error("这是一条错误")
    logger.critical("这是一条严重错误")
# ============================================================
# 6. datetime 模块 - 日期时间处理
# ============================================================
from datetime import datetime, timedelta
def demo_datetime():
    """演示datetime模块的使用"""
    print("\n" + "=" * 50)
    print("datetime模块示例")
    print("=" * 50)

    # 当前时间
    now = datetime.now()
    print(f"当前时间: {now}")
    print(f"当前时间的日期部分: {now.date()}")
    print(f"当前时间的时间部分: {now.time()}")

    # 时间格式化
    formatted = now.strftime("%Y-%m-%d %H:%M:%S")
    print(f"格式化后的时间: {formatted}")

    # 时间解析
    parsed = datetime.strptime("2023-05-15 14:30:00", "%Y-%m-%d %H:%M:%S")
    print(f"解析后的时间: {parsed}")

    # 创建日期时间
    specific_date = datetime(2025, 1, 19, 12, 0, 0)
    print(f"创建的日期时间: {specific_date}")
    print(f"日期的年、月、日: {specific_date.year}, {specific_date.month}, {specific_date.day}")
    print(f"日期的时、分、秒: {specific_date.hour}, {specific_date.minute}, {specific_date.second}")
    delta = now - specific_date
    print(f"与当前时间的时间差: {delta}")

    # 时间计算
    tomorrow = specific_date + timedelta(days=1)
    print(f"明天的日期: {tomorrow}")
    next_week = specific_date + timedelta(weeks=1)
    print(f"下周的日期: {next_week}")

    # 时间戳
    timestamp = now.timestamp()
    print(f"时间戳: {timestamp}")
    print(f"从时间戳恢复: {datetime.fromtimestamp(timestamp)}")

# ============================================================
# 7. hashlib - 哈希和加密
# ============================================================
import hashlib
from pathlib import Path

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
from urllib.parse import urlparse, parse_qs
def demo_urllib():
    """演示urllib.parse模块的使用"""
    print("\n" + "=" * 50)
    print("urllib.parse模块示例")
    print("=" * 50)

    # URL解析
    url = "https://www.example.com/path?key1=value1&key2=value2#fragment"
    parsed_url = urlparse(url)
    print(f"解析后的URL: {parsed_url}")
    print(f"协议: {parsed_url.scheme}")
    print(f"域名: {parsed_url.netloc}")
    print(f"路径: {parsed_url.path}")
    print(f"查询参数: {parsed_url.query}")
    print(f"片段: {parsed_url.fragment}")

    # 查询参数解析
    query_dict = parse_qs(parsed_url.query)
    print(f"查询参数字典: {query_dict}")
    print(f"key1的值: {query_dict['key1'][0]}")
    print(f"key2的值: {query_dict['key2'][0]}")

# ============================================================
# 9. 文件操作综合示例
# ============================================================
class FileProcessor:
    def __init__(self,base_dir: str = "."):
        self.base_dir = Path(base_dir)
    def find_files_by_extension(self, extension: str) -> List[Path]:
        """查找指定目录下所有扩展名为extension的文件"""
        return list(self.base_dir.glob(f"*.{extension}"))
    def get_file_info(self, filepath: Path) -> Dict[str, Any]:
        """获取文件的基本信息"""
        stat = filepath.stat()
        return {
            "filename": filepath.name,
            "size": stat.st_size,
            "created": datetime.fromtimestamp(stat.st_ctime),
            "modified": datetime.fromtimestamp(stat.st_mtime),
            "accessed": datetime.fromtimestamp(stat.st_atime)
        }
    
    def create_backup(self, filepath: Path, backup_dir: str = "backup") -> Path:
        """创建文件的备份"""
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
        print(f"  {info['filename']}: {info['size']} bytes")

# ============================================================
# 10. 配置文件处理
# ============================================================
class ConfigManager:
    def __init__(self, config_file: str = "config.json"):
        self.config_file = Path(config_file)
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """加载配置文件"""
        if self.config_file.exists():
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"version": 1.0,"debug": False}
    
    def save_config(self):
        """保存配置文件"""
        with open(self.config_file,'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)

    def get(self,key: str, default: Any = None) -> Any:
        """获取配置项"""
        return self.config.get(key, default)

    def set(self, key: str, value: Any):
        """设置配置项"""
        self.config[key] = value

def demo_config():
    """演示配置文件处理"""
    print("\n" + "=" * 50)
    print("配置文件示例")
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
    """主函数"""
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