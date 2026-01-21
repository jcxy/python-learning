"""
异步爬虫模块
使用aiohttp实现并发爬取
"""

import asyncio
import logging
import time
from typing import List, Optional, Dict, Any, Set
from datetime import datetime

import aiohttp

from .models import (
    ScrapedItem, ScrapedResult, ScrapedData, ScrapedError,
    Statistics, HttpMethod
)
from .config import ScraperConfig


class AsyncScraper:
    """异步爬虫类"""

    def __init__(self, config: ScraperConfig):
        self.config = config
        self.results: List[ScrapedResult] = []
        self.statistics = Statistics()
        self._session: Optional[aiohttp.ClientSession] = None
        self._semaphore: Optional[asyncio.Semaphore] = None
        self.logger = logging.getLogger(__name__)

    async def __aenter__(self):
        """异步上下文管理器入口"""
        await self.start()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """异步上下文管理器出口"""
        await self.close()

    async def start(self):
        """启动爬虫"""
        # 创建信号量限制并发数
        self._semaphore = asyncio.Semaphore(self.config.max_concurrent)

        # 创建会话
        timeout = aiohttp.ClientTimeout(total=self.config.request_timeout)
        connector = aiohttp.TCPConnector(limit=self.config.max_concurrent)

        self._session = aiohttp.ClientSession(
            timeout=timeout,
            connector=connector,
            headers=self.config.headers
        )

        self.statistics.start_time = datetime.now().isoformat()
        self.logger.info(f"爬虫已启动，最大并发数: {self.config.max_concurrent}")

    async def close(self):
        """关闭爬虫"""
        if self._session:
            await self._session.close()
        self.statistics.end_time = datetime.now().isoformat()
        self.logger.info("爬虫已关闭")

    async def fetch_single(self, item: ScrapedItem) -> ScrapedResult:
        """爬取单个URL"""
        start_time = time.time()
        retry_count = 0

        for attempt in range(self.config.max_retries + 1):
            try:
                async with self._semaphore:  # 限制并发
                    async with self._session.request(
                        method=item.method.value,
                        url=item.url,
                        params=item.params,
                        json=item.data,
                        proxy=item.proxy
                    ) as response:
                        content = await response.text()
                        duration = time.time() - start_time

                        # 成功响应
                        if response.status == 200:
                            data = ScrapedData(
                                url=item.url,
                                status_code=response.status,
                                content=content,
                                headers=dict(response.headers)
                            )
                            self.statistics.successful += 1
                            self.statistics.total_size += data.content_length

                            result = ScrapedResult(
                                success=True,
                                url=item.url,
                                data=data,
                                retry_count=retry_count,
                                duration=duration
                            )
                            self.logger.info(f"成功: {item.url} ({response.status})")
                            return result

                        # 非200状态码
                        else:
                            raise aiohttp.ClientResponseError(
                                request_info=response.request_info,
                                history=response.history,
                                status=response.status
                            )

            except asyncio.TimeoutError as e:
                retry_count = attempt + 1
                self.logger.warning(
                    f"超时 ({retry_count}/{self.config.max_retries}): {item.url}"
                )

            except aiohttp.ClientError as e:
                retry_count = attempt + 1
                self.logger.warning(
                    f"请求失败 ({retry_count}/{self.config.max_retries}): {item.url} - {e}"
                )

            except Exception as e:
                self.logger.error(f"未知错误: {item.url} - {e}")
                break

        # 所有重试都失败
        duration = time.time() - start_time
        error = ScrapedError(
            url=item.url,
            error_type="RequestFailed",
            error_message=f"Failed after {retry_count} retries",
            retry_count=retry_count
        )
        self.statistics.failed += 1

        return ScrapedResult(
            success=False,
            url=item.url,
            error=error,
            retry_count=retry_count,
            duration=duration
        )

    async def fetch_multiple(self, items: List[ScrapedItem]) -> List[ScrapedResult]:
        """并发爬取多个URL"""
        self.statistics.total_urls = len(items)
        self.logger.info(f"开始爬取 {len(items)} 个URL")

        # 创建任务列表
        tasks = [self.fetch_single(item) for item in items]

        # 并发执行
        results = await asyncio.gather(*tasks)
        self.results = results

        # 统计总耗时
        self.statistics.total_duration = sum(r.duration for r in results)

        self.logger.info(
            f"爬取完成: 成功 {self.statistics.successful}, "
            f"失败 {self.statistics.failed}"
        )

        return results

    async def fetch_from_urls(self, urls: List[str]) -> List[ScrapedResult]:
        """从URL列表创建爬取项并爬取"""
        items = [
            ScrapedItem(url=url, method=HttpMethod.GET)
            for url in urls
        ]
        return await self.fetch_multiple(items)

    def get_successful_results(self) -> List[ScrapedResult]:
        """获取成功的结果"""
        return [r for r in self.results if r.success]

    def get_failed_results(self) -> List[ScrapedResult]:
        """获取失败的结果"""
        return [r for r in self.results if not r.success]

    def get_statistics(self) -> Statistics:
        """获取统计信息"""
        return self.statistics


async def run_scraper(config: ScraperConfig) -> List[ScrapedResult]:
    """运行爬虫的便捷函数"""
    async with AsyncScraper(config) as scraper:
        results = await scraper.fetch_from_urls(config.urls)
        return results


if __name__ == '__main__':
    """测试爬虫"""
    import sys
    from pathlib import Path

    # 添加项目根目录到路径
    sys.path.insert(0, str(Path(__file__).parent.parent))

    from config import ConfigManager, setup_logging

    # 创建测试配置
    config = ScraperConfig(
        urls=[
            "https://httpbin.org/json",
            "https://httpbin.org/uuid",
            "https://httpbin.org/delay/1"
        ],
        max_concurrent=3,
        max_retries=2,
        request_timeout=10
    )

    # 设置日志
    setup_logging(config)

    # 运行爬虫
    async def main():
        results = await run_scraper(config)

        print("\n" + "=" * 50)
        print("爬取结果:")
        print("=" * 50)
        for result in results:
            print(f"{result.url}: {'成功' if result.success else '失败'}")

        print("\n统计信息:")
        stats = Statistics(
            total_urls=len(results),
            successful=len([r for r in results if r.success]),
            failed=len([r for r in results if not r.success]),
            total_duration=sum(r.duration for r in results)
        )
        print(f"成功率: {stats.success_rate:.1f}%")
        print(f"平均耗时: {stats.average_duration:.2f}秒")

    # 运行
    asyncio.run(main())
