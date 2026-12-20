# 平台适配说明（Adapters）

这个技能有三种使用形态：

1. **Agent Skill（完整能力）**：平台支持 `SKILL.md` + 可运行 Python 时（ChatGPT / Codex、Claude Code / Claude.ai Skills、Cursor、Doubao 桌面 / 办公模式、Qwen Code、WorkBuddy 等）——直接导入 `film-stock-encyclopedia-skill.zip`。助手会自动加载 `SKILL.md` 并运行 `scripts/filmstock.py`，可精确检索、筛选、对比、推荐、查指南与文献。
2. **知识库 + 自定义指令（无脚本降级）**：ChatGPT Projects（旧版 Custom GPT 已停用，延期工作区除外）、Doubao 知识库、Gemini Gems、Kimi / Qwen（通义千问）/ Tencent Yuanbao（腾讯元宝）/ Zhipu Qingyan（智谱清言）等智能体——上传 `references/` 下 16 个 Markdown 文件，粘贴 `generic-knowledge-prompt.md`（或 ChatGPT 专用 `chatgpt-instructions.md`）。若平台限制文件数量，优先上传 3 个 `catalog-*.md` + 3 个 `films-*.md`，并把 `guides/` 合并后再传。
3. **纯聊天提示词**：没有文件上传能力时，把 `generic-knowledge-prompt.md` 当系统提示，但缺少资料时助手应明确说明未收录，不要假造数据。

> 语音条件：`INSTALL.md` 中列出的 AI 助手均支持双向语音对话；WorkBuddy 目前仅支持语音输入转文字，不计入该列表，但仍可按技能或知识库模式接入。

详细步骤见上级目录的 `INSTALL.md`。