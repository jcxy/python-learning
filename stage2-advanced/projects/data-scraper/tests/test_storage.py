"""
存储模块测试
"""

import pytest
import json
from pathlib import Path
from pandas import DataFrame

from storage import DataStorage, DataManager
from models import ScrapedResult, ScrapedData, ScrapedError, Statistics


@pytest.fixture
def storage(tmp_path):
    """创建临时存储实例"""
    return DataStorage(output_dir=str(tmp_path))


@pytest.fixture
def sample_results():
    """创建示例结果"""
    return [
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
            error=ScrapedError(
                url="https://example.com/3",
                error_type="ConnectionError",
                error_message="Timeout"
            ),
            duration=0.5
        )
    ]


@pytest.fixture
def sample_statistics():
    """创建示例统计"""
    return Statistics(
        total_urls=3,
        successful=2,
        failed=1,
        total_duration=4.0
    )


class TestDataStorage:
    """存储测试类"""

    def test_save_to_json(self, storage, sample_results):
        """测试保存到JSON"""
        filepath = storage.save_to_json(sample_results, "test.json")

        assert filepath.exists()
        assert filepath.name == "test.json"

        # 验证内容
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        assert len(data) == 3
        assert data[0]['success'] is True
        assert data[2]['success'] is False

    def test_load_from_json(self, storage, sample_results):
        """测试从JSON加载"""
        # 先保存
        storage.save_to_json(sample_results, "test.json")

        # 再加载
        loaded_data = storage.load_from_json("test.json")

        assert len(loaded_data) == 3
        assert loaded_data[0]['url'] == "https://example.com/1"

    def test_save_to_csv(self, storage, sample_results):
        """测试保存到CSV"""
        filepath = storage.save_to_csv(sample_results, "test.csv")

        assert filepath.exists()

        # 使用pandas验证
        df = storage.load_from_csv("test.csv")
        assert len(df) == 3
        assert 'url' in df.columns
        assert 'success' in df.columns

    def test_save_statistics(self, storage, sample_statistics):
        """测试保存统计信息"""
        filepath = storage.save_statistics(sample_statistics, "stats.json")

        assert filepath.exists()

        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        assert data['total_urls'] == 3
        assert data['successful'] == 2
        assert data['failed'] == 1
        assert 'success_rate' in data

    def test_export_content(self, storage, sample_results):
        """测试导出内容"""
        filepath = storage.export_successful_content(sample_results, "content.txt")

        assert filepath.exists()

        content = filepath.read_text(encoding='utf-8')
        assert "https://example.com/1" in content
        assert "Content 1" in content


class TestDataManager:
    """数据管理器测试类"""

    @pytest.fixture
    def manager(self, tmp_path):
        """创建数据管理器"""
        return DataManager(output_dir=str(tmp_path))

    def test_save_results(self, manager, sample_results, sample_statistics):
        """测试保存结果"""
        saved_files = manager.save_results(
            sample_results,
            sample_statistics,
            format="json"
        )

        assert len(saved_files) == 3  # json, stats, content

    def test_deduplicate_results(self, manager):
        """测试去重"""
        results = [
            ScrapedResult(
                success=True,
                url="https://example.com/1",
                data=ScrapedData(
                    url="https://example.com/1",
                    status_code=200,
                    content="Content"
                ),
                duration=1.0
            ),
            ScrapedResult(
                success=True,
                url="https://example.com/1",  # 重复URL
                data=ScrapedData(
                    url="https://example.com/1",
                    status_code=200,
                    content="Content"
                ),
                duration=1.5
            ),
            ScrapedResult(
                success=True,
                url="https://example.com/2",
                data=ScrapedData(
                    url="https://example.com/2",
                    status_code=200,
                    content="Content"
                ),
                duration=2.0
            )
        ]

        unique_results = manager.deduplicate_results(results)

        assert len(unique_results) == 2
        urls = [r.url for r in unique_results]
        assert len(urls) == len(set(urls))  # 无重复
