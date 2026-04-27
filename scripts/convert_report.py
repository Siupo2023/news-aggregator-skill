#!/usr/bin/env python3
"""
News Report Converter for News Aggregator Skill

Converts JSON reports to:
1. Markdown format (for Obsidian)
2. HTML format (for email)

Usage:
    python3 convert_report.py --input <json_file> --output-md <md_file> --output-html <html_file>
"""

import json
import argparse
from datetime import datetime
from pathlib import Path


def load_json_report(file_path):
    """Load JSON report file"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def convert_to_markdown(data, report_type="通用"):
    """Convert JSON report to Markdown format"""

    md_content = f"""# 📰 新闻简报 - {report_type} - {datetime.now().strftime('%Y年%m月%d日')}

> 📅 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
> 🤖 由 News Aggregator 自动生成

---

## 📊 报告统计

"""

    # 统计信息
    total_items = sum(len(items) for items in data.values())
    md_content += f"- **总条目数**: {total_items}\n"
    md_content += f"- **数据源数**: {len(data)}\n\n"

    # 按类别处理
    category_icons = {
        'global_scan': '🌍',
        'market_overview': '📈',
        'china_finance': '💰',
        'hn_ai': '🤖',
        'github_trending': '💻',
        'crypto': '₿'
    }

    category_names = {
        'global_scan': '全球扫描',
        'market_overview': '市场概览',
        'china_finance': '中国财经',
        'hn_ai': 'Hacker News AI',
        'github_trending': 'GitHub 热门',
        'crypto': '加密货币'
    }

    for category, items in data.items():
        if not items:
            continue

        icon = category_icons.get(category, '📋')
        name = category_names.get(category, category)

        md_content += f"\n## {icon} {name}\n\n"

        for item in items[:20]:  # 每类最多20条
            source = item.get('source', 'Unknown')
            title = item.get('title', '无标题')
            url = item.get('url', '')
            time_str = item.get('time', '')
            heat = item.get('heat', '')

            md_content += f"### [{source}] {title}\n\n"

            if time_str:
                md_content += f"**时间**: {time_str}  \n"
            if heat:
                md_content += f"**热度**: {heat}  \n"
            if url:
                md_content += f"**链接**: [{url}]({url})  \n"

            # 内容摘要
            content = item.get('content', '')
            if content and len(content) < 200:
                md_content += f"**摘要**: {content}  \n"

            md_content += "\n---\n\n"

    md_content += f"\n---\n\n*📝 本报告由 News Aggregator Skill 自动生成*\n"
    md_content += f"*🔗 [查看原始数据]({data.get('source_url', '')})*\n"

    return md_content


def convert_to_html(data, report_type="通用"):
    """Convert JSON report to HTML email format"""

    html_template = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>新闻简报 - {report_type}</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            background-color: white;
            border-radius: 8px;
            padding: 30px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #34495e;
            margin-top: 30px;
            border-left: 4px solid #3498db;
            padding-left: 10px;
        }}
        h3 {{
            color: #555;
            font-size: 16px;
            margin-top: 15px;
        }}
        .meta {{
            background-color: #ecf0f1;
            padding: 10px;
            border-radius: 4px;
            font-size: 14px;
            color: #7f8c8d;
        }}
        .stats {{
            display: flex;
            gap: 20px;
            margin: 20px 0;
        }}
        .stat-item {{
            background-color: #e8f4f8;
            padding: 10px 15px;
            border-radius: 4px;
            flex: 1;
            text-align: center;
        }}
        .stat-value {{
            font-size: 24px;
            font-weight: bold;
            color: #3498db;
        }}
        .stat-label {{
            font-size: 12px;
            color: #7f8c8d;
        }}
        .item {{
            margin: 15px 0;
            padding: 15px;
            background-color: #fafafa;
            border-radius: 4px;
            border-left: 3px solid #ddd;
        }}
        .item:hover {{
            background-color: #f0f0f0;
        }}
        .source {{
            display: inline-block;
            background-color: #3498db;
            color: white;
            padding: 2px 8px;
            border-radius: 3px;
            font-size: 12px;
            margin-right: 8px;
        }}
        .title {{
            font-size: 16px;
            font-weight: 500;
            color: #2c3e50;
            margin: 8px 0;
        }}
        .meta-info {{
            font-size: 12px;
            color: #7f8c8d;
            margin: 5px 0;
        }}
        .summary {{
            font-size: 14px;
            color: #555;
            margin-top: 8px;
            padding-top: 8px;
            border-top: 1px dashed #ddd;
        }}
        .footer {{
            text-align: center;
            margin-top: 30px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            font-size: 12px;
            color: #95a5a6;
        }}
        a {{
            color: #3498db;
            text-decoration: none;
        }}
        a:hover {{
            text-decoration: underline;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📰 新闻简报 - {report_type}</h1>

        <div class="meta">
            📅 {datetime.now().strftime('%Y年%m月%d日 %H:%M')} | 🤖 由 News Aggregator 自动生成
        </div>

        <div class="stats">
            <div class="stat-item">
                <div class="stat-value">{sum(len(items) for items in data.values())}</div>
                <div class="stat-label">总条目数</div>
            </div>
            <div class="stat-item">
                <div class="stat-value">{len(data)}</div>
                <div class="stat-label">数据源数</div>
            </div>
        </div>

"""

    category_icons = {
        'global_scan': '🌍',
        'market_overview': '📈',
        'china_finance': '💰',
        'hn_ai': '🤖',
        'github_trending': '💻',
        'crypto': '₿'
    }

    category_names = {
        'global_scan': '全球扫描',
        'market_overview': '市场概览',
        'china_finance': '中国财经',
        'hn_ai': 'Hacker News AI',
        'github_trending': 'GitHub 热门',
        'crypto': '加密货币'
    }

    for category, items in data.items():
        if not items:
            continue

        icon = category_icons.get(category, '📋')
        name = category_names.get(category, category)

        html_template += f'        <h2>{icon} {name}</h2>\n\n'

        for item in items[:20]:
            source = item.get('source', 'Unknown')
            title = item.get('title', '无标题')
            url = item.get('url', '')
            time_str = item.get('time', '')
            heat = item.get('heat', '')
            content = item.get('content', '')

            html_template += '        <div class="item">\n'
            html_template += f'            <span class="source">{source}</span>\n'
            html_template += f'            <div class="title">{title}</div>\n'

            if time_str or heat:
                html_template += '            <div class="meta-info">\n'
                if time_str:
                    html_template += f'                ⏰ {time_str}  \n'
                if heat:
                    html_template += f'                🔥 热度: {heat}  \n'
                html_template += '            </div>\n'

            if content and len(content) < 200:
                html_template += f'            <div class="summary">{content[:200]}...</div>\n'

            if url:
                html_template += f'            <div class="meta-info"><a href="{url}">查看原文 →</a></div>\n'

            html_template += '        </div>\n\n'

    html_template += f"""
        <div class="footer">
            <p>📝 本报告由 News Aggregator Skill 自动生成</p>
            <p>🔗 查看更多: <a href="https://github.com/your-repo">News Aggregator</a></p>
        </div>
    </div>
</body>
</html>
"""

    return html_template


def main():
    parser = argparse.ArgumentParser(description='Convert news report to Markdown/HTML')
    parser.add_argument('--input', required=True, help='Input JSON file path')
    parser.add_argument('--output-md', help='Output Markdown file path')
    parser.add_argument('--output-html', help='Output HTML file path')
    parser.add_argument('--type', default='通用', help='Report type (通用/财经)')

    args = parser.parse_args()

    # Load JSON
    data = load_json_report(args.input)

    # Convert to Markdown
    if args.output_md:
        md_content = convert_to_markdown(data, args.type)
        Path(args.output_md).parent.mkdir(parents=True, exist_ok=True)
        with open(args.output_md, 'w', encoding='utf-8') as f:
            f.write(md_content)
        print(f"✅ Markdown saved to: {args.output_md}")

    # Convert to HTML
    if args.output_html:
        html_content = convert_to_html(data, args.type)
        Path(args.output_html).parent.mkdir(parents=True, exist_ok=True)
        with open(args.output_html, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"✅ HTML saved to: {args.output_html}")


if __name__ == '__main__':
    main()
