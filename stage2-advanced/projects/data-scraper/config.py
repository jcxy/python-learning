"""
配置管理模块
使用类型注解和dataclass实现强类型配置
"""

import json
import logging
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import List, Dict, Optional, Any
from enum import Enum


class LogLevel(Enum):
    """日志级别枚举"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"


@dataclass
class ScraperConfig:
    """爬虫配置"""

    # 目标URL
    urls: List[str] = field(default_factory=list)

    # 并发设置
    max_concurrent: int = 5
    max_retries: int = 3
    request_timeout: int = 30

    # 代理设置
    proxies: List[str] = field(default_factory=list)

    # 请求头
    headers: Dict[str, str] = field(default_factory=dict)

    # 输出设置
    output_dir: str = "output"
    output_format: str = "json"  # json, csv, both

    # 日志设置
    log_level: LogLevel = LogLevel.INFO
    log_file: Optional[str] = None


@dataclass
class AnalysisConfig:
    """分析配置"""

    # 数据清洗
    remove_duplicates: bool = True
    fill_missing: bool = True
    fill_strategy: str = "mean"  # mean, median, mode, drop

    # 分析功能
    compute_stats: bool = True
    compute_correlation: bool = True
    plot_distributions: bool = False


@dataclass
class AppConfig:
    """应用总配置"""

    scraper: ScraperConfig = field(default_factory=ScraperConfig)
    analysis: AnalysisConfig = field(default_factory=AnalysisConfig)


class ConfigManager:
    """配置管理器"""

    def __init__(self, config_file: Optional[Path] = None):
        self.config_file = config_file
        self.config = AppConfig()

        if config_file and config_file.exists():
            self.load_from_file(config_file)

    def load_from_file(self, filepath: Path) -> None:
        """从JSON文件加载配置"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)

            # 解析配置
            scraper_data = data.get('scraper', {})

            # 转换日志级别
            if 'log_level' in scraper_data:
                scraper_data['log_level'] = LogLevel(scraper_data['log_level'])

            self.config.scraper = ScraperConfig(**scraper_data)

            analysis_data = data.get('analysis', {})
            self.config.analysis = AnalysisConfig(**analysis_data)

            logging.info(f"配置已从 {filepath} 加载")

        except (json.JSONDecodeError, TypeError, ValueError) as e:
            logging.error(f"加载配置文件失败: {e}")
            raise

    def save_to_file(self, filepath: Optional[Path] = None) -> None:
        """保存配置到JSON文件"""
        filepath = filepath or self.config_file
        if not filepath:
            raise ValueError("未指定配置文件路径")

        filepath = Path(filepath)
        filepath.parent.mkdir(parents=True, exist_ok=True)

        # 转换为可序列化的字典
        data = {
            'scraper': asdict(self.config.scraper),
            'analysis': asdict(self.config.analysis)
        }

        # 转换LogLevel为字符串
        data['scraper']['log_level'] = self.config.scraper.log_level.value

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        logging.info(f"配置已保存到 {filepath}")

    def get_scraper_config(self) -> ScraperConfig:
        """获取爬虫配置"""
        return self.config.scraper

    def get_analysis_config(self) -> AnalysisConfig:
        """获取分析配置"""
        return self.config.analysis

    @staticmethod
    def create_default_config(filepath: Path) -> None:
        """创建默认配置文件"""
        config_manager = ConfigManager()
        config_manager.save_to_file(filepath)


def setup_logging(config: ScraperConfig) -> None:
    """设置日志"""
    log_level = getattr(logging, config.log_level.value)

    handlers: List[logging.Handler] = [logging.StreamHandler()]

    if config.log_file:
        log_path = Path(config.log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        handlers.append(logging.FileHandler(log_path, encoding='utf-8'))

    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=handlers
    )


# 默认配置示例
DEFAULT_CONFIG = {
    "scraper": {
        "urls": [
            "https://httpbin.org/json",
            "https://httpbin.org/uuid",
            "https://httpbin.org/delay/1"
        ],
        "max_concurrent": 5,
        "max_retries": 3,
        "request_timeout": 30,
        "output_dir": "output",
        "output_format": "json",
        "log_level": "INFO"
    },
    "analysis": {
        "remove_duplicates": True,
        "fill_missing": True,
        "fill_strategy": "mean",
        "compute_stats": True,
        "compute_correlation": True
    }
}


if __name__ == '__main__':
    """测试配置管理"""
    # 创建默认配置文件
    config_file = Path('config.json')
    ConfigManager.create_default_config(config_file)
    print(f"默认配置已创建: {config_file}")

    # 加载配置
    manager = ConfigManager(config_file)
    print(f"爬虫配置: {manager.config.scraper}")
    print(f"分析配置: {manager.config.analysis}")

    # 清理
    config_file.unlink()
    print(f"\n测试完成，已清理 {config_file}")
