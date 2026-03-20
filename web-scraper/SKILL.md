---
name: web-scraper
description: 网页数据抓取与社交媒体热门话题监控。用于抓取小红书和微博等平台的 trending topics、热搜数据，支持 Playwright 浏览器自动化，可自定义关键词监控。Activate when user needs to crawl web data, monitor social media trends, fetch hot topics from Xiaohongshu/Weibo, or track specific keywords on social platforms.
---

# 网页数据抓取技能

用于抓取社交媒体平台的热门话题数据，支持小红书、微博等平台的热搜监控。已集成 Playwright 浏览器自动化，可绕过部分反爬限制。

## 功能

- 📕 抓取小红书热搜榜 (Playwright 浏览器自动化)
- 📱 抓取微博热搜榜
- 🎯 按关键词筛选零食/山楂/膨化等特定话题
- 📊 生成可读性报告
- 💾 自动保存每日监控结果

## 使用方法

### 1. 单次抓取

运行主监控脚本：

```bash
python3 web-scraper/scripts/monitor_snack_trends.py
```

### 2. 单独抓取某个平台

**小红书 (Playwright):**
```bash
python3 web-scraper/scripts/fetch_xiaohongshu_playwright.py 山楂 薯片 零食
```

**微博：**
```bash
python3 web-scraper/scripts/fetch_weibo.py 山楂 薯片 零食
```

### 3. 设置定时监控

使用 OpenClaw cron 设置每日自动抓取：

```bash
openclaw cron add --name "零食话题监控" \
  --schedule "0 9 * * *" \
  --command "python3 /root/.openclaw/workspace/web-scraper/scripts/monitor_snack_trends.py"
```

## 输出说明

抓取结果保存在 `monitoring_results/snack_trends_YYYY-MM-DD.json`，包含：

- 抓取时间戳
- 各平台热搜列表（排名、关键词、热度值）
- 关键词搜索结果摘要
- 搜索链接（用于进一步人工查看）

## 技术架构

### Playwright 浏览器自动化

小红书有严格的反爬机制，使用 Playwright 模拟真实浏览器行为：

- 启动 headless Chromium 浏览器
- 设置真实 User-Agent 和视口大小
- 注入反检测脚本绕过 webdriver 检测
- 访问页面并提取数据

### 浏览器安装

如果浏览器未安装，运行：

```bash
playwright install chromium
```

浏览器将自动下载到 `~/.cache/ms-playwright/` 目录。

## 监控范围

默认监控以下关键词：

**山楂类：**
- 山楂、山楂片、山楂糕、山楂条、糖葫芦、山楂干、山楂球

**膨化类：**
- 薯片、虾条、爆米花、玉米片、薯条、虾片、饼干、威化

**场景词：**
- 膨化食品、零食、追剧零食、办公室零食

**品牌词：**
- 乐事、旺旺、好丽友、卫龙、三只松鼠、良品铺子

## 平台状态

| 平台 | 状态 | 技术方案 | 说明 |
|------|------|----------|------|
| 小红书 | ✅ 正常 | Playwright 浏览器自动化 | 可获取页面数据 |
| 微博 | ✅ 正常 | 公开 API | 可获取热搜数据 |

## 注意事项

1. **首次运行较慢**：Playwright 需要启动浏览器，首次运行可能需要 10-20 秒
2. **内存占用**：浏览器自动化需要较多内存，建议至少 2GB 可用内存
3. **反爬风险**：频繁抓取可能导致 IP 被限，建议设置合理的抓取间隔

## 扩展建议

如需更强大的抓取能力：
- 接入小红书官方开放平台 API
- 使用代理 IP 池避免被封
- 集成更多平台（抖音、快手等）
- 添加数据持久化（数据库）和可视化看板
