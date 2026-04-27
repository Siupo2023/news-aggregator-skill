# News Sources Reference

Complete list of 28 news sources supported by the news aggregator.

## 🌐 Global & Tech Sources

### Hacker News (`hackernews`)
- **Type**: Tech discussions
- **URL**: https://news.ycombinator.com/
- **API**: Hacker News API
- **Content**: Tech industry discussions, startup news, programming
- **Update Frequency**: Real-time
- **Best For**: Tech trends, startup news

### GitHub Trending (`github`)
- **Type**: Open source
- **URL**: https://github.com/trending
- **API**: GitHub Trending API
- **Content**: Trending repositories
- **Update Frequency**: Hourly
- **Best For**: Open source trends

### Product Hunt (`producthunt`)
- **Type**: Product launches
- **URL**: https://www.producthunt.com/
- **API**: Product Hunt API
- **Content**: New products
- **Update Frequency**: Daily
- **Best For**: Product discovery

### V2EX (`v2ex`)
- **Type**: Chinese tech community
- **URL**: https://www.v2ex.com/
- **Content**: Tech discussions
- **Update Frequency**: Real-time
- **Best For**: Chinese tech community

---

## 💰 Finance & Business Sources

### 华尔街见闻 (`wallstreetcn`)
- **Type**: Financial news
- **URL**: https://wallstreetcn.com/
- **Content**: Market news, analysis
- **Update Frequency**: Real-time
- **Best For**: Market insights

### 36氪 (`36kr`)
- **Type**: Startup & business
- **URL**: https://36kr.com/
- **Content**: Startup news, investments
- **Update Frequency**: Daily
- **Best For**: Startup ecosystem

### 腾讯新闻 (`tencent`)
- **Type**: General news
- **URL**: https://news.qq.com/
- **Content**: General news, breaking news
- **Update Frequency**: Real-time
- **Best For**: General coverage

---

## 🤖 AI & Research Sources

### Hugging Face Papers (`huggingface`)
- **Type**: AI research
- **URL**: https://huggingface.co/papers
- **Content**: Daily AI papers
- **Update Frequency**: Daily
- **Best For**: AI research

### AI Newsletters (`ai_newsletters`)
- **Type**: Aggregated AI content
- **Sources**: Ben's Bites, Interconnects, One Useful Thing
- **Content**: AI industry insights
- **Update Frequency**: Weekly
- **Best For**: AI thought leadership

### Ben's Bites (`bensbites`)
- **Type**: AI newsletter
- **URL**: https://www.bensbites.com/
- **Content**: AI news, insights
- **Update Frequency**: Weekly
- **Best For**: AI analysis

### Interconnects (`interconnects`)
- **Type**: AI newsletter
- **URL**: https://interconnects.ai/
- **Content**: AI strategy
- **Update Frequency**: Weekly
- **Best For**: AI strategy

### One Useful Thing (`oneusefulthing`)
- **Type**: AI newsletter
- **URL**: https://oneusefulthing.org/
- **Content**: AI applications
- **Update Frequency**: Weekly
- **Best For**: AI use cases

---

## 🌊 Social & Trends Sources

### 微博热搜 (`weibo`)
- **Type**: Social trends
- **URL**: https://s.weibo.com/top/summary
- **Content**: Trending topics
- **Update Frequency**: Real-time
- **Best For**: Chinese social trends

### Podcasts (`podcasts`)
- **Type**: Audio content
- **Sources**:
  - Lex Fridman Podcast
  - 80,000 Hours Podcast
  - etc.
- **Update Frequency**: Weekly
- **Best For**: Deep dive content

---

## 🔑 Source Selection Strategy

### Default Profile (`general`)
Balanced mix across all categories:
- 30% Tech (HN, GitHub, PH, V2EX)
- 30% Finance (WallStreetCN, 36Kr)
- 20% AI (HF, AI newsletters)
- 20% Social (Weibo)

### Finance Profile (`finance`)
Finance-focused sources:
- 50% Finance (WallStreetCN, 36Kr, Tencent)
- 20% Tech (GitHub, HN)
- 20% AI (AI newsletters)
- 10% Social (Weibo)

### Tech Profile (`tech`)
Tech-focused sources:
- 50% Tech (HN, GitHub, PH, V2EX)
- 20% AI (HF, AI newsletters)
- 20% Social (Weibo)
- 10% Finance (WallStreetCN)

### AI Daily Profile (`ai_daily`)
AI-focused sources:
- 50% AI (HF, AI newsletters, thought leaders)
- 30% Tech (HN, GitHub)
- 20% Finance (when AI-related)

---

## 📊 Source Quality Ratings

| Source | Authority | Freshness | Depth | Overall |
|--------|-----------|-----------|-------|--------|
| **华尔街见闻** | ⭐⭐⭐⭐⭐ | ⚡⚡⚡ | ⭐⭐⭐⭐ | Excellent |
| **Hacker News** | ⭐⭐⭐⭐ | ⚡⚡⚡ | ⭐⭐⭐ | Excellent |
| **GitHub Trending** | ⭐⭐⭐⭐ | ⚡⚡⚡ | ⭐⭐⭐ | Excellent |
| **36Kr** | ⭐⭐⭐⭐ | ⚡⚡⚡ | ⭐⭐⭐ | Excellent |
| **Hugging Face** | ⭐⭐⭐⭐⭐ | 📅📅 | ⭐⭐⭐⭐ | Excellent |
| **微博热搜** | ⭐⭐⭐ | ⚡⚡⚡ | ⭐⭐ | Good |
| **Product Hunt** | ⭐⭐⭐ | 📅📅 | ⭐⭐⭐ | Good |

**Legend:**
- ⚡⚡⚡: Real-time / hourly updates
- 📅📅: Daily updates
- 📅📅: Weekly updates

---

## 🛠️ Adding New Sources

To add a new news source:

1. **Create fetcher function** in `scripts/fetch_news.py`
2. **Test the source** manually
3. **Add to daily_briefing.py** profile
4. **Update source list** in SKILL.md

**Example:**
```python
async def fetch_newsource():
    url = "https://example.com/news"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data = await response.json()
    return parse_news(data)
```

---

## 📝 Notes

- All sources are fetched asynchronously for speed
- Sources with APIs are preferred over web scraping
- Some sources may require rate limiting
- Source availability is checked before fetching
- Failed sources are logged and skipped

---

**Last Updated**: 2026-03-12
