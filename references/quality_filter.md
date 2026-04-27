# Quality Filter Reference

Detailed guide for the 3-layer quality filtering system used in news aggregation.

## 🎯 Quality Scoring Algorithm (0-100 Points)

### Scoring Components

#### 1. Freshness Score (40 points)

**Time Decay Formula:**
```
Score = 40 × e^(-λ × age_in_hours)
```

**Where:**
- `λ = 0.1` for time decay factor
- Age in hours from publication time

**Score Table:**
| Age | Score |
|-----|-------|
| < 1 hour | 40 points (🚨 Breaking) |
| 1-6 hours | 30-35 points (⚡ New) |
| 6-24 hours | 20-29 points (📅 Recent) |
| 1-3 days | 10-19 points |
| 3-7 days | 5-9 points |
| > 7 days | 0-4 points |

#### 2. Source Authority (30 points)

**Authority Levels:**
- ⭐⭐⭐⭐⭐ (30 pts): Official sources, established media
  - 新华社、央视、华尔街见闻、36氪
  - Hugging Face、GitHub Official

- ⭐⭐⭐⭐ (25 pts): Industry leaders
  - TechCrunch、VentureBeat、InformationWeek
  - Ben's Bites, Interconnects

- ⭐⭐⭐ (20 pts): Reputable sources
  - Medium blogs, company blogs
  - Known analysts

- ⭐⭐ (10 pts): New sources
  - Recently launched sites
  - Low authority but verified

- ⭐ (0 pts): Unverified or low quality
  - Marketing sites, content farms
  - Unknown sources

#### 3. Content Depth (20 points)

**Depth Indicators:**
- ⭐⭐⭐⭐⭐ (18-20 pts): Deep analysis
  - 1000+ words
  - Multiple perspectives
  - Data-driven insights
  - Expert quotes

- ⭐⭐⭐⭐ (15-17 pts): Good analysis
  - 500-1000 words
  - Clear arguments
  - Some data

- ⭐⭐⭐ (10-14 pts): Summary coverage
  - 200-500 words
  - Basic facts
  - Minimal analysis

- ⭐⭐ (5-9 pts): Brief mention
  - 100-200 words
  - Facts only

- ⭐ (0-4 points): Clickbait
  - < 100 words
  - No substance
  - Sensationalist

#### 4. Relevance (10 points)

**User Profile Matching:**
- Exact keyword match: 10 points
- Related sector match: 7 points
- Broad category match: 5 points
- No match: 0 points

**Sector Keywords:**
- Finance: 金融、股市、投资、基金、债券、财经
- Optical Modules: 光模块、CPO、硅光、中际旭创、新易盛
- New Energy: 光伏、储能、电池、电动车、碳酸锂
- AI Chips: GPU、AI芯片、算力、供电系统、寒武纪、海光
- AI Agents: OpenClaw、Skills、Claude Code、Agent
- AI Models: GPT、Claude、DeepSeek、LLM、RAG

---

## 🚫 Clickbait Detection Patterns

### Title Patterns

**High Risk (90% clickbait):**
- 震惊！
- 必看！
- 你不知道的...
- 刚刚曝光！
- 转发本文...
- 不看后悔！

**Medium Risk (50% clickbait):**
- 终于...
- 竟然...
- 没想到...
- 太可怕了...
- 重要通知

**Low Risk (<10% clickbait):**
- Statement of fact
- Clear topic indication
- Neutral tone

### Content Patterns

**Red Flags:**
- Excessive punctuation (!!!)
- All caps titles
- Emotional manipulation
- Vague promises
- Missing concrete information

---

## 🔗 Deduplication Algorithm

### Layer 1: Exact Duplicates

**Method:** Exact string matching

**Comparison Fields:**
- Title (normalized)
- URL
- Content hash (first 200 chars)

**Threshold:** 100% match

**Action:** Keep first occurrence, mark others as duplicates

### Layer 2: Semantic Similarity

**Method:** Cosine similarity on embeddings

**Process:**
1. Generate text embeddings (title + summary)
2. Calculate cosine similarity
3. Group items with similarity > 0.75

**Similarity Thresholds:**
- 0.90-1.00: Same story (duplicate)
- 0.75-0.90: Similar story (cluster)
- < 0.75: Different stories

