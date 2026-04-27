# 国际金融新闻源扩展方案

## 🎯 需求分析

**现有问题**:
- ❌ 主要依赖中文媒体（华尔街见闻、36氪等）
- ❌ 国际新闻源多为聚合（Google News）
- ❌ 缺乏美股盘前/盘后一手信息
- ❌ 没有期权市场数据
- ❌ 对第二天开盘指导性不足

**目标**:
- ✅ 增加美国金融市场一手新闻源
- ✅ 添加美股盘前/盘后数据
- ✅ 集成期权市场信息
- ✅ 提供隔夜市场动态（对第二天开盘有指导意义）

---

## 🌐 推荐国际新闻源

### 1. 美股市场新闻（⭐⭐⭐⭐⭐）

#### Bloomberg
- **URL**: https://bloomberg.com
- **API**: Bloomberg API (付费) 或 RSS
- **覆盖**: 美股市场、美联储、全球经济
- **时效**: ⚡⚡⚡ 极快
- **优先级**: 🔥 最高

**实现方式**:
```python
# 使用 Scrapling StealthyFetcher 绕过反爬
from scrapling.fetchers import StealthyFetcher

page = StealthyFetcher.fetch(
    'https://bloomberg.com/markets',
    headless=True,
    solve_cloudflare=True
)
```

#### Reuters Markets
- **URL**: https://reuters.com/finance
- **API**: Reuters Connect API (付费) 或 RSS
- **覆盖**: 全球市场、美股、大宗商品
- **时效**: ⚡⚡⚡ 极快
- **优先级**: 🔥 最高

**实现方式**:
```python
# RSS feed available
import feedparser
feed = feedparser.parse('https://www.reuters.com/finance/rss')
```

#### CNBC
- **URL**: https://cnbc.com
- **API**: CNBC API (付费)
- **覆盖**: 美股市场、商业新闻
- **时效**: ⚡⚡⚡ 极快
- **优先级**: 🔥 最高

#### Seeking Alpha
- **URL**: https://seekingalpha.com
- **API**: Seeking Alpha API (付费) 或 RSS
- **覆盖**: 个股分析、财报解读
- **时效**: ⚡⚡ 很快
- **优先级**: ⭐⭐⭐⭐

#### MarketWatch
- **URL**: https://marketwatch.com
- **API**: RSS (免费)
- **覆盖**: 美股市场、个人理财
- **时效**: ⚡⚡ 很快
- **优先级**: ⭐⭐⭐

#### Benzinga
- **URL**: https://benzinga.com
- **API**: Benzinga API (付费)
- **覆盖**: 盘前新闻、突发新闻
- **时效**: ⚡⚡⚡ 极快
- **优先级**: ⭐⭐⭐⭐

---

### 2. 美股盘前/盘后（⭐⭐⭐⭐⭐）

#### Seeking Alpha - Pre-Market
- **URL**: https://seekingalpha.com/pre-market
- **内容**: 盘前异动、缺口分析
- **时效**: 实时

#### Barron's
- **URL**: https://barrons.com
- **API**: RSS (部分免费)
- **内容**: 深度市场分析
- **时效**: 每日更新

#### Yahoo Finance - Pre-Market/After-Hours
- **URL**: https://finance.yahoo.com/pre-market
- **API**: Yahoo Finance API (免费)
- **内容**: 盘前/盘后价格、交易量
- **时效**: 实时

**实现方式**:
```python
# 使用 yfinance 库
import yfinance as yf
spy = yf.Ticker("SPY", session=session)
spy.pre_market = spy.history(period="1d", prepost=True)
```

---

### 3. 期权市场数据（⭐⭐⭐⭐⭐）

#### CBOE (Chicago Board Options Exchange)
- **URL**: https://www.cboe.com
- **内容**: VIX指数、SPX期权、市场情绪
- **数据**: 延迟数据免费，实时数据付费
- **时效**: ⚡⚡⚡ 极快

