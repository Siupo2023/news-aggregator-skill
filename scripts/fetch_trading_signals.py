#!/usr/bin/env python3
"""
专业交易信号抓取器
Trading Signals Fetcher

抓取对第二天开盘有指导意义的数据:
1. 期权异动（Unusual Options Activity）
2. 大宗交易（Block Trades）
3. VIX波动率指数
4. 热门期权链（Options Flow）
5. 看跌/看涨比率（Put/Call Ratio）
"""

import requests
import json
from datetime import datetime
from typing import List, Dict, Any
import sys

class TradingSignalsFetcher:
    """专业交易信号抓取器"""

    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        }

    def fetch_vix_index(self) -> Dict[str, Any]:
        """
        获取VIX波动率指数
        VIX > 30: 恐慌情绪，可能反弹
        VIX < 15: 市场平静，可能下跌
        """
        try:
            import yfinance as yf
            vix = yf.Ticker("^VIX")
            hist = vix.history(period="5d")

            if not hist.empty:
                latest = hist.iloc[-1]
                prev = hist.iloc[-2] if len(hist) > 1 else latest

                vix_value = latest['Close']
                vix_change = vix_value - prev['Close']
                vix_pct = (vix_change / prev['Close']) * 100

                # 解读VIX水平
                if vix_value > 30:
                    sentiment = "🔴 恐慌 - 可能反弹机会"
                elif vix_value > 20:
                    sentiment = "🟡 谨慎 - 波动加剧"
                elif vix_value < 12:
                    sentiment = "🟢 贪婪 - 注意回调风险"
                else:
                    sentiment = "⚪ 正常"

                return {
                    'source': 'CBOE VIX',
                    'title': f'VIX波动率: {vix_value:.2f} ({vix_change:+.2f}, {vix_pct:+.1f}%)',
                    'url': 'https://www.cboe.com/tradable_products/vix_index/',
                    'time': datetime.now().strftime('%H:%M'),
                    'content': f"""VIX波动率指数: {vix_value:.2f}
变化: {vix_change:+.2f} ({vix_pct:+.1f}%)
市场情绪: {sentiment}
解读:
- VIX > 30: 恐慌性抛售，关注反弹机会
- VIX 20-30: 波动上升，控制仓位
- VIX < 12: 自满风险，注意保护""".strip(),
                    'tags': ['VIX', '波动率', '情绪']
                }
        except Exception as e:
            print(f"❌ VIX数据获取失败: {e}", file=sys.stderr)
            return None

    def fetch_options_flow_yahoo(self, symbols: List[str] = None) -> List[Dict[str, Any]]:
        """
        从Yahoo Finance获取热门期权链数据
        关注看涨/看跌比率、最大持仓量
        """
        if symbols is None:
            symbols = ['SPY', 'QQQ', 'IWM']

        items = []

        try:
            import yfinance as yf
        except ImportError:
            print("❌ yfinance未安装", file=sys.stderr)
            return []

        for symbol in symbols:
            try:
                ticker = yf.Ticker(symbol)

                # 获取期权链（最近到期）
                expirations = ticker.options
                if not expirations:
                    continue

                # 获取最近的期权到期日
                opt = ticker.option_chain(expirations[0])

                # 分析看涨期权
                if hasattr(opt, 'calls') and len(opt.calls) > 0:
                    calls = opt.calls
                    # 找成交量最大的
                    top_call = calls.sort_values('volume', ascending=False).iloc[0]

                    if top_call['volume'] > 1000:  # 只关注活跃期权
                        oi_ratio = (top_call['volume'] / top_call['openInterest']) if top_call['openInterest'] > 0 else 0

                        item = {
                            'source': 'Yahoo Options',
                            'title': f'{symbol} 看涨期权异动: 行权价${top_call["strike"]:.0f}',
                            'url': f'https://finance.yahoo.com/quote/{symbol}/options',
                            'time': datetime.now().strftime('%H:%M'),
                            'content': f"""标的: {symbol}
行权价: ${top_call['strike']:.0f}
成交量: {int(top_call['volume']):,}
持仓量: {int(top_call['openInterest']):,}
OI比率: {oi_ratio:.2f}
隐含波动率: {top_call['impliedVolatility']:.1f}%
到期日: {expirations[0]}
信号: {'🔥 看涨热情高涨' if oi_ratio > 0.5 else '📊 正常水平'}""".strip(),
                            'tags': ['期权', '看涨', symbol]
                        }
                        items.append(item)

                # 分析看跌期权
                if hasattr(opt, 'puts') and len(opt.puts) > 0:
                    puts = opt.puts
                    top_put = puts.sort_values('volume', ascending=False).iloc[0]

                    if top_put['volume'] > 1000:
                        oi_ratio = (top_put['volume'] / top_put['openInterest']) if top_put['openInterest'] > 0 else 0

                        item = {
                            'source': 'Yahoo Options',
                            'title': f'{symbol} 看跌期权异动: 行权价${top_put["strike"]:.0f}',
                            'url': f'https://finance.yahoo.com/quote/{symbol}/options',
                            'time': datetime.now().strftime('%H:%M'),
                            'content': f"""标的: {symbol}
行权价: ${top_put['strike']:.0f}
成交量: {int(top_put['volume']):,}
持仓量: {int(top_put['openInterest']):,}
OI比率: {oi_ratio:.2f}
隐含波动率: {top_put['impliedVolatility']:.1f}%
到期日: {expirations[0]}
信号: {'🛡️ 对冲需求增加' if oi_ratio > 0.5 else '📊 正常水平'}""".strip(),
                            'tags': ['期权', '看跌', symbol]
                        }
                        items.append(item)

            except Exception as e:
                print(f"⚠️  {symbol} 期权数据获取失败: {e}", file=sys.stderr)
                continue

        if items:
            print(f"✅ Yahoo Options: 获取 {len(items)} 条期权异动", file=sys.stderr)

        return items

    def fetch_unusual_whales_free(self) -> List[Dict[str, Any]]:
        """
        抓取unusualwhales.it免费数据（需要注册）
        返回大单期权交易、板块异动
        """
        # 注意：这个功能需要unusualwhales.it的API key
        # 这里提供框架代码

        print("⚠️  unusualwhales.it 需要API key", file=sys.stderr)
        print("   注册地址: https://unusualwhales.it", file=sys.stderr)
        print("   免费 tier 提供基础期权异动数据", file=sys.stderr)

        # 示例：如果有API key
        """
        api_key = "YOUR_API_KEY"
        symbols = ['SPY', 'QQQ', 'IWM']

        items = []
        for symbol in symbols:
            try:
                url = f"https://unusualwhales.it/api/feed?query={symbol}&days=1"
                headers = {'Authorization': f'Bearer {api_key}'}
                response = requests.get(url, headers=headers, timeout=10)

                if response.status_code == 200:
                    data = response.json()

                    for flow in data.get('flows', [])[:3]:
                        content_str = f"类型: {flow.get('type', '')}\n行权价: ${flow.get('strike', '')}\n到期日: {flow.get('expiration', '')}\n成交量: {flow.get('volume', '')}"

                        item = {
                            'source': 'unusualwhales.it',
                            'title': f"{symbol} 大单期权",
                            'url': f'https://unusualwhales.it/flow/{symbol}',
                            'content': content_str,
                            'tags': ['期权', '大单', symbol]
                        }
                        items.append(item)

            except Exception as e:
                print(f"⚠️  unusualwhales抓取失败: {e}", file=sys.stderr)
        """

        return []

    def fetch_sector_etf_flow(self) -> List[Dict[str, Any]]:
        """
        抓取板块ETF的资金流向
        XLK: 科技
        XLF: 金融
        XLE: 能源
        XLV: 医疗
        XLI: 工业
        XLU: 公用
        XLB: 材料
        XLY: 消费
        """
        sector_etfs = {
            'XLK': '科技',
            'XLF': '金融',
            'XLE': '能源',
            'XLV': '医疗',
            'XLI': '工业',
            'XLU': '公用',
            'XLB': '材料',
            'XLY': '消费'
        }

        items = []

        try:
            import yfinance as yf
        except ImportError:
            print("❌ yfinance未安装", file=sys.stderr)
            return []

        for symbol, sector_name in sector_etfs.items():
            try:
                ticker = yf.Ticker(symbol)
                hist = ticker.history(period="2d")

                if not hist.empty:
                    latest = hist.iloc[-1]
                    prev = hist.iloc[-2] if len(hist) > 1 else latest

                    change = ((latest['Close'] - prev['Close']) / prev['Close']) * 100
                    volume_change = ((latest['Volume'] - prev['Volume']) / prev['Volume']) * 100 if prev['Volume'] > 0 else 0

                    # 只报告异常波动
                    if abs(change) > 1 or volume_change > 20:
                        signal = "🔥 热门" if change > 1 else "📉 回调"

                        item = {
                            'source': 'Sector ETF',
                            'title': f'{sector_name}板块 ({symbol}): {change:+.2f}%',
                            'url': f'https://finance.yahoo.com/quote/{symbol}',
                            'time': datetime.now().strftime('%H:%M'),
                            'content': f"""板块: {sector_name} ({symbol})
涨跌: {change:+.2f}%
成交量变化: {volume_change:+.1f}%
价格: ${latest['Close']:.2f}
信号: {signal}
关注度: {'⭐⭐⭐ 高' if abs(change) > 2 else '⭐⭐ 中'}""".strip(),
                            'tags': ['板块', sector_name, symbol]
                        }
                        items.append(item)

            except Exception as e:
                print(f"⚠️  {symbol} 数据获取失败: {e}", file=sys.stderr)
                continue

        if items:
            print(f"✅ Sector ETF: 获取 {len(items)} 个板块异动", file=sys.stderr)

        return items

    def fetch_all_signals(self) -> Dict[str, List[Dict]]:
        """
        抓取所有交易信号

        Returns:
            {
                'vix': [VIX数据],
                'options_flow': [期权异动],
                'sector_flow': [板块资金流向]
            }
        """
        print("\n📊 开始抓取交易信号...", file=sys.stderr)
        print("=" * 50, file=sys.stderr)

        result = {
            'vix': [],
            'options_flow': [],
            'sector_flow': []
        }

        # 1. VIX波动率
        vix_data = self.fetch_vix_index()
        if vix_data:
            result['vix'].append(vix_data)

        # 2. 期权异动
        options_data = self.fetch_options_flow_yahoo(['SPY', 'QQQ', 'IWM'])
        result['options_flow'].extend(options_data)

        # 3. 板块资金流向
        sector_data = self.fetch_sector_etf_flow()
        result['sector_flow'].extend(sector_data)

        print("=" * 50, file=sys.stderr)
        total = sum(len(items) for items in result.values())
        print(f"✅ 交易信号抓取完成，总计 {total} 条\n", file=sys.stderr)

        return result


def main():
    """测试交易信号抓取"""
    fetcher = TradingSignalsFetcher()
    signals = fetcher.fetch_all_signals()

    # 保存到JSON
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_file = f'/tmp/trading_signals_{timestamp}.json'

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(signals, f, ensure_ascii=False, indent=2, default=str)

    print(f"\n📄 数据已保存到: {output_file}", file=sys.stderr)

    # 打印摘要
    print("\n📊 交易信号摘要:", file=sys.stderr)
    print(f"  VIX数据: {len(signals['vix'])} 条", file=sys.stderr)
    print(f"  期权异动: {len(signals['options_flow'])} 条", file=sys.stderr)
    print(f"  板块异动: {len(signals['sector_flow'])} 条", file=sys.stderr)

    # 显示关键信号
    if signals['vix']:
        print("\n🔹 VIX波动率:", file=sys.stderr)
        for item in signals['vix']:
            print(f"  {item['title']}", file=sys.stderr)

    if signals['sector_flow']:
        print("\n🔹 板块异动:", file=sys.stderr)
        for item in signals['sector_flow'][:5]:
            print(f"  {item['title']}", file=sys.stderr)


if __name__ == '__main__':
    main()
