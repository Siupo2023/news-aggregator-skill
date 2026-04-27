#!/usr/bin/env python3
"""
Email Sender for News Aggregator Skill

Sends HTML news reports via email using SMTP

Usage:
    python3 send_email.py --html <html_file> --subject "今日早报"
"""

import smtplib
import argparse
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formatdate
from pathlib import Path
import getpass


# Email configuration (可配置)
SMTP_CONFIG = {
    'qq': {
        'host': 'smtp.qq.com',
        'port': 587,
        'require_auth': True
    },
    'gmail': {
        'host': 'smtp.gmail.com',
        'port': 587,
        'require_auth': True
    },
    'outlook': {
        'host': 'smtp.office365.com',
        'port': 587,
        'require_auth': True
    }
}


def load_html_content(file_path):
    """Load HTML email content"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()


def send_email(
    html_content,
    subject,
    to_email,
    from_email=None,
    from_password=None,
    smtp_provider='qq'
):
    """
    Send HTML email via SMTP

    Args:
        html_content: HTML email content
        subject: Email subject
        to_email: Recipient email
        from_email: Sender email (default: use getpass.getuser())
        from_password: Sender password or app password
        smtp_provider: SMTP provider (qq/gmail/outlook)
    """

    config = SMTP_CONFIG.get(smtp_provider, SMTP_CONFIG['qq'])

    # 创建邮件
    msg = MIMEMultipart('alternative')
    msg['Subject'] = subject
    msg['From'] = from_email
    msg['To'] = to_email
    msg['Date'] = formatdate(localtime=True)

    # 添加 HTML 内容
    html_part = MIMEText(html_content, 'html', 'utf-8')
    msg.attach(html_part)

    # 发送邮件
    try:
        if config['require_auth']:
            # 使用 STARTTLS
            server = smtplib.SMTP(config['host'], config['port'])
            server.starttls()
            server.login(from_email, from_password)

            server.send_message(msg)
            server.quit()

            print(f"✅ Email sent to {to_email}")
            print(f"   Provider: {smtp_provider} ({config['host']})")
            return True
        else:
            # 不需要认证
            server = smtplib.SMTP(config['host'], config['port'])
            server.send_message(msg)
            server.quit()

            print(f"✅ Email sent to {to_email}")
            return True

    except Exception as e:
        print(f"❌ Failed to send email: {e}")
        print("\n💡 Tips:")
        if smtp_provider == 'qq':
            print("   - QQ邮箱需要开启SMTP服务")
            print("   - 需要使用'授权码'而非QQ密码")
            print("   - 获取授权码: QQ邮箱 → 设置 → 账户 → POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV服务")
        elif smtp_provider == 'gmail':
            print("   - Gmail需要开启'应用专用密码'")
            print("   - 设置路径: Google Account → Security → 2-Step Verification → App passwords")
        return False


def main():
    parser = argparse.ArgumentParser(description='Send news report via email')
    parser.add_argument('--html', required=True, help='HTML file to send')
    parser.add_argument('--subject', default='📰 新闻简报', help='Email subject')
    parser.add_argument('--to', default='sibylwly@qq.com', help='Recipient email')
    parser.add_argument('--from', help='Sender email (default: read from config)')
    parser.add_argument('--password', help='Email password or app password')
    parser.add_argument('--provider', default='qq', choices=['qq', 'gmail', 'outlook'],
                       help='SMTP provider')

    args = parser.parse_args()

    # Load HTML
    html_content = load_html_content(args.html)

    # Get credentials if not provided
    from_email = getattr(args, 'from')
    password = args.password

    if not from_email:
        from_email = input(f"请输入发件邮箱 ({args.provider}): ")

    if not password:
        password = getpass.getpass("请输入邮箱密码或授权码: ")

    # Send email
    success = send_email(
        html_content=html_content,
        subject=args.subject,
        to_email=args.to,
        from_email=from_email,
        from_password=password,
        smtp_provider=args.provider
    )

    if not success:
        exit(1)


if __name__ == '__main__':
    main()
