"""
文件管理器项目 - 参考解答
涵盖上下文管理器、异常处理、文件操作等Python核心特性
import os
import time
import shutil
import logging
from pathlib import Path
from contextlib import contextmanager
from typing import Optional, List, Callable, Any
from datetime import datetime


# ==================== 自定义异常 ====================
class FileOperationError(Exception):
    """文件操作异常基类"""
    pass


class FileCorruptedError(FileOperationError):
    """文件损坏异常"""
    pass


class FileBackupError(FileOperationError):
    """文件备份异常"""
    pass


# ==================== 任务1: 自定义上下文管理器 ====================
class SafeFile:
    """安全的文件操作上下文管理器"""

    def __init__(self, filepath: str, mode: str = 'r', encoding: str = 'utf-8'):
        self.filepath = Path(filepath)
        self.mode = mode
        self.encoding = encoding
        self.file = None

    def __enter__(self):
        """进入上下文：打开文件"""
        try:
            self.file = open(self.filepath, self.mode, encoding=self.encoding)
            logging.info(f"Opened file: {self.filepath} in mode {self.mode}")
            return self.file
        except IOError as e:
            raise FileOperationError(f"Failed to open {self.filepath}: {e}")

    def __exit__(self, exc_type, exc_val, exc_tb):
        """退出上下文：关闭文件，处理异常"""
        if self.file:
            self.file.close()
            logging.info(f"Closed file: {self.filepath}")

        if exc_type is not None:
            logging.error(f"Exception in {self.filepath}: {exc_type.__name__}: {exc_val}")

        # 返回False让异常继续传播
        return False


# ==================== 任务2: contextlib装饰器 ====================
@contextmanager
def temp_directory():
    """创建临时目录的上下文管理器"""
    import tempfile
    temp_dir = Path(tempfile.mkdtemp())
    logging.info(f"Created temp directory: {temp_dir}")
    try:
        yield temp_dir
    finally:
        shutil.rmtree(temp_dir)
        logging.info(f"Removed temp directory: {temp_dir}")


@contextmanager
def timer(name: str = "Operation"):
    """计时器上下文管理器"""
    start_time = time.time()
    print(f"[{name}] Started...")
    try:
        yield
    finally:
        elapsed_time = time.time() - start_time
        print(f"[{name}] Completed in {elapsed_time:.4f}s")


# ==================== 任务3: 文件备份工具 ====================
class FileWriterWithBackup:
    """带备份的文件写入器"""

    def __init__(self, filepath: str, backup_count: int = 3):
        self.filepath = Path(filepath)
        self.backup_dir = self.filepath.parent / "backups"
        self.backup_count = backup_count
        self.backup_dir.mkdir(exist_ok=True)

    def _create_backup(self) -> Optional[Path]:
        """创建备份"""
        if not self.filepath.exists():
            return None

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"{self.filepath.stem}_{timestamp}{self.filepath.suffix}"
        backup_path = self.backup_dir / backup_name

        try:
            shutil.copy2(self.filepath, backup_path)
            logging.info(f"Created backup: {backup_path}")
            self._cleanup_old_backups()
            return backup_path
        except IOError as e:
            raise FileBackupError(f"Failed to create backup: {e}")

    def _cleanup_old_backups(self):
        """清理旧备份，保留最近的N个"""
        backups = sorted(
            self.backup_dir.glob(f"{self.filepath.stem}_*{self.filepath.suffix}"),
            key=lambda p: p.stat().st_mtime,
            reverse=True
        )

        for old_backup in backups[self.backup_count:]:
            old_backup.unlink()
            logging.info(f"Removed old backup: {old_backup}")

    def _restore_from_backup(self, backup_path: Path):
        """从备份恢复"""
        try:
            shutil.copy2(backup_path, self.filepath)
            logging.info(f"Restored from backup: {backup_path}")
        except IOError as e:
            raise FileBackupError(f"Failed to restore from backup: {e}")

    def write(self, content: str):
        """安全写入文件"""
        backup_path = self._create_backup()
        try:
            with open(self.filepath, 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception as e:
            if backup_path:
                self._restore_from_backup(backup_path)
            raise FileOperationError(f"Write failed, restored from backup: {e}")

    def __enter__(self):
        """进入上下文"""
        self._backup_path = self._create_backup()
        self.file = open(self.filepath, 'w', encoding='utf-8')
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        """退出上下文"""
        if self.file:
            self.file.close()

        if exc_type is not None:
            # 发生异常，从备份恢复
            if hasattr(self, '_backup_path') and self._backup_path:
                self._restore_from_backup(self._backup_path)
            logging.error(f"Exception occurred, restored from backup")

        return False


# ==================== 任务4: 异常处理最佳实践 ====================
def process_file(filepath: str) -> dict:
    """处理文件，展示异常处理最佳实践"""
    result = {
        'success': False,
        'word_count': 0,
        'char_count': 0,
        'error': None
    }

    path = Path(filepath)

    # 检查文件存在
    if not path.exists():
        result['error'] = f"File not found: {filepath}"
        return result

    try:
        # 尝试读取文件
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()

        # 检查文件是否为空
        if not content.strip():
            raise FileCorruptedError(f"File is empty: {filepath}")

        # 处理内容
        words = content.split()
        result['word_count'] = len(words)
        result['char_count'] = len(content)
        result['success'] = True

    except UnicodeDecodeError as e:
        # 特定异常：编码问题
        result['error'] = f"Encoding error: {e}"
        logging.error(f"Failed to decode {filepath}: {e}")
        raise FileCorruptedError(f"File encoding error: {e}") from e

    except FileCorruptedError as e:
        # 自定义异常
        result['error'] = str(e)
        logging.error(f"File corrupted: {e}")
        raise

    except Exception as e:
        # 其他未预期的异常
        result['error'] = f"Unexpected error: {e}"
        logging.exception(f"Unexpected error processing {filepath}")
        raise FileOperationError(f"Failed to process file: {e}") from e

    else:
        # 没有异常时执行
        logging.info(f"Successfully processed {filepath}")

    finally:
        # 无论是否异常都执行
        logging.info(f"Processing attempt completed for {filepath}")

    return result


# ==================== 任务5: 批量文件处理 ====================
class BatchFileProcessor:
    """批量文件处理器"""

    def __init__(self, file_paths: List[str], processor_func: Callable[[str], Any]):
        self.file_paths = [Path(p) for p in file_paths]
        self.processor_func = processor_func
        self.results = []
        self.errors = []

    def process_all(self) -> dict:
        """处理所有文件，一个失败不影响其他"""
        success_count = 0
        fail_count = 0

        for i, filepath in enumerate(self.file_paths, 1):
            print(f"Processing {i}/{len(self.file_paths)}: {filepath.name}")
            try:
                result = self.processor_func(str(filepath))
                self.results.append((filepath, result))
                success_count += 1
            except Exception as e:
                error_info = {
                    'filepath': str(filepath),
                    'error': str(e),
                    'error_type': type(e).__name__
                }
                self.errors.append(error_info)
                fail_count += 1
                print(f"  ERROR: {e}")

        return {
            'total': len(self.file_paths),
            'success': success_count,
            'failed': fail_count
        }

    def get_report(self) -> str:
        """生成处理报告"""
        report = ["=" * 60, "Batch Processing Report", "=" * 60]

        report.append(f"\nTotal files: {len(self.file_paths)}")
        report.append(f"Successful: {len(self.results)}")
        report.append(f"Failed: {len(self.errors)}")

        if self.results:
            report.append("\nSuccessful files:")
            for filepath, result in self.results:
                report.append(f"  ✓ {filepath}")

        if self.errors:
            report.append("\nFailed files:")
            for error in self.errors:
                report.append(f"  ✗ {error['filepath']}")
                report.append(f"    Error: {error['error_type']}: {error['error']}")

        report.append("=" * 60)
        return "\n".join(report)


# ==================== 任务6: 文件监控器 ====================
class FileWatcher:
    """文件监控器（简化版）"""

    def __init__(self, path: str, callback: Callable[[dict], None]):
        self.path = Path(path)
        self.callback = callback
        self.file_states = {}
        self.running = False

    def _scan(self):
        """扫描文件变化"""
        current_states = {}

        if self.path.is_file():
            files = [self.path]
        else:
            files = self.path.rglob('*')

        for file in files:
            if file.is_file():
                mtime = file.stat().st_mtime
                current_states[str(file)] = mtime

                # 检查是否是新建文件
                if str(file) not in self.file_states:
                    self.callback({
                        'filepath': str(file),
                        'event_type': 'created'
                    })
                # 检查是否被修改
                elif mtime != self.file_states[str(file)]:
                    self.callback({
                        'filepath': str(file),
                        'event_type': 'modified'
                    })

        # 检查删除的文件
        for file in self.file_states:
            if file not in current_states:
                self.callback({
                    'filepath': file,
                    'event_type': 'deleted'
                })

        self.file_states = current_states

    def __enter__(self):
        """启动监控"""
        self.running = True
        # 初始化状态
        self._scan()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """停止监控"""
        self.running = False
        return False


# ==================== 任务7: 资源池 ====================
class ResourcePool:
    """通用资源池"""

    def __init__(self, resource_factory: Callable, max_size: int = 10):
        self.resource_factory = resource_factory
        self.max_size = max_size
        self.pool = []
        self.created = 0

    @contextmanager
    def acquire(self, timeout: float = 30):
        """获取资源的上下文管理器"""
        resource = None
        start_time = time.time()

        try:
            # 等待可用资源
            while True:
                if self.pool:
                    resource = self.pool.pop()
                    break
                elif self.created < self.max_size:
                    resource = self.resource_factory()
                    self.created += 1
                    break
                elif time.time() - start_time > timeout:
                    raise TimeoutError(f"Timeout waiting for resource after {timeout}s")
                else:
                    time.sleep(0.1)

            yield resource

        finally:
            if resource:
                self.pool.append(resource)


# ==================== 示例使用 ====================
def demo_safe_file():
    """演示SafeFile使用"""
    print("\n" + "=" * 60)
    print("任务1: SafeFile 上下文管理器")
    print("=" * 60)

    # 写入文件
    with SafeFile('test_output.txt', 'w') as f:
        f.write("Hello, SafeFile!\n")
        f.write("This is a test file.\n")

    # 读取文件
    with SafeFile('test_output.txt', 'r') as f:
        content = f.read()
        print("File content:")
        print(content)


def demo_contextmanager():
    """演示contextmanager使用"""
    print("\n" + "=" * 60)
    print("任务2: contextmanager 装饰器")
    print("=" * 60)

    # 临时目录
    with temp_directory() as temp_dir:
        test_file = temp_dir / "test.txt"
        test_file.write_text("Test content in temp directory")
        print(f"Created file in temp dir: {test_file}")
        print(f"File content: {test_file.read_text()}")

    # 计时器
    print("\n计时器示例:")
    with timer("Data processing"):
        time.sleep(0.5)


def demo_file_backup():
    """演示文件备份"""
    print("\n" + "=" * 60)
    print("任务3: 文件备份工具")
    print("=" * 60)

    writer = FileWriterWithBackup('important_data.txt', backup_count=3)

    # 首次写入
    writer.write("Version 1: Initial content\n")
    print("Wrote version 1")

    time.sleep(1)

    # 更新内容
    writer.write("Version 2: Updated content\n")
    print("Wrote version 2")

    # 读取当前内容
    print(f"\nCurrent content:\n{Path('important_data.txt').read_text()}")


def demo_exception_handling():
    """演示异常处理"""
    print("\n" + "=" * 60)
    print("任务4: 异常处理最佳实践")
    print("=" * 60)

    # 创建测试文件
    test_file = Path('test_processing.txt')
    test_file.write_text("Hello world! This is a test file for processing.")

    # 处理文件
    result = process_file('test_processing.txt')
    print(f"Processing result: {result}")


def demo_batch_processing():
    """演示批量处理"""
    print("\n" + "=" * 60)
    print("任务5: 批量文件处理")
    print("=" * 60)

    # 创建测试文件
    test_dir = Path('batch_test_files')
    test_dir.mkdir(exist_ok=True)

    (test_dir / 'file1.txt').write_text("Content of file1")
    (test_dir / 'file2.txt').write_text("Content of file2")
    (test_dir / 'file3.txt').write_text("Content of file3")
    (test_dir / 'corrupted.txt').write_bytes(b'\x80\x81\x82\x83')  # 无效UTF-8

    # 批量处理
    files = [str(test_dir / f) for f in ['file1.txt', 'file2.txt', 'file3.txt', 'corrupted.txt']]

    def count_words(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return len(f.read().split())

    processor = BatchFileProcessor(files, count_words)
    stats = processor.process_all()
    print(f"\nProcessing stats: {stats}")


def demo_resource_pool():
    """演示资源池"""
    print("\n" + "=" * 60)
    print("任务7: 资源池")
    print("=" * 60)

    class Connection:
        def __init__(self, id):
            self.id = id

        def query(self, sql):
            return f"Connection {self.id} executing: {sql}"

    pool = ResourcePool(lambda: Connection(len(pool.pool) + 1), max_size=3)

    # 使用资源
    with pool.acquire() as conn:
        print(conn.query("SELECT * FROM users"))

    with pool.acquire() as conn:
        print(conn.query("SELECT * FROM products"))


def main():
    """运行所有演示"""
    logging.basicConfig(level=logging.INFO, format='%(message)s')

    demo_safe_file()
    demo_contextmanager()
    demo_file_backup()
    demo_exception_handling()
    demo_batch_processing()
    demo_resource_pool()

    # 清理测试文件
    print("\n" + "=" * 60)
    print("清理测试文件...")
    for f in ['test_output.txt', 'important_data.txt', 'test_processing.txt']:
        Path(f).unlink(missing_ok=True)
    shutil.rmtree('batch_test_files', ignore_errors=True)
    shutil.rmtree('backups', ignore_errors=True)
    print("完成!")


if __name__ == '__main__':
    main()