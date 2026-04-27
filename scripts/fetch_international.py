#!/usr/bin/env python3
"""
国际金融新闻抓取脚本
International Financial News Fetcher

抓取以下免费数据源:
1. Reuters Finance RSS - 美股市场新闻
2. CNBC RSS - 商业新闻
3. Yahoo Finance API - 盘前/盘后数据
4. Seeking Alpha RSS - 个股分析
5. Bloomberg - 商业新闻
6. Federal Reserve - 美联储动态
"""

import feedparser
import requests
import json
from datetime import datetime, timedelta
from typing import List, Dict, Any
import time
import sys

class InternationalNewsFetcher:
    """国际金融新闻抓取器"""

    def __init__(self):
        # 更新的RSS源配置
        self.sources = {
            'cnbc': {
                'name': 'CNBC',
                'rss_url': 'https://www.cnbc.com/id/100003114/device/rss/rss.html',
                'type': 'rss'
            },
            'marketwatch': {
                'name': 'MarketWatch',
                'rss_url': 'https://www.marketwatch.com/rss/topstories',
                'type': 'rss'
            },
            'bloomberg': {
                'name': 'Bloomberg',
                'rss_url': 'https://www.bloomberg.com/feed',
                'type': 'rss'
            },
        }

        # RSS请求headers，避免被拦截
        self.rss_headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'application/rss+xml, application/xml, text/xml, */*',
        }

    def fetch_rss_feed(self, source_key: str, limit: int = 10) -> List[Dict[str, Any]]:
        """抓取RSS源，带headers"""
        if source_key not in self.sources:
            return []

        source = self.sources[source_key]
        if source['type'] != 'rss':
            return []

        try:
            # 使用requests获取RSS内容（带headers）
            response = requests.get(source['rss_url'], headers=self.rss_headers, timeout=10)
            response.raise_for_status()

            # 解析RSS
            feed = feedparser.parse(response.content)
            items = []

            for entry in feed.entries[:limit]:
                # 解析时间
                published_time = datetime.now()
                if hasattr(entry, 'published_parsed') and entry.published_parsed:
                    published_time = datetime(*entry.published_parsed[:6])
                elif hasattr(entry, 'updated_parsed') and entry.updated_parsed:
                    published_time = datetime(*entry.updated_parsed[:6])

                item = {
                    'source': source['name'],
                    'title': entry.get('title', ''),
                    'url': entry.get('link', ''),
                    'time': published_time.strftime('%H:%M'),
                    'content': '',
                    'tags': ['国际', '美股']
                }

                # 提取摘要
                if hasattr(entry, 'summary'):
                    item['content'] = entry.summary
                elif hasattr(entry, 'description'):
                    item['content'] = entry.description

                items.append(item)

            if items:
                print(f"✅ {source['name']}: 获取 {len(items)} 条", file=sys.stderr)
            return items

        except Exception as e:
            print(f"❌ {source['name']} 抓取失败: {e}", file=sys.stderr)
            return []

    def fetch_yahoo_pre_market(self, symbols: List[str] = None) -> List[Dict[str, Any]]:
        """
        抓取 Yahoo Finance 盘前/盘后数据
        yfinance 已安装
        """
        if symbols is None:
            symbols = ['SPY', 'QQQ', 'IWM', 'VIX']

        try:
            import yfinance as yf
        except ImportError:
            print("❌ yfinance 未安装，跳过 Yahoo Finance 数据", file=sys.stderr)
            print("   安装命令: pip3 install yfinance", file=sys.stderr)
            return []

        items = []

        for symbol in symbols:
            try:
                ticker = yf.Ticker(symbol)
                # 获取最近1天数据（包括盘前盘后）
                hist = ticker.history(period="2d", prepost=True)

                if not hist.empty:
                    latest = hist.iloc[-1]
                    prev = hist.iloc[-2] if len(hist) > 1 else latest

                    change = ((latest['Close'] - prev['Close']) / prev['Close']) * 100

                    item = {
                        'source': 'Yahoo Finance',
                        'title': f'{symbol} 盘前/盘后: {change:+.2f}%',
                        'url': f'https://finance.yahoo.com/quote/{symbol}',
                        'time': datetime.now().strftime('%H:%M'),
                        'content': f"""价格: ${latest['Close']:.2f}
涨跌: {change:+.2f}%
成交量: {int(latest['Volume'])}
开盘: ${latest['Open']:.2f}
最高: ${latest['High']:.2f}
最低: ${latest['Low']:.2f}""".strip(),
                        'tags': ['美股', '盘前', symbol]
                    }
                    items.append(item)

                time.sleep(0.5)  # 避免请求过快

            except Exception as e:
                print(f"❌ {symbol} 数据获取失败: {e}", file=sys.stderr)
                continue

        if items:
            print(f"✅ Yahoo Finance: 获取 {len(items)} 条", file=sys.stderr)
        return items

    def fetch_fed_news(self, limit: int = 5) -> List[Dict[str, Any]]:
        """抓取美联储新闻"""
        # 美联储官网 RSS
        fed_rss_url = "https://www.federalreserve.gov/feeds/press_all.xml"

        try:
            feed = feedparser.parse(fed_rss_url)
            items = []

            for entry in feed.entries[:limit]:
                published_time = datetime.now()
                if hasattr(entry, 'published_parsed') and entry.published_parsed:
                    published_time = datetime(*entry.published_parsed[:6])

                item = {
                    'source': 'Federal Reserve',
                    'title': entry.get('title', ''),
                    'url': entry.get('link', ''),
                    'time': published_time.strftime('%Y-%m-%d'),
                    'content': '',
                    'tags': ['美联储', '宏观']
                }

                if hasattr(entry, 'summary'):
                    item['content'] = entry.summary

                items.append(item)

            if items:
                print(f"✅ Federal Reserve: 获取 {len(items)} 条", file=sys.stderr)
            return items

        except Exception as e:
            print(f"❌ Federal Reserve 抓取失败: {e}", file=sys.stderr)
            return []

    def fetch_all(self, include_yahoo: bool = True, include_fed: bool = True) -> Dict[str, List[Dict]]:
        """
        抓取所有国际新闻源

        Args:
            include_yahoo: 是否包含 Yahoo Finance 盘前数据（已启用）
            include_fed: 是否包含美联储新闻

        Returns:
            按分类组织的新闻字典
        """
        print("\n🌐 开始抓取国际新闻源...", file=sys.stderr)
        print("=" * 50, file=sys.stderr)

        result = {
            'us_market': [],
            'pre_market': [],
            'options': [],
            'federal_reserve': []
        }

        # 1. 抓取 RSS 新闻源
        rss_sources = ['cnbc', 'marketwatch', 'bloomberg']
        for source in rss_sources:
            items = self.fetch_rss_feed(source, limit=5)
            result['us_market'].extend(items)
            time.sleep(1)  # 礼貌延迟

        # 2. 抓取 Yahoo Finance 盘前数据（已启用）
        if include_yahoo:
            pre_market_items = self.fetch_yahoo_pre_market()
            result['pre_market'].extend(pre_market_items)

        # 3. 抓取美联储新闻
        if include_fed:
            fed_items = self.fetch_fed_news()
            result['federal_reserve'].extend(fed_items)

        print("=" * 50, file=sys.stderr)
        total = sum(len(items) for items in result.values())
        print(f"✅ 国际新闻抓取完成，总计 {total} 条\n", file=sys.stderr)

        return result


