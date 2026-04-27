# 国际新闻源扩展实施总结

## ✅ 已完成的工作

### 1. 创建国际新闻抓取脚本

**文件**: `scripts/fetch_international.py`

**功能**:
- 抓取 CNBC RSS - 商业新闻（5条）
- 抓取 MarketWatch RSS - 市场新闻（5条）
- 抓取 Reuters Finance RSS - 美股新闻（0条 - 可能需要调整URL）
- 抓取 Seeking Alpha RSS - 个股分析（0条 - 可能需要调整URL）
- 抓取 Federal Reserve RSS - 美联储动态（5条）
- 抓取 Yahoo Finance API - 盘前/盘后数据（需要安装yfinance）

**特点**:
- 所有debug信息输出到stderr，不污染JSON
- 支持独立的测试模式
- 模块化设计，易于扩展

### 2. 集成到财经早报

**更新文件**: `scripts/daily_briefing.py`

**新增部分**:
```python
"finance": {
    "international": {
        "sources": [
            (fetch_international_us_market, 10, None),
            (fetch_international_fed, 5, None),
            (fetch_international_pre_market, 5, None),
        ],
        "enrich": False
    },
    ...
}
```

**数据结构**:
- `market_overview`: 中文源（华尔街见闻）+ Hacker News
- **`international`**: CNBC, MarketWatch, Federal Reserve (新!)
- `china_finance`: 36氪, 腾讯财经
- `crypto`: Hacker News加密货币相关

### 3. 测试结果

**2026-03-12 11:27 测试**:
- CNBC: 5条新闻
- MarketWatch: 5条新闻
- Federal Reserve: 5条新闻
- **总计**: 15条国际新闻

**新闻类型**:
- 伊朗战争与油价
- 美股期货下跌
- 美联储监管动态
- 贸易政策调查

## 📋 已实现的免费数据源

### ✅ 工作正常
1. **CNBC RSS** - 商业新闻、美股市场
2. **MarketWatch RSS** - 市场分析、经济数据
3. **Federal Reserve RSS** - 美联储官方新闻

### ⚠️ 需要调整
1. **Reuters Finance RSS** - 当前返回0条，可能需要更新URL
2. **Seeking Alpha RSS** - 当前返回0条，可能需要更新URL

### 🔧 需要安装依赖
1. **Yahoo Finance API** (yfinance)
   ```bash
   pip3 install yfinance
   ```
   - 提供盘前/盘后数据
   - 支持SPY, QQQ, IWM, VIX等ETF

### 🎯 付费API（未实现）
根据 `international_sources_proposal.md`，以下源需要付费API:
- **Bloomberg API**: ~$1000-2000/月
- **Reuters Connect**: ~$500-1000/月
- **Benzinga API**: 付费
- **unusualwhales.it**: 免费tier可用

## 🚀 使用方法

### 运行财经早报（包含国际新闻）
```bash
# 使用daily_briefing.py
python3 scripts/daily_briefing.py --profile finance

# 使用enhanced_briefing.py（支持Obsidian和邮件）
python3 scripts/enhanced_briefing.py --profile finance --obsidian ~/Documents/Vault --email
```

### 独立测试国际新闻抓取
```bash
python3 scripts/fetch_international.py
```

## 📊 数据示例

### CNBC新闻示例
```json
{
  "source": "CNBC",
  "title": "Iran war: Trump will release 172 million barrels of oil from Strategic Petroleum Reserve",
  "url": "https://www.cnbc.com/2026/03/11/iran-war-trump-oil-strategic-petroleum-reserve.html",
  "time": "23:44",
  "content": "The U.S. currently has 415 million barrels of oil in its strategic reserve...",
  "tags": ["国际", "美股"]
}
```

### Federal Reserve新闻示例
```json
{
  "source": "Federal Reserve",
  "title": "Federal Reserve Board announces approval of application by Associated Banc-Corp",
  "url": "https://www.federalreserve.gov/newsevents/pressreleases/orders20260311b.htm",
  "time": "2026-03-11",
  "tags": ["美联储", "宏观"]
}
```

## 🔄 后续改进建议

### 优先级1：修复RSS源
- 更新Reuters Finance RSS URL
- 更新Seeking Alpha RSS URL
- 或者使用Scrapling的StealthyFetcher绕过反爬

### 优先级2：安装yfinance
```bash
pip3 install yfinance
```
启用盘前/盘后数据，对第二天开盘有指导意义

### 优先级3：期权数据
- 注册unusualwhales.it账号
- 获取API key
- 启用期权异动数据

### 优先级4：付费API评估
- 评估Bloomberg API是否值得投资
- 评估Reuters Connect API的价值
- 对比免费vs付费数据质量

## 📁 文件位置

- **国际新闻抓取器**: `~/.claude/skills/news-aggregator/scripts/fetch_international.py`
- **更新后的daily_briefing**: `~/.claude/skills/news-aggregator/scripts/daily_briefing.py`
- **扩展方案文档**: `~/.claude/skills/news-aggregator/international_sources_proposal.md`
- **openclaw同步目录**: `~/.openclaw/skills/news-aggregator-skill/scripts/`

---

**实施日期**: 2026-03-12
**状态**: ✅ 基础版本完成，可投入使用
**建议**: 后续可考虑添加yfinance支持盘前数据，以及评估付费API的价值
