"""
数据模型模块
使用类型注解和dataclass定义数据结构
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, Dict, Any, List
from enum import Enum


class HttpMethod(Enum):
    """HTTP方法枚举"""
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"


@dataclass
class ScrapedData:
    """爬取的数据基类"""

    url: str
    status_code: int
    content: str
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    content_length: int = field(init=False)
    headers: Dict[str, str] = field(default_factory=dict)

    def __post_init__(self):
        """初始化后处理"""
        self.content_length = len(self.content)

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            'url': self.url,
            'status_code': self.status_code,
            'content': self.content,
            'timestamp': self.timestamp,
            'content_length': self.content_length,
            'headers': self.headers
        }


@dataclass
class ScrapedError:
    """爬取错误记录"""

    url: str
    error_type: str
    error_message: str
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    retry_count: int = 0

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            'url': self.url,
            'error_type': self.error_type,
            'error_message': self.error_message,
            'timestamp': self.timestamp,
            'retry_count': self.retry_count
        }


@dataclass
class ScrapedItem:
    """单个爬取项"""

    url: str
    method: HttpMethod = HttpMethod.GET
    headers: Dict[str, str] = field(default_factory=dict)
    params: Dict[str, Any] = field(default_factory=dict)
    data: Optional[Dict[str, Any]] = None
    proxy: Optional[str] = None
    timeout: int = 30


@dataclass
class ScrapedResult:
    """爬取结果"""

    success: bool
    url: str
    data: Optional[ScrapedData] = None
    error: Optional[ScrapedError] = None
    retry_count: int = 0
    duration: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        result = {
            'success': self.success,
            'url': self.url,
            'retry_count': self.retry_count,
            'duration': self.duration
        }

        if self.data:
            result['data'] = self.data.to_dict()

        if self.error:
            result['error'] = self.error.to_dict()

        return result


@dataclass
class Statistics:
    """统计信息"""

    total_urls: int = 0
    successful: int = 0
    failed: int = 0
    total_duration: float = 0.0
    total_size: int = 0
    start_time: Optional[str] = None
    end_time: Optional[str] = None

    @property
    def success_rate(self) -> float:
        """成功率"""
        if self.total_urls == 0:
            return 0.0
        return (self.successful / self.total_urls) * 100

    @property
    def average_duration(self) -> float:
        """平均耗时"""
        if self.total_urls == 0:
            return 0.0
        return self.total_duration / self.total_urls

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            'total_urls': self.total_urls,
            'successful': self.successful,
            'failed': self.failed,
            'success_rate': round(self.success_rate, 2),
            'total_duration': round(self.total_duration, 2),
            'average_duration': round(self.average_duration, 2),
            'total_size': self.total_size,
            'start_time': self.start_time,
            'end_time': self.end_time
        }


@dataclass
class AnalysisReport:
    """分析报告"""

    data_summary: Dict[str, Any]
    statistics: Dict[str, Any]
    correlations: Optional[Dict[str, float]] = None
    recommendations: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            'data_summary': self.data_summary,
            'statistics': self.statistics,
            'correlations': self.correlations,
            'recommendations': self.recommendations
        }


# 类型别名
ScrapedResults = List[ScrapedResult]
DataFrames = Dict[str, 'pd.DataFrame']  # 需要导入pandas


if __name__ == '__main__':
    """测试数据模型"""
    # 测试ScrapedData
    data = ScrapedData(
        url="https://example.com",
        status_code=200,
        content="Hello, World!"
    )
    print(f"ScrapedData: {data}")
    print(f"转换为字典: {data.to_dict()}")

    # 测试ScrapedError
    error = ScrapedError(
        url="https://example.com",
        error_type="ConnectionError",
        error_message="Connection timeout"
    )
    print(f"\nScrapedError: {error}")

    # 测试Statistics
    stats = Statistics(total_urls=10, successful=8, failed=2, total_duration=15.0)
    print(f"\n统计信息: {stats.to_dict()}")
    print(f"成功率: {stats.success_rate}%")
    print(f"平均耗时: {stats.average_duration:.2f}秒")
