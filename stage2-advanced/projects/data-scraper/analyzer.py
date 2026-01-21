"""
数据分析模块
使用pandas进行数据分析
"""

import logging
from typing import List, Dict, Any, Optional

import pandas as pd
import numpy as np

from .models import ScrapedResult
from .config import AnalysisConfig


class DataAnalyzer:
    """数据分析类"""

    def __init__(self, config: AnalysisConfig):
        self.config = config
        self.logger = logging.getLogger(__name__)

    def results_to_dataframe(self, results: List[ScrapedResult]) -> pd.DataFrame:
        """将结果转换为DataFrame"""
        data = []

        for result in results:
            row = {
                'url': result.url,
                'success': result.success,
                'duration': result.duration,
                'retry_count': result.retry_count
            }

            if result.data:
                row['status_code'] = result.data.status_code
                row['content_length'] = result.data.content_length
                row['timestamp'] = result.data.timestamp
            else:
                row['status_code'] = np.nan
                row['content_length'] = np.nan
                row['timestamp'] = None

            if result.error:
                row['error_type'] = result.error.error_type
            else:
                row['error_type'] = None

            data.append(row)

        df = pd.DataFrame(data)
        self.logger.info(f"转换为DataFrame: {len(df)} 行")
        return df

    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """清洗数据"""
        df_clean = df.copy()

        # 去重
        if self.config.remove_duplicates:
            before_count = len(df_clean)
            df_clean = df_clean.drop_duplicates(subset=['url'])
            after_count = len(df_clean)
            removed = before_count - after_count
            if removed > 0:
                self.logger.info(f"去重: 移除了 {removed} 条重复记录")

        # 处理缺失值
        if self.config.fill_missing:
            numeric_cols = df_clean.select_dtypes(include=[np.number]).columns

            for col in numeric_cols:
                if df_clean[col].isna().any():
                    if self.config.fill_strategy == 'mean':
                        df_clean[col].fillna(df_clean[col].mean(), inplace=True)
                    elif self.config.fill_strategy == 'median':
                        df_clean[col].fillna(df_clean[col].median(), inplace=True)
                    elif self.config.fill_strategy == 'mode':
                        df_clean[col].fillna(df_clean[col].mode()[0], inplace=True)
                    else:  # drop
                        df_clean.dropna(subset=[col], inplace=True)

        return df_clean

    def compute_statistics(self, df: pd.DataFrame) -> Dict[str, Any]:
        """计算统计信息"""
        stats = {}

        # 基本统计
        stats['total_records'] = len(df)
        stats['successful'] = df['success'].sum()
        stats['failed'] = (~df['success']).sum()
        stats['success_rate'] = (stats['successful'] / stats['total_records'] * 100) if stats['total_records'] > 0 else 0

        # 耗时统计
        if 'duration' in df.columns:
            stats['duration_stats'] = {
                'mean': df['duration'].mean(),
                'median': df['duration'].median(),
                'std': df['duration'].std(),
                'min': df['duration'].min(),
                'max': df['duration'].max()
            }

        # 内容长度统计
        if 'content_length' in df.columns:
            content_lengths = df[df['content_length'].notna()]['content_length']
            if len(content_lengths) > 0:
                stats['content_length_stats'] = {
                    'mean': content_lengths.mean(),
                    'median': content_lengths.median(),
                    'total': content_lengths.sum()
                }

        # 状态码分布
        if 'status_code' in df.columns:
            status_counts = df['status_code'].value_counts()
            stats['status_code_distribution'] = status_counts.to_dict()

        # 错误类型分布
        if 'error_type' in df.columns:
            error_counts = df[df['error_type'].notna()]['error_type'].value_counts()
            stats['error_type_distribution'] = error_counts.to_dict()

        self.logger.info("统计信息计算完成")
        return stats

    def compute_correlation(self, df: pd.DataFrame) -> Dict[str, float]:
        """计算相关性"""
        # 只选择数值列
        numeric_df = df.select_dtypes(include=[np.number])

        if len(numeric_df.columns) < 2:
            return {}

        # 计算相关性矩阵
        corr_matrix = numeric_df.corr()

        # 转换为字典格式
        correlations = {}
        for i in range(len(corr_matrix.columns)):
            for j in range(i + 1, len(corr_matrix.columns)):
                col1 = corr_matrix.columns[i]
                col2 = corr_matrix.columns[j]
                corr_value = corr_matrix.iloc[i, j]
                if not np.isnan(corr_value):
                    correlations[f"{col1} vs {col2}"] = corr_value

        self.logger.info(f"计算了 {len(correlations)} 对相关性")
        return correlations

    def analyze(self, results: List[ScrapedResult]) -> Dict[str, Any]:
        """执行完整分析"""
        self.logger.info("开始数据分析...")

        # 转换为DataFrame
        df = self.results_to_dataframe(results)

        # 清洗数据
        df_clean = self.clean_data(df)

        # 计算统计
        stats = {}
        if self.config.compute_stats:
            stats = self.compute_statistics(df_clean)

        # 计算相关性
        correlations = {}
        if self.config.compute_correlation:
            correlations = self.compute_correlation(df_clean)

        # 生成建议
        recommendations = self._generate_recommendations(stats, correlations)

        report = {
            'data_summary': {
                'total_records': len(df_clean),
                'columns': list(df_clean.columns),
                'memory_usage': df_clean.memory_usage(deep=True).sum()
            },
            'statistics': stats,
            'correlations': correlations,
            'recommendations': recommendations
        }

        self.logger.info("数据分析完成")
        return report

    def _generate_recommendations(
        self,
        stats: Dict[str, Any],
        correlations: Dict[str, float]
    ) -> List[str]:
        """生成建议"""
        recommendations = []

        # 成功率建议
        if 'success_rate' in stats:
            success_rate = stats['success_rate']
            if success_rate < 80:
                recommendations.append(
                    f"成功率较低 ({success_rate:.1f}%)，建议检查目标URL和重试配置"
                )
            elif success_rate > 95:
                recommendations.append(
                    f"成功率很高 ({success_rate:.1f}%)，可以考虑增加并发数提升效率"
                )

        # 耗时建议
        if 'duration_stats' in stats:
            mean_duration = stats['duration_stats']['mean']
            if mean_duration > 5:
                recommendations.append(
                    f"平均耗时较长 ({mean_duration:.2f}秒)，建议优化超时设置或检查网络"
                )

        # 重试建议
        if stats.get('successful', 0) > 0:
            retry_df = pd.DataFrame(stats.get('retry_count_distribution', {}))
            if not retry_df.empty and retry_df.iloc[:, 0].max() > 2:
                recommendations.append(
                    "部分URL需要多次重试才能成功，建议检查目标服务器稳定性"
                )

        return recommendations


