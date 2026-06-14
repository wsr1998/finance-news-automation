# 财经资讯自动化

每天自动抓取国内外财经 RSS 资讯，生成 Markdown / JSON 日报。

## 快速开始

```bash
cd finance-news
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/main.py
```

输出目录：`data/YYYY-MM-DD.md` 与 `data/YYYY-MM-DD.json`

## 目录结构

```
finance-news/
├── config/sources.yaml   # RSS 源配置
├── src/
│   ├── fetcher.py        # 抓取逻辑
│   ├── reporter.py       # 生成日报
│   └── main.py           # 入口
└── data/                 # 每日输出（git 忽略）
```

## 自动化

### Cursor Automation（云端 + AI 摘要）

详见 [docs/CURSOR_AUTOMATION.md](docs/CURSOR_AUTOMATION.md)。

### 本机定时（launchd，工作日 8:00）

```bash
bash scripts/install_launchd.sh
```

## 扩展

- 在 `config/sources.yaml` 添加 RSS 源
- 需要 API 源（如财联社、Wind）可在 `fetcher.py` 增加对应 adapter
- 推送飞书/邮件：在 `main.py` 后追加 notifier 模块
