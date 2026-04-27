#!/bin/bash
# News Aggregator - 一键生成早报
# 自动保存到 Obsidian 并可选发送邮件

CONFIG_DIR="$HOME/.claude/skills/news-aggregator"
OBSIDIAN_VAULT="$HOME/Library/CloudStorage/GoogleDrive-fongsiupo2025@gmail.com/其他计算机/我的 Mac/Documents/7up-2025/"
EMAIL_RECIPIENT="sibylwly@qq.com"

# 默认配置
PROFILE="general"
SEND_EMAIL=false

# 解析参数
while [[ $# -gt 0 ]]; do
    case $1 in
        --profile)
            PROFILE="$2"
            shift 2
            ;;
        --email)
            SEND_EMAIL=true
            shift
            ;;
        --help)
            echo "用法: $0 [选项]"
            echo ""
            echo "选项:"
            echo "  --profile <类型>   早报类型 (general/finance/tech/ai_daily)"
            echo "  --email           发送邮件到邮箱"
            echo "  --help            显示帮助"
            echo ""
            echo "示例:"
            echo "  $0 --profile general              # 默认早报"
            echo "  $0 --profile finance --email      # 财经早报 + 邮件"
            echo "  $0 --profile tech                 # 科技早报"
            exit 0
            ;;
        *)
            echo "未知选项: $1"
            echo "使用 --help 查看帮助"
            exit 1
            ;;
    esac
done

echo "📰 News Aggregator - 早报生成"
echo "================================"
echo "类型: $PROFILE"
echo "Obsidian: $OBSIDIAN_VAULT"
if [ "$SEND_EMAIL" = true ]; then
    echo "邮件: $EMAIL_RECIPIENT ✅"
else
    echo "邮件: 关闭"
fi
echo ""

# 构建命令
CMD="python3 $CONFIG_DIR/scripts/enhanced_briefing.py --profile $PROFILE --obsidian \"$OBSIDIAN_VAULT\""

if [ "$SEND_EMAIL" = true ]; then
    CMD="$CMD --email --to $EMAIL_RECIPIENT"
fi

# 执行
echo "开始生成..."
eval $CMD

echo ""
echo "✅ 完成！"