**Action:**
- Keep highest quality item from cluster
- Mark others as similar

### Layer 3: Topic Clustering

**Method:** K-means clustering on keyword embeddings

**Process:**
1. Extract keywords from titles
2. Create keyword embeddings
3. Cluster by topic
4. Select representative from each cluster

**Cluster Size Limits:**
- Max items per cluster: 5
- Max clusters per topic: 3

**Action:**
- Show top 1-3 items from each cluster
- Mark count in cluster (e.g., "📊 5 similar stories")

---

## 📊 Quality Distribution

### Quality Categories

**Excellent (80-100 points):**
- Breaking news (<1 hour)
- High authority source
- Deep analysis
- Highly relevant

**Good (60-79 points):**
- Recent (today)
- Good authority source
- Good analysis
- Relevant

**Average (40-59 points):**
- Recent (this week)
- Medium authority
- Basic coverage
- Somewhat relevant

**Poor (0-39 points):**
- Old (>1 week)
- Low authority
- Clickbait/shallow
- Not relevant

### Filtering Rules

**Keep Only:**
- Excellent: Top 3
- Good: Top 5
- Average: Top 2 (if sector match)

**Discard:**
- Poor quality (any score)
- Duplicates (keep original)
- Similar stories (keep best quality)

---

## 🎯 Quality Thresholds by Profile

### General Profile
- Minimum score: 50 points
- Max items per sector: 3
- Total items: 8-12

### Finance Profile
- Minimum score: 60 points
- Max items per sector: 5
- Total items: 10-15

### Tech Profile
- Minimum score: 50 points
- Max items per sector: 3
- Total items: 8-12

### AI Daily Profile
- Minimum score: 55 points
- Max items per topic: 3
- Total items: 10-15

---

## 🛠️ Using the Quality Scripts

### Score Quality

```bash
python3 scripts/score_quality.py input.json \
  --output scored.json \
  --profile finance
```

**Output Format:**
```json
{
  "title": "新闻标题",
  "url": "https://...",
  "timestamp": "2026-03-12T08:00:00",
  "source": "wallstreetcn",
  "content": "新闻内容...",
  "quality_score": 75,
  "freshness_score": 40,
  "authority_score": 25,
  "depth_score": 15,
  "relevance_score": 8
}
```

### Deduplicate News

```bash
python3 scripts/dedupe_news.py input.json \
  --output deduped.json \
  --verbose
```

**Output:**
- `deduped.json`: Deduplicated news items
- Console output: Deduplication statistics

**Statistics:**
```json
{
  "input_count": 48,
  "exact_duplicates": 5,
  "semantic_similar": 8,
  "topic_clusters": 3,
  "final_count": 32
}
```

---

## 📈 Quality Metrics Dashboard

### Example Dashboard

```markdown
# Quality Report - 2026-03-12 08:00

## 📊 Fetch Statistics
- **Total Fetched**: 215 items
- **After Layer 1 (Freshness)**: 180 items
- **After Layer 2 (Dedupe)**: 48 items
- **After Layer 3 (Relevance)**: 12 items

## 🎯 Quality Distribution
- **Excellent (80-100)**: 3 items
- **Good (60-79)**: 5 items
- **Average (40-59)**: 4 items
- **Poor (0-39)**: 0 items (filtered)

## 🏆 Top Sources
1. 华尔街见闻: 8 items
2. Hacker News: 6 items
3. 36Kr: 5 items
4. GitHub: 4 items
5. 微博热搜: 3 items

## ⚠️ Filtered Out
- Clickbait: 25 items
- Duplicates: 142 items
- Low relevance: 36 items
```

---

## 🔧 Tuning Quality Parameters

Edit `scripts/score_quality.py` to adjust:

```python
# Freshness weight (default: 40)
FRESHNESS_WEIGHT = 40

# Authority weight (default: 30)
AUTHORITY_WEIGHT = 30

# Depth weight (default: 20)
DEPTH_WEIGHT = 20

# Relevance weight (default: 10)
RELEVANCE_WEIGHT = 10

# Similarity threshold (default: 0.75)
SIMILARITY_THRESHOLD = 0.75

# Minimum quality score (default: 50)
MIN_QUALITY_SCORE = 50
```

---

**Last Updated**: 2026-03-12
**Version**: 2.0