def generate_report(report: Dict[str, Any], output_file: str = "analysis_report.txt") -> str:
    """生成文本报告"""
    lines = []

    lines.append("=" * 60)
    lines.append("数据分析报告")
    lines.append("=" * 60)

    # 数据摘要
    summary = report.get('data_summary', {})
    lines.append("\n【数据摘要】")
    lines.append(f"总记录数: {summary.get('total_records', 0)}")
    lines.append(f"列数: {len(summary.get('columns', []))}")
    lines.append(f"内存占用: {summary.get('memory_usage', 0) / 1024:.2f} KB")

    # 统计信息
    stats = report.get('statistics', {})
    if stats:
        lines.append("\n【统计信息】")
        lines.append(f"成功: {stats.get('successful', 0)}")
        lines.append(f"失败: {stats.get('failed', 0)}")
        lines.append(f"成功率: {stats.get('success_rate', 0):.2f}%")

        if 'duration_stats' in stats:
            ds = stats['duration_stats']
            lines.append(f"\n耗时统计:")
            lines.append(f"  平均: {ds['mean']:.2f}秒")
            lines.append(f"  中位数: {ds['median']:.2f}秒")
            lines.append(f"  标准差: {ds['std']:.2f}秒")
            lines.append(f"  最小: {ds['min']:.2f}秒")
            lines.append(f"  最大: {ds['max']:.2f}秒")

    # 相关性
    correlations = report.get('correlations', {})
    if correlations:
        lines.append("\n【相关性分析】")
        for pair, corr in correlations.items():
            lines.append(f"  {pair}: {corr:.3f}")

    # 建议
    recommendations = report.get('recommendations', [])
    if recommendations:
        lines.append("\n【优化建议】")
        for i, rec in enumerate(recommendations, 1):
            lines.append(f"{i}. {rec}")

    lines.append("\n" + "=" * 60)

    return "\n".join(lines)


if __name__ == '__main__':
    """测试分析"""
    from .config import AnalysisConfig

    # 创建测试数据
    test_results = [
        type('obj', (object,), {
            'url': 'https://example.com/1',
            'success': True,
            'duration': 1.5,
            'retry_count': 0,
            'data': type('obj', (object,), {
                'status_code': 200,
                'content_length': 1000
            })(),
            'error': None
        })(),
        type('obj', (object,), {
            'url': 'https://example.com/2',
            'success': True,
            'duration': 2.0,
            'retry_count': 1,
            'data': type('obj', (object,), {
                'status_code': 200,
                'content_length': 1500
            })(),
            'error': None
        })(),
    ]

    # 测试分析
    config = AnalysisConfig(
        remove_duplicates=True,
        fill_missing=True,
        compute_stats=True,
        compute_correlation=True
    )

    analyzer = DataAnalyzer(config)
    report = analyzer.analyze(test_results)

    # 生成报告
    text_report = generate_report(report)
    print(text_report)
