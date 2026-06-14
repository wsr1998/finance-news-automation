# Cursor Automation 配置说明

仓库地址：https://github.com/wsr1998/finance-news-automation

## 一键创建（网页）

1. 打开 https://cursor.com/automations
2. 点击 **New Automation**
3. 按下方表格填写
4. 点击 **Run now** 测试
5. 确认无误后 **Activate**

## 配置表

| 字段 | 值 |
|------|-----|
| 名称 | 每日财经资讯 |
| 描述 | 工作日抓取国内外财经 RSS，生成中文摘要日报 |
| 触发器 | 定时 — 工作日 8:00（cron: `0 8 * * 1-5`） |
| 仓库 | `wsr1998/finance-news-automation`，分支 `main` |
| 工具 | 无需额外工具 |

## Instructions（复制粘贴）

```
你是财经资讯助手。每次运行请完成：

1. 进入 finance-news 目录
2. 创建虚拟环境并安装依赖（若尚未安装）：
   python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
3. 运行：python src/main.py
4. 读取 finance-news/data/ 目录下今天日期的 .md 文件（YYYY-MM-DD.md）
5. 用中文输出：
   - 今日共多少条资讯
   - 5 条最重要资讯（标题 + 一句话摘要 + 链接）
   - 国内 / 国际各 1 条值得关注的风险或机会
6. 若部分 RSS 源失败，列出失败源并说明

输出简洁，适合早上快速阅读。不要修改源代码，只运行脚本并总结结果。
```

## 前置条件

- Cursor **Pro** 或更高套餐
- [Billing](https://cursor.com/dashboard?tab=billing) 中开启 **On-Demand Usage**（Automations 要求）
- GitHub 仓库已推送（已完成）

## 本地备用方案

若云端 Automation 暂不可用，本机已可用 launchd 定时：

```bash
bash finance-news/scripts/install_launchd.sh
```
