"""
数据存储模块
使用pandas进行数据存储和管理
"""

import json
import logging
from pathlib import Path
from typing import List, Optional, Union

import pandas as pd

from .models import ScrapedResult, ScrapedData, Statistics


class DataStorage:
    """数据存储类"""

    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.logger = logging.getLogger(__name__)

    def save_to_json(
        self,
        results: List[ScrapedResult],
        filename: str = "scraped_data.json"
    ) -> Path:
        """保存数据到JSON文件"""
        filepath = self.output_dir / filename

        # 转换为字典列表
        data = [result.to_dict() for result in results]

        # 保存
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        self.logger.info(f"数据已保存到 {filepath}")
        return filepath

    def save_to_csv(
        self,
        results: List[ScrapedResult],
        filename: str = "scraped_data.csv"
    ) -> Path:
        """保存数据到CSV文件"""
        filepath = self.output_dir / filename

        # 提取数据并创建DataFrame
        data = []
        for result in results:
            row = {
                'url': result.url,
                'success': result.success,
                'retry_count': result.retry_count,
                'duration': result.duration
            }

            if result.data:
                row['status_code'] = result.data.status_code
                row['content_length'] = result.data.content_length
                row['timestamp'] = result.data.timestamp
            else:
                row['status_code'] = None
                row['content_length'] = None
                row['timestamp'] = None

            if result.error:
                row['error_type'] = result.error.error_type
                row['error_message'] = result.error.error_message
            else:
                row['error_type'] = None
                row['error_message'] = None

            data.append(row)

        df = pd.DataFrame(data)
        df.to_csv(filepath, index=False, encoding='utf-8')

        self.logger.info(f"数据已保存到 {filepath}")
        return filepath

    def save_statistics(
        self,
        statistics: Statistics,
        filename: str = "statistics.json"
    ) -> Path:
        """保存统计信息"""
        filepath = self.output_dir / filename

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(statistics.to_dict(), f, indent=2, ensure_ascii=False)

        self.logger.info(f"统计信息已保存到 {filepath}")
        return filepath

    def load_from_json(self, filename: str) -> List[dict]:
        """从JSON文件加载数据"""
        filepath = self.output_dir / filename

        if not filepath.exists():
            self.logger.warning(f"文件不存在: {filepath}")
            return []

        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        self.logger.info(f"从 {filepath} 加载了 {len(data)} 条记录")
        return data

    def load_from_csv(self, filename: str) -> pd.DataFrame:
        """从CSV文件加载数据"""
        filepath = self.output_dir / filename

        if not filepath.exists():
            self.logger.warning(f"文件不存在: {filepath}")
            return pd.DataFrame()

        df = pd.read_csv(filepath, encoding='utf-8')
        self.logger.info(f"从 {filepath} 加载了 {len(df)} 条记录")

        return df

    def export_successful_content(
        self,
        results: List[ScrapedResult],
        filename: str = "content.txt"
    ) -> Path:
        """导出成功爬取的内容"""
        filepath = self.output_dir / filename

        with open(filepath, 'w', encoding='utf-8') as f:
            for result in results:
                if result.data and result.data.content:
                    f.write(f"URL: {result.url}\n")
                    f.write(f"{'=' * 50}\n")
                    f.write(f"{result.data.content}\n")
                    f.write(f"{'=' * 50}\n\n")

        self.logger.info(f"内容已导出到 {filepath}")
        return filepath


class DataManager:
    """数据管理类：整合存储和分析"""

    def __init__(self, output_dir: str = "output"):
        self.storage = DataStorage(output_dir)
        self.logger = logging.getLogger(__name__)

    def save_results(
        self,
        results: List[ScrapedResult],
        statistics: Statistics,
        format: str = "json"
    ) -> List[Path]:
        """保存结果和统计信息"""
        saved_files = []

        # 保存数据
        if format in ("json", "both"):
            json_file = self.storage.save_to_json(results)
            saved_files.append(json_file)

        if format in ("csv", "both"):
            csv_file = self.storage.save_to_csv(results)
            saved_files.append(csv_file)

        # 保存统计
        stats_file = self.storage.save_statistics(statistics)
        saved_files.append(stats_file)

        # 导出内容
        content_file = self.storage.export_successful_content(results)
        saved_files.append(content_file)

        self.logger.info(f"共保存 {len(saved_files)} 个文件")
        return saved_files

    def merge_results(
        self,
        result_files: List[Path],
        output_file: str = "merged_results.json"
    ) -> Path:
        """合并多个结果文件"""
        all_results = []

        for filepath in result_files:
            if filepath.suffix == '.json':
                data = self.storage.load_from_json(filepath.name)
                all_results.extend(data)

        # 保存合并结果
        output_path = self.storage.output_dir / output_file
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(all_results, f, indent=2, ensure_ascii=False)

        self.logger.info(f"合并了 {len(all_results)} 条结果到 {output_path}")
        return output_path

    def deduplicate_results(
        self,
        results: List[ScrapedResult]
    ) -> List[ScrapedResult]:
        """去重结果（基于URL）"""
        seen_urls: set = set()
        unique_results = []

        for result in results:
            if result.url not in seen_urls:
                seen_urls.add(result.url)
                unique_results.append(result)

        removed_count = len(results) - len(unique_results)
        if removed_count > 0:
            self.logger.info(f"去重: 移除了 {removed_count} 条重复记录")

        return unique_results


if __name__ == '__main__':
    """测试存储"""
    from .models import ScrapedData, ScrapedResult, Statistics
    from datetime import datetime

    # 创建测试数据
    results = [
        ScrapedResult(
            success=True,
            url="https://example.com/1",
            data=ScrapedData(
                url="https://example.com/1",
                status_code=200,
                content="Content 1"
            ),
            duration=1.5
        ),
        ScrapedResult(
            success=True,
            url="https://example.com/2",
            data=ScrapedData(
                url="https://example.com/2",
                status_code=200,
                content="Content 2"
            ),
            duration=2.0
        ),
        ScrapedResult(
            success=False,
            url="https://example.com/3",
            error=type('obj', (object,), {'error_type': 'Error', 'error_message': 'Failed'})(),
            duration=0.5
        )
    ]

    stats = Statistics(
        total_urls=3,
        successful=2,
        failed=1,
        total_duration=4.0
    )

    # 测试存储
    manager = DataManager(output_dir="test_output")
    manager.save_results(results, stats, format="both")

    print("存储测试完成！")
