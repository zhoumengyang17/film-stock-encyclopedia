# 平台适配说明（Adapters）

这个技能有三种使用形态：

1. **Agent Skill（完整能力）**：平台支持 `SKILL.md` + 可运行 Python 时（Claude Code、Claude.ai Skills、豆包桌面/办公模式本地技能、Qwen Code、支持 Skills 的 WorkBuddy/Codex 等）——直接导入 `film-stock-encyclopedia-skill.zip`。助手会自动加载 `SKILL.md` 并运行 `scripts/filmstock.py`，可精确检索、筛选、对比、推荐、查指南与文献。
2. **知识库 + 自定义指令（无脚本降级）**：ChatGPT Custom GPT、通义千问智能体、豆包知识库、WorkBuddy 资料库等——上传 `references/` 下 16 个 Markdown 文件，粘贴 `generic-knowledge-prompt.md`（或 ChatGPT 专用 `chatgpt-custom-gpt-instructions.md`）。
3. **纯聊天提示词**：没有文件上传能力时，把 `generic-knowledge-prompt.md` 当系统提示，但缺少资料时助手应明确说明未收录，不要假造数据。

详细步骤见上级目录的 `INSTALL.md`。