def main():
    """主函数 - 测试和示例"""
    fetcher = InternationalNewsFetcher()

    # 抓取所有源
    news_data = fetcher.fetch_all(include_yahoo=True, include_fed=True)

    # 保存到 JSON
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_file = f'/tmp/international_news_{timestamp}.json'

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(news_data, f, ensure_ascii=False, indent=2, default=str)

    print(f"📄 数据已保存到: {output_file}", file=sys.stderr)

    # 打印摘要
    print("\n📊 抓取摘要:", file=sys.stderr)
    print(f"  美股市场新闻: {len(news_data['us_market'])} 条", file=sys.stderr)
    print(f"  盘前数据: {len(news_data['pre_market'])} 条", file=sys.stderr)
    print(f"  期权异动: {len(news_data['options'])} 条", file=sys.stderr)
    print(f"  美联储动态: {len(news_data['federal_reserve'])} 条", file=sys.stderr)

    # 显示前几条新闻
    if news_data['us_market']:
        print("\n🔹 美股市场新闻预览:", file=sys.stderr)
        for item in news_data['us_market'][:3]:
            print(f"  [{item['time']}] {item['title'][:60]}...", file=sys.stderr)

    if news_data['pre_market']:
        print("\n🔹 盘前数据预览:", file=sys.stderr)
        for item in news_data['pre_market'][:3]:
            print(f"  {item['title']}", file=sys.stderr)


if __name__ == '__main__':
    main()
