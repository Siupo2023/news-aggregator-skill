---
name: news-aggregator
description: Personal AI news analyst that aggregates real-time news from 28 sources, filters by quality and relevance, and delivers structured insights. Triggers: "今日早报", "如意如意", "news", "updates", "trends", "what's new", "热点", "最新", "早报", "新闻", "今日有什么新闻", "有什么新闻", "market news", "stock news". Features: multi-source aggregation (Hacker News, GitHub, WallStreetCN, 36Kr, Weibo, etc.), 3-layer quality filtering (freshness, deduplication, relevance), time-based organization (breaking/today/week), personalized sector tracking (optical modules, new energy, AI chips, AI agents), and deep dive analysis with impact assessment.
---

# News Aggregator - Personal AI News Analyst

**Your personal AI news analyst** - Aggregates real-time news from 28 sources, filters by quality and relevance, and delivers structured insights with deep analysis.

---

## 🎯 When to Use

Use this skill when:
- User asks for news, updates, or current events
- Trigger phrases: "今日早报", "如意如意", "news", "updates", "trends", "what's new", "热点", "最新", "早报", "新闻"
- User wants to know what's happening in specific sectors (AI, tech, finance)
- User needs market insights or trend analysis

---

## 🚀 Quick Start

### Option 1: Enhanced Morning Briefing (Recommended)

```bash
cd ~/.claude/skills/news-aggregator
python3 scripts/enhanced_briefing.py --profile general --obsidian ~/Documents/Vault --email
```

**Features**:
- ✅ Fetch news from 28 sources
- ✅ Convert to Markdown (for Obsidian)
- ✅ Convert to HTML (for email)
- ✅ Auto-save to Obsidian vault
- ✅ Send email notification (HTML format)

### Option 2: Generate Morning Briefing (Basic)

```bash
cd ~/.openclaw/skills/news-aggregator-skill
python3 scripts/daily_briefing.py --profile general
```

**Output**: Structured news briefing with:
- 🚨 Breaking news (last 1 hour)
- ⚡ Today's highlights (customized for user interests)
- 💼 Finance & market updates
- 🤖 AI & tech frontier
- 📊 Quality report

### Option 3: Quick News Scan

```bash
cd ~/.openclaw/skills/news-aggregator-skill
python3 scripts/fetch_news.py --source all --limit 15 --no-save
```

### Option 4: Domain-Specific News

```bash
# AI news only
python3 scripts/fetch_news.py --source hackernews,huggingface,ai_newsletters --keyword "AI,LLM,GPT,Agent" --no-save

# Finance only
python3 scripts/fetch_news.py --source wallstreetcn,36kr --keyword "股市,投资,财经" --no-save
```

---

## 📊 Universal Workflow

Every news request follows this **4-step process**:

### Step 1: Fetch Fresh Data

**Available Sources (28 total):**

**Tech & Global:**
- `hackernews` - Hacker News (tech discussions)
- `github` - GitHub Trending
- `producthunt` - Product Hunt
- `v2ex` - V2EX (Chinese tech community)

**Finance & Business:**
- `wallstreetcn` - 华尔街见闻
- `36kr` - 36氪
- `tencent` - 腾讯新闻

**AI & Research:**
- `huggingface` - HF Daily Papers
- `ai_newsletters` - Aggregated AI newsletters
- `bensbites`, `interconnects`, `oneusefulthing`

**Social & Trends:**
- `weibo` - 微博热搜
- `podcasts` - Lex Fridman, 80k Hours, etc.

**Command:**
```bash
python3 scripts/fetch_news.py --source all --limit 15
```

### Step 2: Quality Filter (3 Layers)

**Layer 1: Freshness Score**
- 🚨 Breaking: < 1 hour (red flag, top priority)
- ⚡ New: Today (yellow flag, high priority)
- 📅 Recent: This week (normal priority)

**Layer 2: Signal-to-Noise + Deduplication**
```bash
# Quality scoring
python3 scripts/score_quality.py <json_file> --profile finance

# Deduplication
python3 scripts/dedupe_news.py <scored_file> --output deduped.json
```

**What gets filtered:**
- ❌ Clickbait (震惊！必看！)
- ❌ Pure marketing (软文, ads)
- ❌ Duplicates (same story, different sources)
- ✅ High-quality sources, deep analysis, exclusive reports

**Layer 3: Relevance & Personalization**

