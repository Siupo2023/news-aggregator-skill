#!/usr/bin/env python3
"""
Secure email configuration loader for News Aggregator

Loads email credentials from environment variables or .env file
"""

import os
import sys
from pathlib import Path


def load_email_config(config_dir=None):
    """
    Load email configuration from environment or .env file

    Returns:
        dict: Email configuration with keys: from_email, password, to_email, host, port
    """
    # Try to load from .env file
    env_files = [
        Path(config_dir) / "config.mail.env.local" if config_dir else None,
        Path.home() / ".claude" / "skills" / "news-aggregator" / "config.mail.env.local",
        Path.home() / ".claude" / "skills" / "news-aggregator" / "config.mail.env",
    ]

    config = {}

    # Load from .env file if exists
    for env_file in env_files:
        if env_file and env_file.exists():
            with open(env_file, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#') and '=' in line:
                        key, value = line.split('=', 1)
                        config[key.strip()] = value.strip().strip('"\'')
            break

    # Override with environment variables
    config.update({
        'from_email': os.getenv('EMAIL_FROM', config.get('EMAIL_FROM', '')),
        'password': os.getenv('EMAIL_PASSWORD', config.get('EMAIL_PASSWORD', '')),
        'to_email': os.getenv('EMAIL_TO', config.get('EMAIL_TO', 'sibylwly@qq.com')),
        'host': os.getenv('EMAIL_HOST', config.get('EMAIL_HOST', 'smtp.qq.com')),
        'port': int(os.getenv('EMAIL_PORT', config.get('EMAIL_PORT', '587'))),
    })

    return config


def validate_config(config):
    """Validate email configuration"""
    errors = []

    if not config.get('from_email'):
        errors.append("缺少发件邮箱 (EMAIL_FROM)")
    if not config.get('password'):
        errors.append("缺少授权码 (EMAIL_PASSWORD)")
    if '@' not in config.get('from_email', ''):
        errors.append("发件邮箱格式不正确")
    if len(config.get('password', '')) < 10:
        errors.append("授权码长度不足（应为16位）")

    return errors


if __name__ == '__main__':
    config = load_email_config()
    errors = validate_config(config)

    if errors:
        print("❌ 邮件配置错误：")
        for error in errors:
            print(f"   - {error}")
        print("\n💡 请配置 config.mail.env.local 文件")
        sys.exit(1)
    else:
        print("✅ 邮件配置正确")
        print(f"   发件: {config['from_email']}")
        print(f"   收件: {config['to_email']}")
