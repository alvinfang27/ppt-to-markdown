# ppt-to-markdown

**简体中文** | [English](README_EN.md)

一个兼容 [Agent Skills](https://agentskills.io) 规范的技能（Skill），将 PowerPoint 文件（`.pptx` / `.ppt`）转换为干净的 Markdown，让任何 AI Agent 都能以文本形式阅读、总结、翻译或分析幻灯片内容。

支持 **Claude Code、OpenClaw、WorkBuddy、Cursor** 等所有支持 `SKILL.md` 约定的 Agent——或者任何能运行 Python 脚本的 Agent。

## 功能特性

- 将幻灯片转换为 Markdown：标题、列表、表格、演讲者备注
- 输出包含 `<!-- Slide number: N -->` 分页标记，方便 Agent 引用具体页码
- 默认剥离图片标签 / base64 数据（输出纯文本，节省 token）
- 自动清理多余空行
- 支持旧版 `.ppt` 格式（通过 LibreOffice 自动先转为 `.pptx`）

## 目录结构

```
ppt-to-markdown/
├── SKILL.md            # Agent 指令（元数据 + 工作流程）
├── requirements.txt    # Python 依赖
└── scripts/
    └── ppt_to_md.py    # 转换脚本（也可脱离 Agent 独立使用）
```

## 安装

### 作为 Agent Skill 安装

将本文件夹复制到你的 Agent 的 skills 目录：

| Agent | Skills 目录 |
|---|---|
| Claude Code | `~/.claude/skills/`（用户级）或 `.claude/skills/`（项目级） |
| WorkBuddy | `~/.workbuddy/skills/`（用户级）或 `.workbuddy/skills/`（项目级） |
| OpenClaw | 你的工作区 skills 目录 |

然后将 Python 依赖安装到你的 Agent 使用的解释器中：

```bash
pip install -r ppt-to-markdown/requirements.txt
```

### 独立使用（不依赖 Agent）

```bash
pip install "markitdown[pptx]"
python scripts/ppt_to_md.py slides.pptx -o slides.md
```

## 使用方法

```bash
# 转换并输出 .md 文件
python3 scripts/ppt_to_md.py "/path/to/slides.pptx" -o "/path/to/slides.md"

# 输出到 stdout
python3 scripts/ppt_to_md.py "/path/to/slides.pptx"

# 保留输出中的图片标签
python3 scripts/ppt_to_md.py slides.pptx --keep-images
```

**旧版 `.ppt` 文件**需要系统 `PATH` 上有 LibreOffice（`soffice`），脚本会先在临时目录将其转换为 `.pptx`。

**退出码：** `0` 成功 · `2` 输入文件错误 · `3` 缺少 `markitdown` 依赖

## 限制说明

- 仅提取文本内容：图表会转换为其文字/表格内容；纯视觉型幻灯片（截图、图解）几乎提取不出文字。
- 如幻灯片包含演讲者备注，会输出在 `### Notes:` 标题下。

## 许可证

MIT