**User's Focus Sectors:**
- 🎯 **光模块**: 中际旭创、新易盛、华工科技
- 🎯 **新能源**: 光伏、储能、电池、电动车
- 🎯 **AI芯片**: 算力、供电系统、GPU
- 🎯 **盐业**: 雪天盐业、湖南盐业
- 🎯 **AI Agent**: OpenClaw、Skills、Claude Code
- 🎯 **新模型**: GPT、Claude、DeepSeek、LLM

**Quality metrics:**
```json
{
  "total_fetched": 215,
  "after_deduplication": 48,
  "final_selected": 8,
  "quality_distribution": {
    "excellent": 3,
    "good": 5
  }
}
```

### Step 3: Time-Based Organization

Report structure:

```markdown
# 📰 [Date] 新闻简报

## 🚨 Breaking News (Last 1 Hour)
_Max 3 items - Immediate attention_

## ⚡ Today's Highlights
_Customized for user interests_

### 💼 财经 & 市场动态
#### 宏观要闻
#### 板块动态

### 🤖 AI & 技术前沿
#### AI Agent & OpenClaw 生态
#### 新模型 & 技术突破

### 🇨🇳 China & Policy

## 📅 This Week's Context
```

### Step 4: Deep Dive Framework

For every Breaking + top 3 Today's Highlights:

**💡 Insight & Impact:**

1. **What happened?** (Facts only)
2. **Why it matters?** (Context & significance)
3. **Who wins/loses?** (Stakeholders analysis)
4. **What's next?** (Short-term & long-term predictions)

---

## 🛠️ Tools & Scripts

All scripts located at: `~/.openclaw/skills/news-aggregator-skill/scripts/`

### enhanced_briefing.py (NEW - Recommended)

**Enhanced morning briefing with Obsidian & Email integration**

```bash
python3 scripts/enhanced_briefing.py --profile general --obsidian ~/Documents/Vault --email
```

**Features**:
- Auto-fetch news from multiple sources
- Convert JSON to Markdown & HTML
- Save to Obsidian vault automatically
- Send HTML email notification

**Arguments**:
| Argument | Description | Default |
|----------|-------------|---------|
| `--profile` | News profile (general/finance/tech/ai_daily) | `general` |
| `--obsidian` | Obsidian vault path | None |
| `--email` | Enable email sending | Off |
| `--to` | Recipient email address | sibylwly@qq.com |

**Example**:
```bash
# Generate briefing, save to Obsidian, and send email
python3 enhanced_briefing.py --profile finance --obsidian ~/Documents/MyVault --email

# Finance briefing only, no email
python3 enhanced_briefing.py --profile finance --obsidian ~/Documents/MyVault
```

### convert_report.py (NEW)

**Convert JSON reports to Markdown/HTML**

```bash
python3 scripts/convert_report.py --input report.json --output-md report.md --output-html report.html
```

**Output Formats**:
- **Markdown**: Optimized for Obsidian with proper formatting
- **HTML**: Beautiful email template with responsive design

### send_email.py (NEW)

**Send HTML news report via email**

```bash
python3 scripts/send_email.py --html report.html --subject "今日早报" --to your@email.com
```

**Supported Providers**:
- QQ Mail (smtp.qq.com:587)
- Gmail (smtp.gmail.com:587)
- Outlook (smtp.office365.com:587)

**QQ Mail Setup**:
1. Enable SMTP service in QQ Mail settings
2. Generate "授权码" (authorization code)
3. Use the authorization code as password

### fetch_news.py

Fetch news from 28 sources with options:

| Argument | Description | Default |
|----------|-------------|---------|
| `--source` | Comma-separated sources or `all` | `all` |
| `--limit` | Max items per source | 15 |
| `--time-window` | Only items within N hours | 24h |
| `--keyword` | Filter by keywords (auto-expand) | None |
| `--deep` | Download full article text | Off |
| `--no-save` | Don't save to reports/ | Off |

**Examples:**
```bash
# General scan
python3 scripts/fetch_news.py --source all --limit 15 --no-save

# Time-sensitive (last 1 hour)
python3 scripts/fetch_news.py --source all --limit 20 --time-window 1h --no-save

# Domain-specific
python3 scripts/fetch_news.py --source hackernews,huggingface --keyword "AI,LLM,GPT" --no-save
```

**Keyword Auto-Expansion:**
- "AI" → "AI,LLM,GPT,Claude,Agent,RAG,DeepSeek"
- "金融" → "金融,股市,投资,基金,财经"
- "新能源" → "新能源,电池,光伏,储能,电动车"

### daily_briefing.py

Pre-configured profiles for different use cases:

