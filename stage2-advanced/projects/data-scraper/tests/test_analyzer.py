"""
分析模块测试
"""

import pytest
import pandas as pd
import numpy as np
from unittest.mock import Mock

from analyzer import DataAnalyzer, generate_report
from models import ScrapedResult, ScrapedData
from config import AnalysisConfig


@pytest.fixture
def analysis_config():
    """创建分析配置"""
    return AnalysisConfig(
        remove_duplicates=True,
        fill_missing=True,
        fill_strategy="mean",
        compute_stats=True,
        compute_correlation=True
    )


@pytest.fixture
def analyzer(analysis_config):
    """创建分析器"""
    return DataAnalyzer(analysis_config)


@pytest.fixture
def sample_results():
    """创建示例结果数据"""
    return [
        Mock(
            url="https://example.com/1",
            success=True,
            duration=1.5,
            retry_count=0,
            data=Mock(
                status_code=200,
                content_length=1000,
                timestamp="2024-01-01T10:00:00"
            ),
            error=None
        ),
        Mock(
            url="https://example.com/2",
            success=True,
            duration=2.0,
            retry_count=1,
            data=Mock(
                status_code=200,
                content_length=1500,
                timestamp="2024-01-01T10:01:00"
            ),
            error=None
        ),
        Mock(
            url="https://example.com/3",
            success=False,
            duration=0.5,
            retry_count=0,
            data=None,
            error=Mock(
                error_type="ConnectionError"
            )
        )
    ]


class TestDataAnalyzer:
    """分析器测试类"""

    def test_results_to_dataframe(self, analyzer, sample_results):
        """测试结果转换为DataFrame"""
        df = analyzer.results_to_dataframe(sample_results)

        assert isinstance(df, pd.DataFrame)
        assert len(df) == 3
        assert 'url' in df.columns
        assert 'success' in df.columns
        assert 'duration' in df.columns

    def test_clean_data_duplicates(self, analyzer):
        """测试去重"""
        # 创建包含重复的数据
        df = pd.DataFrame({
            'url': ['https://example.com/1', 'https://example.com/1', 'https://example.com/2'],
            'success': [True, True, True],
            'duration': [1.0, 1.5, 2.0]
        })

        df_clean = analyzer.clean_data(df)

        assert len(df_clean) == 2  # 移除一个重复

    def test_clean_data_missing_values(self, analyzer):
        """测试处理缺失值"""
        df = pd.DataFrame({
            'url': ['https://example.com/1', 'https://example.com/2'],
            'duration': [1.0, np.nan],
            'success': [True, False]
        })

        df_clean = analyzer.clean_data(df)

        # 缺失值应该被填充
        assert df_clean['duration'].isna().sum() == 0

    def test_compute_statistics(self, analyzer, sample_results):
        """测试计算统计信息"""
        df = analyzer.results_to_dataframe(sample_results)
        stats = analyzer.compute_statistics(df)

        assert 'total_records' in stats
        assert stats['total_records'] == 3
        assert 'successful' in stats
        assert stats['successful'] == 2
        assert 'failed' in stats
        assert stats['failed'] == 1
        assert 'success_rate' in stats
        assert stats['success_rate'] > 0

    def test_compute_correlation(self, analyzer, sample_results):
        """测试计算相关性"""
        df = analyzer.results_to_dataframe(sample_results)
        correlations = analyzer.compute_correlation(df)

        # 返回字典
        assert isinstance(correlations, dict)

    def test_analyze(self, analyzer, sample_results):
        """测试完整分析"""
        report = analyzer.analyze(sample_results)

        assert 'data_summary' in report
        assert 'statistics' in report
        assert 'correlations' in report
        assert 'recommendations' in report

        # 验证数据摘要
        summary = report['data_summary']
        assert 'total_records' in summary
        assert summary['total_records'] == 3


class TestGenerateReport:
    """报告生成测试类"""

    def test_generate_report(self):
        """测试生成报告"""
        report = {
            'data_summary': {
                'total_records': 100,
                'columns': ['url', 'success', 'duration'],
                'memory_usage': 10240
            },
            'statistics': {
                'total_records': 100,
                'successful': 80,
                'failed': 20,
                'success_rate': 80.0,
                'duration_stats': {
                    'mean': 2.5,
                    'median': 2.0,
                    'std': 1.5,
                    'min': 0.5,
                    'max': 5.0
                }
            },
            'correlations': {
                'duration vs retry_count': 0.5
            },
            'recommendations': [
                "建议1",
                "建议2"
            ]
        }

        text = generate_report(report)

        assert "数据分析报告" in text
        assert "总记录数: 100" in text
        assert "成功: 80" in text
        assert "失败: 20" in text
        assert "建议1" in text

    def test_generate_report_empty(self):
        """测试生成空报告"""
        report = {
            'data_summary': {'total_records': 0},
            'statistics': {},
            'correlations': {},
            'recommendations': []
        }

        text = generate_report(report)

        assert "数据分析报告" in text
