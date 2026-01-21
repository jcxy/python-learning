import asyncio
from socket import timeout
from turtle import delay
from unittest import result


async def hello_word():
    print("Hello World!")
    await asyncio.sleep(1)
    print("Asyncio sleep 1 second")
async def main_basic():
    await hello_word()

# ===== 2. 并发执行多个异步任务 =====
async def fetch_data(task_id: int,  delay: float) -> str:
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
import aiohttp
async def fetch_url(session: aiohttp.ClienSession, url: str) -> str:
    try:
        async with session.get(url,timeout = 5) as response:
            return await response.text()
    except Exception as e:
        return f"Error fetching {url}: {e}"

async def main_http():
    """异步HTTP请求示例"""
    urls = [
        "https://www.baidu.com",
        "https://www.sina.com.cn",
        "https://www.taobao.com"
    ]

    async with aiohttp.ClientSession() as session:
        tasks = [fetch_url(session, url) for url in urls]
        results = await asyncio.gather(*tasks)
        for url, result in zip(urls, results):
            print(f"{url}: {len(result)} bytes")
# ===== 4. 异步上下文管理器 =====
class AsyncResource:
    async def __aenter__(self):
        print("Entering async context")
        await asyncio.sleep(1)
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print("Exiting async context")
        await asyncio.sleep(1)
    
    async def do_work(self):
        print("Doing work in async context")
        await asyncio.sleep(1)

if __name__ == "__main__":
    print("=== 异步编程示例 ===")
    
    # 运行示例
    print("\n1. 基本异步函数:")
    asyncio.run(main_basic())
    
    print("\n2. 并发执行:")
    asyncio.run(main_concurrent())
    
    # print("\n3. 异步上下文管理器:")
    # asyncio.run(main_context())
    
    # print("\n4. 异步生成器:")
    # asyncio.run(main_generator())
    
    # print("\n5. 性能对比:")
    # asyncio.run(compare_performance())
    
    # 需要安装aiohttp才能运行HTTP示例
    print("\n3. 异步HTTP请求:")
    asyncio.run(main_http())