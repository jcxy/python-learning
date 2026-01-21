"""
爬虫模块测试
"""

import pytest
import asyncio
from unittest.mock import Mock, AsyncMock, patch

from scraper import AsyncScraper
from models import ScrapedItem, ScrapedResult, HttpMethod
from config import ScraperConfig


@pytest.fixture
def scraper_config():
    """创建爬虫配置"""
    return ScraperConfig(
        urls=["https://httpbin.org/json"],
        max_concurrent=2,
        max_retries=2,
        request_timeout=10
    )


@pytest.fixture
def scraper(scraper_config):
    """创建爬虫实例"""
    return AsyncScraper(scraper_config)


@pytest.mark.asyncio
class TestAsyncScraper:
    """爬虫测试类"""

    async def test_start_close(self, scraper):
        """测试启动和关闭"""
        await scraper.start()
        assert scraper._session is not None
        assert scraper._semaphore is not None

        await scraper.close()
        # 会话应该被关闭

    async def test_fetch_single_success(self, scraper):
        """测试成功获取单个URL"""
        await scraper.start()

        item = ScrapedItem(
            url="https://httpbin.org/json",
            method=HttpMethod.GET
        )

        result = await scraper.fetch_single(item)

        assert result.success is True
        assert result.url == "https://httpbin.org/json"
        assert result.data is not None
        assert result.data.status_code == 200

        await scraper.close()

    async def test_fetch_single_with_mock(self, scraper):
        """测试使用mock的fetch_single"""
        await scraper.start()

        # 模拟成功的响应
        mock_response = Mock()
        mock_response.status = 200
        mock_response.text = AsyncMock(return_value="Test content")
        mock_response.headers = {}

        mock_response.__aenter__ = AsyncMock(return_value=mock_response)
        mock_response.__aexit__ = AsyncMock()

        # 模拟session.get
        async def mock_get(*args, **kwargs):
            return mock_response

        scraper._session.get = mock_get

        item = ScrapedItem(url="https://example.com", method=HttpMethod.GET)
        result = await scraper.fetch_single(item)

        assert result.success is True
        assert result.data.content == "Test content"

        await scraper.close()

    async def test_fetch_single_failure(self, scraper):
        """测试获取失败"""
        await scraper.start()

        item = ScrapedItem(
            url="https://invalid-url-that-does-not-exist-12345.com",
            method=HttpMethod.GET
        )

        result = await scraper.fetch_single(item)

        assert result.success is False
        assert result.error is not None

        await scraper.close()

    async def test_fetch_multiple(self, scraper):
        """测试获取多个URL"""
        scraper.config.urls = [
            "https://httpbin.org/json",
            "https://httpbin.org/uuid"
        ]

        results = await scraper.fetch_from_urls(scraper.config.urls)

        assert len(results) == 2
        # 至少有一个成功（网络可能不稳定）
        successful = [r for r in results if r.success]
        assert len(successful) >= 1

    @pytest.mark.parametrize("concurrent", [1, 2, 3])
    async def test_concurrent_limit(self, scraper_config, concurrent):
        """测试并发限制"""
        scraper_config.max_concurrent = concurrent

        # 创建多个URL
        scraper_config.urls = [
            f"https://httpbin.org/delay/1"
            for _ in range(concurrent * 2)
        ]

        scraper = AsyncScraper(scraper_config)
        results = await scraper.fetch_from_urls(scraper_config.urls)

        assert len(results) == concurrent * 2
        await scraper.close()


@pytest.mark.asyncio
async def test_statistics():
    """测试统计信息"""
    from models import Statistics

    stats = Statistics(
        total_urls=10,
        successful=8,
        failed=2,
        total_duration=15.0
    )

    assert stats.success_rate == 80.0
    assert stats.average_duration == 1.5


def test_scraped_item():
    """测试ScrapedItem模型"""
    item = ScrapedItem(
        url="https://example.com",
        method=HttpMethod.POST,
        params={"key": "value"},
        data={"field": "data"}
    )

    assert item.url == "https://example.com"
    assert item.method == HttpMethod.POST
    assert item.params == {"key": "value"}
    assert item.data == {"field": "data"}
