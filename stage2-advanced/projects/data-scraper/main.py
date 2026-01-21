"""
数据爬虫主程序
整合所有模块，提供命令行接口
"""

import argparse
import asyncio
import sys
from pathlib import Path

from config import ConfigManager, setup_logging, ScraperConfig
from scraper import AsyncScraper, run_scraper
from storage import DataManager
from analyzer import DataAnalyzer, generate_report


def parse_arguments():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(
        description="异步数据爬虫和数据分析工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python main.py --config config.json
  python main.py --urls https://example.com https://httpbin.org/json
  python main.py --config config.json --analyze
        """
    )

    parser.add_argument(
        '--config',
        type=str,
        help='配置文件路径 (JSON格式)'
    )

    parser.add_argument(
        '--urls',
        nargs='+',
        help='要爬取的URL列表'
    )

    parser.add_argument(
        '--output',
        type=str,
        default='output',
        help='输出目录 (默认: output)'
    )

    parser.add_argument(
        '--format',
        type=str,
        choices=['json', 'csv', 'both'],
        default='json',
        help='输出格式 (默认: json)'
    )

    parser.add_argument(
        '--concurrent',
        type=int,
        help='最大并发数'
    )

    parser.add_argument(
        '--timeout',
        type=int,
        help='请求超时时间（秒）'
    )

    parser.add_argument(
        '--analyze',
        action='store_true',
        help='分析已爬取的数据'
    )

    parser.add_argument(
        '--log-file',
        type=str,
        help='日志文件路径'
    )

    parser.add_argument(
        '--verbose',
        action='store_true',
        help='显示详细日志'
    )

    return parser.parse_args()


def load_config(args) -> ScraperConfig:
    """加载配置"""
    if args.config:
        # 从配置文件加载
        config_path = Path(args.config)
        if not config_path.exists():
            print(f"错误: 配置文件不存在: {args.config}")
            sys.exit(1)

        manager = ConfigManager(config_path)
        config = manager.get_scraper_config()

    else:
        # 使用默认配置
        config = ScraperConfig()

    # 命令行参数覆盖配置文件
    if args.urls:
        config.urls = args.urls

    if args.output:
        config.output_dir = args.output

    if args.format:
        config.output_format = args.format

    if args.concurrent:
        config.max_concurrent = args.concurrent

    if args.timeout:
        config.request_timeout = args.timeout

    if args.log_file:
        config.log_file = args.log_file

    if args.verbose:
        from config import LogLevel
        config.log_level = LogLevel.DEBUG

    # 验证配置
    if not config.urls:
        print("错误: 未指定URL列表（使用--urls或配置文件）")
        sys.exit(1)

    return config


async def run_scraper_and_save(config: ScraperConfig):
    """运行爬虫并保存结果"""
    # 创建爬虫
    async with AsyncScraper(config) as scraper:
        # 爬取数据
        results = await scraper.fetch_from_urls(config.urls)

        # 获取统计信息
        statistics = scraper.get_statistics()

        # 打印结果摘要
        print("\n" + "=" * 60)
        print("爬取结果摘要:")
        print("=" * 60)
        print(f"总URL数: {statistics.total_urls}")
        print(f"成功: {statistics.successful}")
        print(f"失败: {statistics.failed}")
        print(f"成功率: {statistics.success_rate:.1f}%")
        print(f"总耗时: {statistics.total_duration:.2f}秒")
        print(f"平均耗时: {statistics.average_duration:.2f}秒")

        # 保存结果
        print("\n保存结果...")
        manager = DataManager(config.output_dir)
        saved_files = manager.save_results(
            results,
            statistics,
            config.output_format
        )

        print(f"已保存 {len(saved_files)} 个文件:")
        for filepath in saved_files:
            print(f"  - {filepath}")

        # 分析数据
        if config.output_format in ('csv', 'both'):
            print("\n分析数据...")
            from analyzer import AnalysisConfig
            analyzer = DataAnalyzer(AnalysisConfig())
            report = analyzer.analyze(results)

            # 生成报告
            report_text = generate_report(report)
            report_file = Path(config.output_dir) / "analysis_report.txt"
            with open(report_file, 'w', encoding='utf-8') as f:
                f.write(report_text)

            print(f"\n分析报告已保存到: {report_file}")
            print("\n" + report_text)

        return results


def analyze_existing_data(output_dir: str):
    """分析已存在的数据"""
    import json
    from models import ScrapedResult, ScrapedData, ScrapedError

    output_path = Path(output_dir)
    json_file = output_path / "scraped_data.json"

    if not json_file.exists():
        print(f"错误: 未找到数据文件: {json_file}")
        sys.exit(1)

    # 加载数据
    with open(json_file, 'r', encoding='utf-8') as f:
        data_dicts = json.load(f)

    # 重构结果对象
    results = []
    for d in data_dicts:
        result = ScrapedResult(
            success=d['success'],
            url=d['url'],
            retry_count=d['retry_count'],
            duration=d['duration']
        )

        if d.get('data'):
            result.data = ScrapedData(**d['data'])

        if d.get('error'):
            result.error = ScrapedError(**d['error'])

        results.append(result)

    # 分析
    from analyzer import AnalysisConfig
    analyzer = DataAnalyzer(AnalysisConfig(
        compute_stats=True,
        compute_correlation=True
    ))

    report = analyzer.analyze(results)

    # 生成报告
    report_text = generate_report(report)
    print(report_text)

    # 保存报告
    report_file = output_path / "analysis_report.txt"
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(report_text)

    print(f"\n分析报告已保存到: {report_file}")


def main():
    """主函数"""
    args = parse_arguments()

    # 加载配置
    config = load_config(args)

    # 设置日志
    setup_logging(config)

    try:
        if args.analyze:
            # 分析模式
            analyze_existing_data(args.output)
        else:
            # 爬取模式
            asyncio.run(run_scraper_and_save(config))

    except KeyboardInterrupt:
        print("\n\n操作被用户中断")
        sys.exit(0)

    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
