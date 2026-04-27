#!/bin/bash
# News Aggregator 邮件配置向导
# 安全地配置 QQ 邮箱授权码

CONFIG_DIR="$HOME/.claude/skills/news-aggregator"
CONFIG_FILE="$CONFIG_DIR/config.mail.env.local"
EMAIL_FROM="sibylwly@qq.com"

echo "📧 News Aggregator 邮件配置向导"
echo "================================"
echo ""
echo "此向导将帮助您配置 QQ 邮箱授权码"
echo ""

# 检查是否已配置
if [ -f "$CONFIG_FILE" ]; then
    echo "⚠️  检测到已存在的配置文件"
    read -p "是否重新配置？(y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "使用现有配置"
        exit 0
    fi
    rm "$CONFIG_FILE"
fi

echo "📋 获取 QQ 邮箱授权码步骤："
echo ""
echo "1. 登录 QQ Mail 网页版: https://mail.qq.com"
echo "2. 点击 设置 → 账户"
echo "3. 找到 'POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV服务'"
echo "4. 开启 'IMAP/SMTP服务' 或 'POP3/SMTP服务'"
echo "5. 点击 '生成授权码'"
echo "6. 通过短信验证后，会显示16位授权码"
echo ""

# 读取授权码
read -sp "请输入您的 QQ 邮箱授权码（16位）: " EMAIL_PASSWORD
echo ""

# 验证
if [ ${#EMAIL_PASSWORD} -lt 10 ]; then
    echo "❌ 授权码长度不足，应该是16位"
    exit 1
fi

# 创建配置文件
cat > "$CONFIG_FILE" <<EOF
# News Aggregator 邮件配置
# 生成时间: $(date +"%Y-%m-%d %H:%M:%S")

EMAIL_FROM=$EMAIL_FROM
EMAIL_PASSWORD=$EMAIL_PASSWORD
EMAIL_TO=$EMAIL_FROM
EMAIL_HOST=smtp.qq.com
EMAIL_PORT=587
EOF

# 设置权限（只有用户可读写）
chmod 600 "$CONFIG_FILE"

echo ""
echo "✅ 配置已保存到: $CONFIG_FILE"
echo "   文件权限: 600 (仅您可读写)"
echo ""
echo "🧪 测试配置..."
echo ""

# 测试配置
python3 "$CONFIG_DIR/scripts/email_config.py"

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 配置成功！"
    echo ""
    echo "现在可以使用以下命令发送早报到邮箱："
    echo "  ~/.claude/skills/news-aggregator/早报.sh --profile general --email"
    echo ""
else
    echo ""
    echo "❌ 配置验证失败，请检查授权码是否正确"
    rm "$CONFIG_FILE"
    exit 1
fi