#### unusualwhales.it
- **URL**: https://unusualwhales.it
- **内容**: 大单异动、期权链分析
- **API**: free tier available
- **时效**: ⚡⚡⚡ 实时
- **优先级**: 🔥 对期权交易者极高价值

**实现方式**:
```python
import requests

# 获取大单异动
r = requests.get('https://unusualwhales.it/api/feed?query=SPY&days=1')
data = r.json()
```

#### CBOE VIX White Paper
- **URL**: https://www.cboe.com/vix-white-paper
- **内容**: VIX 指数解读、市场恐慌指标

---

### 4. 美股财报日历（⭐⭐⭐⭐）

#### Earnings.com
- **URL**: https://www.earnings.com
- **内容**: 美股财报日历、预期数据
- **时效**: 按季度更新

#### Seeking Alpha - Earnings Calendar
- **URL**: https://seekingalpha.com/earnings-calendar
- **内容**: 财报预期、财报解读
- **时效**: 实时

---

### 5. 美联储/央行动态（⭐⭐⭐⭐⭐）

#### Federal Reserve
- **URL**: https://www.federalreserve.gov/newsevents
- **内容**: 美联储声明、会议纪要
- **时效**: 实时

#### FOMC Statements
- **URL**: https://www.federalreserve.gov/monetarypolicy/fomc.htm
- **内容**: FOMC 会议声明、点阵图

---

### 6. 国际宏观/经济数据（⭐⭐⭐⭐）

#### Trading Economics
- **URL**: https://tradingeconomics.com
- **API**: 免费（需注册）
- **内容**: 全球经济指标、日历
- **覆盖**: CPI、PMI、非农、利率决议

#### Investing.com
- **URL**: https://www.investing.com
- **API**: 免费版（有限制）
- **内容**: 全球市场、经济日历

---

## 🔧 实现方案

### 方案 A: 快速集成（推荐）

**添加以下免费/易获取的源**:

1. **Reuters Finance RSS** (免费)
2. **CNBC RSS** (免费)
3. **MarketWatch RSS** (免费)
4. **Yahoo Finance API** (免费)
5. **Seeking Alpha RSS** (部分免费)
6. **unusualwhales.it API** (免费 tier)

**优点**:
- ✅ 无需付费 API key
- ✅ 实现快速
- ✅ 数据质量高
- ✅ 有盘前/盘后、期权数据

**实现时间**: 1-2 小时

### 方案 B: 完整版

**添加所有专业源，包括付费 API**:

1. Bloomberg API (付费)
2. Reuters Connect API (付费)
3. Benzinga API (付费)
4. Seeking Alpha API (付费)
5. CBOE 数据 (付费)

**优点**:
- ✅ 最全面的数据
- ✅ 实时性最强
- ✅ 专业级质量

**成本**:
- Bloomberg API: ~$1000-2000/月
- Reuters: ~$500-1000/月
- 其他: 总计 ~$500-1000/月

---

## 📋 建议优先级

### 第一批（立即添加）：
1. ✅ Reuters Finance RSS
2. ✅ CNBC RSS
3. ✅ Yahoo Finance API (盘前/盘后)
4. ✅ unusualwhales.it (期权异动)
5. ✅ Seeking Alpha RSS

### 第二批（后续考虑）：
1. Bloomberg (需付费)
2. Benzinga (需付费)
3. CBOE VIX 数据

---

## 🚀 下一步行动

需要我帮您：
1. **立即添加第一批免费新闻源**？
2. **创建新的 `fetch_international.py` 脚本**？
3. **更新 `daily_briefing.py` 配置文件**？

请告诉我您希望：
- [ ] 立即添加第一批免费源（推荐）
- [ ] 详细了解付费源的成本
- [ ] 先测试 Yahoo Finance API 和 unusualwhales
- [ ] 添加特定市场（如美股、期权、宏观）
