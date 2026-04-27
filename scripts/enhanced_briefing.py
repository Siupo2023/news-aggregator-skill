#!/usr/bin/env python3
"""
Enhanced Daily Briefing for News Aggregator Skill

Features:
1. Fetch news from multiple sources
2. Convert to Markdown (for Obsidian)
3. Convert to HTML (for email)
4. Send email notification
5. Save to Obsidian vault

Usage:
    python3 enhanced_briefing.py --profile general --obsidian ~/Documents/Vault --email
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path
from datetime import datetime


# 配置
DEFAULT_OBSIDIAN_VAULT = "~/Documents/ObsidianVault"  # 默认值，会被命令行参数覆盖
DEFAULT_EMAIL = "sibylwly@qq.com"


def run_fetch_news(profile):
    """运行原有的新闻获取脚本"""
    print(f"🔄 获取新闻 (profile: {profile})...")

    script_dir = Path(__file__).parent.parent / "scripts" / "news-aggregator-skill" / "scripts"
    fetch_script = script_dir / "daily_briefing.py"

    if not fetch_script.exists():
        print(f"❌ 找不到脚本: {fetch_script}")
        return None

    try:
        result = subprocess.run(
            [sys.executable, str(fetch_script), "--profile", profile],
            capture_output=True,
            text=True,
            timeout=120
        )

        if result.returncode == 0:
            print("✅ 新闻获取成功")
            # 返回报告目录
            report_dir = Path.home() / ".openclaw/skills/news-aggregator-skill/reports" / datetime.now().strftime("%Y-%m-%d")
            return report_dir
        else:
            print(f"❌ 新闻获取失败: {result.stderr}")
            return None

    except subprocess.TimeoutExpired:
        print("❌ 新闻获取超时")
        return None
    except Exception as e:
        print(f"❌ 新闻获取出错: {e}")
        return None


def convert_reports(report_dir, profile):
    """转换 JSON 报告为 Markdown 和 HTML"""
    print("🔄 转换报告格式...")

    convert_script = Path(__file__).parent / "convert_report.py"
    reports = []

    # 查找 JSON 报告文件
    json_files = list(report_dir.glob("*_unified.json"))

    for json_file in json_files:
        report_type = "通用" if "general" in json_file.name else "财经"

        # 生成输出文件名
        date_str = datetime.now().strftime("%Y%m%d")
        md_file = report_dir / f"{date_str}_{report_type}_早报.md"
        html_file = report_dir / f"{date_str}_{report_type}_早报.html"

        # 转换
        try:
            subprocess.run(
                [sys.executable, str(convert_script),
                 "--input", str(json_file),
                 "--output-md", str(md_file),
                 "--output-html", str(html_file),
                 "--type", report_type],
                check=True,
                capture_output=True
            )

            reports.append({
                'type': report_type,
                'md': md_file,
                'html': html_file
            })

            print(f"  ✅ {report_type}报告转换完成")

        except subprocess.CalledProcessError as e:
            print(f"  ❌ {report_type}报告转换失败: {e}")

    return reports


def save_to_obsidian(md_file, obsidian_vault, report_type):
    """保存 Markdown 报告到 Obsidian vault"""
    print("🔄 保存到 Obsidian...")

    vault_path = Path(obsidian_vault).expanduser()

    # 创建新闻目录
    news_dir = vault_path / "新闻简报"
    news_dir.mkdir(parents=True, exist_ok=True)

    # 目标文件
    date_str = datetime.now().strftime("%Y-%m-%d")
    target_file = news_dir / f"{date_str} {report_type}早报.md"

    # 复制文件
    try:
        import shutil
        shutil.copy2(md_file, target_file)
        print(f"  ✅ 已保存到: {target_file}")
        return True
    except Exception as e:
        print(f"  ❌ 保存失败: {e}")
        return False


def send_email(html_file, report_type, recipient_email):
    """发送 HTML 邮件"""
    print("🔄 发送邮件...")

    send_script = Path(__file__).parent / "send_email.py"

    subject = f"📰 {report_type}早报 - {datetime.now().strftime('%Y年%m月%d日')}"

    try:
        # 检查是否已配置密码
        # 这里需要用户提供邮箱密码或授权码
        print(f"  ⚠️  需要邮箱授权码才能发送邮件")
        print(f"  📧 目标邮箱: {recipient_email}")
        print(f"  📋 主题: {subject}")
        print(f"  💡 请手动运行以下命令发送邮件:")
        print(f"     python3 {send_script} --html {html_file} --subject '{subject}' --to {recipient_email}")
        return False

    except Exception as e:
        print(f"  ❌ 邮件发送失败: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description='Enhanced Daily Briefing with Obsidian & Email')
    parser.add_argument('--profile', default='general', choices=['general', 'finance', 'tech', 'ai_daily'],
                       help='News profile')
    parser.add_argument('--obsidian', help='Obsidian vault path (default: use env or config)')
    parser.add_argument('--email', action='store_true', help='Send email notification')
    parser.add_argument('--to', default=DEFAULT_EMAIL, help='Recipient email address')

    args = parser.parse_args()

    print("=" * 60)
    print("📰 News Aggregator - Enhanced Daily Briefing")
    print("=" * 60)

    # Step 1: 获取新闻
    report_dir = run_fetch_news(args.profile)
    if not report_dir:
        print("❌ 无法获取新闻报告")
        return 1

    # Step 2: 转换格式
    reports = convert_reports(report_dir, args.profile)
    if not reports:
        print("❌ 没有生成任何报告")
        return 1

    # Step 3: 保存到 Obsidian
    if args.obsidian:
        for report in reports:
            save_to_obsidian(report['md'], args.obsidian, report['type'])

    # Step 4: 发送邮件
    if args.email:
        for report in reports:
            send_email(report['html'], report['type'], args.to)

    print("\n" + "=" * 60)
    print("✅ 早报生成完成!")
    print(f"📁 报告目录: {report_dir}")
    print("=" * 60)

    return 0


if __name__ == '__main__':
    sys.exit(main())