| Profile | Sources | Use Case |
|---------|---------|----------|
| `general` | HN, 36Kr, GitHub, Weibo, PH, WallStreetCN | 默认早报 |
| `finance` | WallStreetCN, 36Kr, Tencent | 纯财经 |
| `tech` | GitHub, HN, Product Hunt | 纯科技 |
| `ai_daily` | HF Papers, AI Newsletters | AI 深度 |

```bash
python3 scripts/daily_briefing.py --profile general
```

### score_quality.py

Quality scoring (0-100 points):

```bash
python3 scripts/score_quality.py input.json --output scored.json --profile finance
```

**Scoring Criteria:**
- Freshness (40 pts): < 1 hour vs > 24 hours
- Source Authority (30 pts): 官方媒体 vs 营销号
- Content Depth (20 pts): 深度分析 vs 标题党
- Relevance (10 pts): 匹配用户画像

### dedupe_news.py

Intelligent deduplication:

```bash
python3 scripts/dedupe_news.py input.json --output deduped.json --verbose
```

**3 Deduplication Layers:**
1. Exact duplicates (完全相同)
2. Semantic similarity (语义相似度 > 0.75)
3. Topic clustering (同一事件的多条新闻)

---

## 📋 Report Sections

### Section 1: Breaking News (🚨)

**Criteria**: Last 1 hour, high impact

### Section 2: Finance & Market Updates (💼)

**Subsections:**
- 宏观要闻
- 板块动态

### Section 3: AI & Tech Frontier (🤖)

**Subsections:**
- AI Agent & OpenClaw 生态
- 新模型 & 技术突破
- 社区热点

---

## ⚠️ Critical Rules

### 1. Anti-Hallucination (Most Important)

**Rule:** Only use data from the JSON. Never invent news.

**Why:** Users rely on this report for decision-making.

**How:**
- If uncertain: ⚠️ 待确认
- If source missing: 来源不明
- If time fuzzy: 时间未知

### 2. Time is Non-Negotiable

**Rule:** Every item MUST have a timestamp.

### 3. Quality Over Quantity

**Rule:** 10 high-quality > 30 noise items

### 4. Personalization

**Rule:** Read USER.md and MEMORY.md first

---

## 🎯 Interactive Menu

When user says **"如意如意"** or asks for menu:

1. Display menu options:
   - [1] 今日早报
   - [2] 财经专报
   - [3] 科技前沿
   - [4] AI 深度
   - [5] 自定义
2. Execute selection

---

## 🔧 Configuration & Customization

### User Profile Location

User interests stored at: `~/.openclaw/workspace/USER.md`

### Scheduled Morning Briefing

**LaunchAgent**: `ai.openclaw.morning-news-v3.plist`
**Time**: Daily 7:00 AM
**Script**: `~/.openclaw/scripts/morning-news-v3-push.sh`

**Manual trigger:**
```bash
~/.openclaw/scripts/morning-news-v3-push.sh
```

---

## 📦 Requirements

- Python 3.8+
- Dependencies in `~/.openclaw/skills/news-aggregator-skill/requirements.txt`
- Playwright for HF Papers: `playwright install chromium`

---

## 🎯 Success Criteria

A good report should:
- ✅ Start with most urgent news (< 1 hour old)
- ✅ Provide context on *why* each story matters
- ✅ Be scannable in < 2 minutes
- ✅ Have at least 1 actionable insight
- ✅ Match user's interests

---

## 🔗 Integration

This skill wraps the OpenClaw news-aggregator-skill for standalone use in Claude Code:

**OpenClaw Integration:**
- Original: `~/.openclaw/skills/news-aggregator-skill/`
- Scripts: `~/.openclaw/skills/news-aggregator-skill/scripts/`
- Documentation: `~/.openclaw/skills/news-aggregator-skill/SKILL.md`

**Standalone Usage:**
- All scripts work independently
- No OpenClaw gateway required
- Can run from terminal or Claude Code

---

## 📝 Examples

### Example 1: Morning Briefing

**User**: "今日早报"

**Action**:
```bash
cd ~/.openclaw/skills/news-aggregator-skill
python3 scripts/daily_briefing.py --profile general
```

### Example 2: AI News Scan

**User**: "有什么 AI 相关的新闻"

**Action**:
```bash
python3 scripts/fetch_news.py --source huggingface,ai_newsletters --keyword "AI,LLM,GPT" --limit 10 --no-save
```

### Example 3: Interactive Menu

**User**: "如意如意"

**Action**: Display menu and execute selection

---

**Last Updated**: 2026-03-12
**Version**: v3.0 (Phase 3)
**Trigger Word**: "如意如意", "今日早报"
