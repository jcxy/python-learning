# 数据爬虫项目

## 项目目标

综合运用阶段2所学知识，开发一个异步数据爬虫和数据分析工具。

## 学习要点

- **异步编程**: 使用aiohttp进行并发请求
- **数据处理**: 使用pandas清洗和分析数据
- **类型注解**: 完整的类型提示
- **单元测试**: 使用pytest进行测试
- **标准库**: logging、pathlib、json等
- **项目结构**: 模块化代码组织

## 项目结构

```
data-scraper/
├── README.md
├── requirements.txt      # 依赖列表
├── config.py             # 配置管理
├── models.py             # 数据模型
├── scraper.py            # 异步爬虫
├── storage.py            # 数据存储
├── analyzer.py           # 数据分析
├── main.py               # 主程序入口
└── tests/                # 测试
    ├── __init__.py
    ├── test_scraper.py
    ├── test_storage.py
    └── test_analyzer.py
```

## 功能需求

### 1. 异步爬虫

实现一个支持并发请求的异步爬虫：

- 支持自定义请求头
- 支持代理设置
- 支持重试机制
- 支持限流（rate limiting）
- 异常处理和日志记录

### 2. 数据存储

实现数据持久化：

- 保存到JSON文件
- 保存到CSV文件（使用pandas）
- 支持增量更新
- 数据去重

### 3. 数据分析

使用pandas进行数据分析：

- 数据清洗
- 统计分析
- 数据可视化（可选）
- 生成分析报告

### 4. 配置管理

使用配置文件管理爬虫参数：

- 目标URL列表
- 并发数
- 超时设置
- 重试次数
- 输出目录

## 技术栈

| 需求 | 技术选型 |
|------|---------|
| 异步HTTP | aiohttp |
| 数据处理 | pandas, numpy |
| 测试 | pytest, pytest-asyncio |
| 日志 | logging (标准库) |
| 类型检查 | typing (标准库) |
| 路径操作 | pathlib (标准库) |

## 依赖安装

```bash
pip install aiohttp pandas numpy pytest pytest-asyncio
```

## 使用示例

```bash
# 运行爬虫
python main.py --config config.json

# 运行测试
pytest tests/ -v

# 分析已爬取的数据
python main.py --analyze data.json
```

## 验收标准

- [ ] 爬虫能正确处理异步请求
- [ ] 数据能正确保存到JSON/CSV
- [ ] 使用pandas进行数据清洗和分析
- [ ] 代码有完整的类型注解
- [ ] 单元测试覆盖率 > 80%
- [ ] 使用logging记录运行日志
- [ ] 代码符合PEP 8规范

## Java vs Python 对比

### 异步编程

```java
// Java (CompletableFuture)
CompletableFuture<HttpResponse> future =
    CompletableFuture.supplyAsync(() -> httpClient.send(request));
```

```python
# Python (async/await)
async def fetch():
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            return await response.text()
```

### 数据处理

```java
// Java (Stream API)
list.stream()
    .filter(item -> item.getPrice() > 100)
    .collect(Collectors.toList());
```

```python
# Python (pandas)
df[df['price'] > 100]
```

## 扩展功能

1. **分布式爬虫**: 使用Redis实现分布式任务队列
2. **反爬虫**: User-Agent轮换、代理池
3. **定时任务**: 使用apscheduler定时爬取
4. **数据可视化**: 使用matplotlib生成图表
5. **GUI界面**: 使用tkinter创建图形界面

## 学习资源

- [aiohttp文档](https://docs.aiohttp.org/)
- [pandas文档](https://pandas.pydata.org/docs/)
- [pytest文档](https://docs.pytest.org/)
