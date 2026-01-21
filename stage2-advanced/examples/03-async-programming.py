"""
Python异步编程示例
展示async/await的使用

注意：需要安装aiohttp库才能运行HTTP请求示例
pip install aiohttp
"""

import asyncio
import time
from typing import List


# ===== 1. 基本异步函数 =====
async def hello_world():
    """简单的异步函数"""
    print("Hello")
    await asyncio.sleep(1)  # 模拟异步操作
    print("World")


async def main_basic():
    """运行基本异步函数"""
    await hello_world()


# ===== 2. 并发执行多个异步任务 =====
async def fetch_data(task_id: int, delay: float) -> str:
    """模拟获取数据"""
    print(f"Task {task_id} started")
    await asyncio.sleep(delay)
    print(f"Task {task_id} completed")
    return f"Data from task {task_id}"


async def main_concurrent():
    """并发执行多个任务"""
    # 方式1: asyncio.gather
    results = await asyncio.gather(
        fetch_data(1, 2),
        fetch_data(2, 1),
        fetch_data(3, 3)
    )
    print(f"Results: {results}")
    
    # 方式2: asyncio.create_task
    tasks = [
        asyncio.create_task(fetch_data(i, i))
        for i in range(1, 4)
    ]
    results = await asyncio.gather(*tasks)
    print(f"Results: {results}")


# ===== 3. 异步HTTP请求（需要安装aiohttp） =====
# 取消注释以下代码需要先安装aiohttp: pip install aiohttp
"""
import aiohttp

async def fetch_url(session: aiohttp.ClientSession, url: str) -> str:
    \"\"\"异步获取URL内容\"\"\"
    try:
        async with session.get(url, timeout=5) as response:
            return await response.text()
    except Exception as e:
        return f"Error: {e}"


async def main_http():
    \"\"\"并发获取多个URL\"\"\"
    urls = [
        "https://httpbin.org/delay/1",
        "https://httpbin.org/delay/2",
        "https://httpbin.org/delay/1"
    ]
    
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_url(session, url) for url in urls]
        results = await asyncio.gather(*tasks)
        for url, result in zip(urls, results):
            print(f"{url}: {len(result)} bytes")
"""


# ===== 4. 异步上下文管理器 =====
class AsyncResource:
    """异步上下文管理器示例"""
    
    async def __aenter__(self):
        print("Acquiring resource...")
        await asyncio.sleep(0.1)
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print("Releasing resource...")
        await asyncio.sleep(0.1)
    
    async def do_work(self):
        print("Doing work...")
        await asyncio.sleep(1)


async def main_context():
    """使用异步上下文管理器"""
    async with AsyncResource() as resource:
        await resource.do_work()


# ===== 5. 异步生成器 =====
async def async_counter(n: int):
    """异步生成器"""
    for i in range(n):
        await asyncio.sleep(0.5)
        yield i


async def main_generator():
    """使用异步生成器"""
    async for value in async_counter(5):
        print(f"Counter: {value}")


# ===== 6. 性能对比：同步 vs 异步 =====
async def async_task(delay: float) -> float:
    """异步任务"""
    await asyncio.sleep(delay)
    return delay


def sync_task(delay: float) -> float:
    """同步任务"""
    time.sleep(delay)
    return delay


async def compare_performance():
    """对比同步和异步的性能"""
    delays: List[float] = [1, 1, 1, 1, 1]
    
    # 异步执行
    start = time.time()
    results = await asyncio.gather(*[async_task(d) for d in delays])
    async_time = time.time() - start
    print(f"Async time: {async_time:.2f} seconds")
    print(f"Results: {results}")
    
    # 同步执行（在事件循环外）
    start = time.time()
    results_sync = [sync_task(d) for d in delays]
    sync_time = time.time() - start
    print(f"Sync time: {sync_time:.2f} seconds")
    print(f"Results: {results_sync}")
    if async_time > 0:
        print(f"Speedup: {sync_time/async_time:.2f}x")


if __name__ == "__main__":
    print("=== 异步编程示例 ===")
    
    # 运行示例
    print("\n1. 基本异步函数:")
    asyncio.run(main_basic())
    
    print("\n2. 并发执行:")
    asyncio.run(main_concurrent())
    
    print("\n3. 异步上下文管理器:")
    asyncio.run(main_context())
    
    print("\n4. 异步生成器:")
    asyncio.run(main_generator())
    
    print("\n5. 性能对比:")
    asyncio.run(compare_performance())
    
    # 需要安装aiohttp才能运行HTTP示例
    # print("\n3. 异步HTTP请求:")
    # asyncio.run(main_http())
