# News Aggregator Configuration

## Obsidian Integration

**Obsidian Vault Path**: 请填写您的 Obsidian vault 完整路径

例如:
- macOS: `/Users/sibyl/Documents/ObsidianVault`
- 或: `~/Documents/知识库`
- 或: `~/Library/Mobile Documents/iCloud~md~obsidian/Documents/MyVault`

配置后，早报会自动保存到 `新闻简报/` 子目录

## Email Configuration

**Recipient Email**: sibylwly@qq.com

**SMTP Settings for QQ Mail**:

1. **开启 SMTP 服务**:
   - 登录 QQ Mail 网页版
   - 进入 设置 → 账户
   - 找到 "POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV服务"
   - 开启 "IMAP/SMTP服务" 或 "POP3/SMTP服务"

2. **获取授权码**:
   - 点击"生成授权码"
   - 通过短信验证
   - 保存生成的授权码（16位字符）

3. **发送邮件命令**:
   ```bash
   python3 scripts/send_email.py \
       --html report.html \
       --subject "今日早报" \
       --to sibylwly@qq.com \
       --from your@qq.com \
       --password "你的授权码"
   ```

## 其他邮箱服务商

### Gmail
- SMTP: `smtp.gmail.com:587`
- 需要"应用专用密码"
- 获取方式: Google Account → Security → 2-Step Verification → App passwords

### Outlook
- SMTP: `smtp.office365.com:587`
- 使用常规密码即可

## 快速开始

1. **获取今天的早报**:
   ```bash
   python3 scripts/enhanced_briefing.py --profile general
   ```

2. **保存到 Obsidian + 发送邮件**:
   ```bash
   python3 scripts/enhanced_briefing.py \
       --profile general \
       --obsidian ~/Documents/Vault \
       --email
   ```

3. **只转换现有报告**:
   ```bash
   python3 scripts/convert_report.py \
       --input reports/2026-03-12/general_briefing_unified.json \
       --output-md today.md \
       --output-html today.html
   ```
