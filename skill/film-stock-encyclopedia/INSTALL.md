# 安装与语音使用说明

`film-stock-encyclopedia` 是一个通用 **Agent Skill**：根目录有 `SKILL.md`，自带 410 款胶卷数据、检索脚本（纯 Python 3 标准库）与离线参考文档。任何支持 Agent Skills（`SKILL.md`）的助手都能直接导入；不支持执行脚本的平台可以退化为“知识库 + 指令”模式。

> **收录条件：** 下面列出的常用 AI 助手均支持**双向语音对话**（你可以说话提问，助手用语音回答），按首字母排序。只支持语音输入转文字、不能语音回应的工具不计入主列表；WorkBuddy 的情况见文末附注。
>
> 压缩包解压后应保留顶层文件夹 `film-stock-encyclopedia/`，其中直接包含 `SKILL.md`、`scripts/`、`data/`、`references/`、`adapters/`。

## 0. 30 秒自检（任何平台通用）

```bash
cd film-stock-encyclopedia
python3 scripts/filmstock.py stats
python3 scripts/filmstock.py show "Portra 400" --format 135
```

Windows 把 `python3` 换成 `python`。看到 410 款统计和 Portra 400 详情即说明数据与脚本正常。脚本不需要联网，不需要 `pip install`。

## 1. ChatGPT

> 说明：ChatGPT Custom GPT 已于 2026-12-11 停用，Custom GPT 语音也同日结束；只有获准延期的 Enterprise / FedRAMP 工作区仍可使用旧版。当前请用 **Projects / Plugins** 接入资料，用 ChatGPT 主应用的 **Voice / Live** 语音对话。

**A. 支持 Agent Skills / 代码执行的 ChatGPT / Codex 客户端**

在客户端的 Skills / Plugins 入口上传 `film-stock-encyclopedia-skill.zip`；若使用 Codex CLI，可解压到 `~/.codex/skills/film-stock-encyclopedia/`（以你本机版本显示的 skills 目录为准）。在 Work / Codex 中打开该技能或项目上下文后，可用 Voice 口述任务，并运行 `scripts/filmstock.py` 获取精确结果。

**B. ChatGPT Projects + Voice（网页 / 桌面 / 手机通用，推荐）**

1. 在 ChatGPT 中新建一个 **Project**。
2. 打开 `adapters/chatgpt-instructions.md`，全文粘贴到 **Project settings → Instructions**。
3. 在 Project sources 上传 `references/` 里的 16 个 Markdown 文件（3 个 `catalog-*.md`、3 个 `films-*.md`、`guides/` 下 10 个 `.md`）。Projects 单个项目的文件上限：Free 5、Go/Plus 25、Pro/Business/Enterprise/Edu 40；Free 用户请优先上传 3 个 `films-*.md`，并把 `catalog-*.md` 与 `guides/` 各合并成 1 个文件后再传。
4. 在该 Project 中新建 Chat 或 Work 对话，点击 **Voice / Live** 图标即可口述提问：“富士 100 彩色负片和业务卷有什么区别？”。
5. 知识库模式不运行 Python，靠 `catalog-*.md` 定位 + `films-*.md` / `guides/` 作答；精确全文查询建议用方式 A。

## 2. Claude

**Claude Code（终端）**

```bash
mkdir -p ~/.claude/skills
unzip film-stock-encyclopedia-skill.zip -d ~/.claude/skills/
# 或只给当前项目使用：解压到 <项目>/.claude/skills/
```

重启或新开会话，问“HP5 推两档怎么冲？”即可触发。技能带脚本时 Claude Code 会直接运行 `scripts/filmstock.py`。

**Claude.ai / Claude 桌面 App**

1. 打开 Settings → Capabilities（或 Skills）→ Upload skill，选择 `film-stock-encyclopedia-skill.zip`。
2. 确认技能开关为开启，并在支持的客户端启用代码执行（Code execution / Analysis），这样 Claude 才能运行 `scripts/filmstock.py`。
3. Claude 支持 Voice mode（移动端、桌面、网页均可语音对话）；打开语音对话，直接问：“阴天拍人像推荐哪款在产彩负？”或“Velvia 50 和 Provia 100F 怎么选？”。

如果关闭代码执行，Claude 仍可读取 `references/` 中的人读文件（知识降级模式，见第 6 节），但完整字段查询不如脚本精确。

## 3. Doubao（豆包）

**方式 A：本地技能目录（推荐，脚本完整可用）**

把整个 `film-stock-encyclopedia` 文件夹放进本机用户技能目录之一（不同版本读取顺序可能不同）：

- `C:\Users\<用户名>\.agents\skills\film-stock-encyclopedia\`
- 或 `C:\Users\<用户名>\Doubao\skills\film-stock-encyclopedia\`

然后**新开一个对话**，用文字或语音问：“富士100彩色负片怎么样？”、“用胶卷百科对比一下 Portra 400 和 Ultramax 400”。助手会根据 `SKILL.md` 的触发描述自动加载技能并运行脚本。

**方式 B：客户端有“导入技能/插件”入口**

直接上传 `film-stock-encyclopedia-skill.zip`（保持 zip 内顶层文件夹），按界面提示启用。

**方式 C：只支持知识/附件的语音对话**

将 `references/` 下的 16 个 Markdown 文件加入知识库或对话附件，并把 `adapters/generic-knowledge-prompt.md` 粘贴到系统提示/智能体指令里（无脚本模式，见第 6 节）。

> 手机端语音通话能否直接调用本地技能，取决于当前豆包 App 版本是否开放本地 Skills；桌面版/办公模式验证通过后，同一账号支持的客户端会同步可用（以平台实际版本为准）。

## 4. Qwen（通义千问）

**Qwen Code 等支持 Agent Skills 的客户端**

把 `film-stock-encyclopedia` 文件夹解压到用户技能目录（常见为 `~/.qwen/skills/film-stock-encyclopedia/`，以你的版本显示为准），新会话即可自动触发并运行 Python 脚本。

**千问 App / Web 智能体**

1. 新建智能体（或知识库问答），把 `adapters/generic-knowledge-prompt.md` 粘贴到角色/指令。
2. 在知识/资料中上传 `references/` 下 16 个 Markdown 文件（至少上传 3 个 `catalog-*.md` + 3 个 `films-*.md` + `guides/`）。
3. 千问 App 已支持语音通话；发布智能体后，在语音对话中选择该智能体，直接提问：“120 中画幅有哪些在产反转片？”、“推荐一个便宜的黑白扫街卷”。

若千问客户端版本支持导入技能 zip，则直接导入 `film-stock-encyclopedia-skill.zip` 即可获得脚本能力。

## 5. 其他支持双向语音对话的常用 AI（按首字母排序）

不同平台的自定义智能体、知识库和技能入口会随版本变化；语音入口与知识库可能是不同模块，请先把技能或参考文件配置到账号/智能体，再在支持语音的对话入口中使用。通用接法：

- **支持 Agent Skills 或可运行 Python 的客户端**：导入 `film-stock-encyclopedia-skill.zip` 或解压到技能目录，获得完整脚本能力。
- **支持自定义智能体 / 知识库**：把 `adapters/generic-knowledge-prompt.md` 粘贴到指令，并上传 `references/` 下的参考文件；若平台限制文件数量，优先上传 3 个 `catalog-*.md` + 3 个 `films-*.md`，再把 `guides/` 合并成一个文件上传。
- **只支持单次附件或自定义指令**：每次对话上传当前问题相关分册的 `catalog-*.md` + `films-*.md`（以及需要的 `guides/`），并粘贴通用提示词。

| 助手 | 语音对话 | 推荐接入方式 |
| --- | --- | --- |
| **Copilot** | 支持（Copilot Voice） | 在支持 Agent Skills / 自定义代理的 Microsoft Copilot 或 Copilot Studio 中导入 zip 或配置指令与知识；消费版入口以页面实际显示为准。 |
| **Cursor** | 支持（Agents Window / IDE / Web / iOS 的语音聊天） | 支持 Agent Skills / 项目规则的版本可导入 zip 或放入项目技能目录；也可把通用提示词写入 Rules，并把相关 `references/` 文件加入上下文后，在带技能/资料的对话中使用语音聊天。 |
| **DeepSeek** | 支持（DeepSeek 语音助手） | 普通对话若没有持久知识库，可每次上传相关 `references/` 并粘贴通用提示词；支持自定义智能体 / API 的平台可按知识库模式配置。 |
| **ERNIE Bot（文心 / 文心一言）** | 支持（文心 App 语音 / 视频通话） | 在文心智能体平台创建智能体，粘贴通用提示词并上传 `references/`（16 个 md，或按平台数量限制合并上传）。 |
| **Gemini** | 支持（Gemini Live） | 在 Gemini Gems 中粘贴 `adapters/generic-knowledge-prompt.md` 并上传参考文件；若文件数上限不足 16，优先上传 3 个 catalog + 3 个 films，并把 guides 合并成一个文件。支持 Skills 的客户端可导入 zip。 |
| **Grok** | 支持（Grok Voice Mode） | 普通对话不支持持久知识库时，每次对话上传相关 `references/` 文件并粘贴通用提示词；支持自定义指令 / 知识库的入口按其实际功能配置。 |
| **iFlytek Spark（讯飞星火）** | 支持（讯飞星火语音 / 视频通话） | 在讯飞星火智能体 / 知识库中粘贴通用提示词并上传 `references/`；文件数受限时合并 guides 或优先上传对应分册文件。 |
| **Kimi** | 支持（App「打电话」实时语音） | 在 Kimi 智能体 / 知识库功能中粘贴通用提示词并上传 `references/`；仅普通对话时每次上传当前分册的 catalog + films。 |
| **Perplexity** | 支持（Voice mode） | 支持自定义 Space / 助手或附件时，上传相关参考文件并粘贴通用提示词；若只能联网问答，本离线资料无法完整加载，建议改用知识库或脚本模式平台。 |
| **Tencent Yuanbao（腾讯元宝）** | 支持（元宝语音通话） | 在腾讯元宝智能体中粘贴通用提示词并上传 `references/`，发布后在语音 / 文字对话中选择该智能体提问。 |
| **Zhipu Qingyan（智谱清言）** | 支持（清言语音 / 视频通话） | 在智谱清言智能体中粘贴通用提示词并上传 `references/`；支持工具调用 / 代码执行的版本可改为导入 zip。 |

## 6. 知识降级模式（无脚本平台通用）

适配文件：`adapters/generic-knowledge-prompt.md`；知识文件（共 16 个）：

- `references/catalog-135.md`、`catalog-120.md`、`catalog-large-format.md`
- `references/films-135.md`、`films-120.md`、`films-large-format.md`
- `references/guides/00-reading-guide.md` ～ `09-sources.md`

工作流程：先在 `catalog-*.md` 查 ID 与名称 → 在对应 `films-*.md` 按 `**ID:**` 或标题读详情 → 概念题查 `guides/` → 克制作答，未收录就说明未收录。

## 7. 附：WorkBuddy（仅语音输入，不计入双向语音对话列表）

WorkBuddy 官方文档目前只记录**语音输入**（按麦克风说话，转成文字后填入任务框发起任务），未见语音回复或实时语音通话能力，因此不列入上面的“支持双向语音对话”清单；但它的技能/资料库仍可加载本技能：

- 在 WorkBuddy 的 Skills / 技能管理界面导入 `film-stock-encyclopedia-skill.zip`，或把 `film-stock-encyclopedia/` 解压到它的用户技能目录（以当前版本设置页显示的路径为准）。
- WorkBuddy 本地执行 Python 时，`scripts/filmstock.py` 可直接调用，得到完整字段与精确筛选结果。
- 如果当前版本只有“资料库/附件”而不能运行脚本：上传 `references/` 下 16 个 Markdown 文件，粘贴 `adapters/generic-knowledge-prompt.md` 作为指令，按知识降级模式使用（见第 6 节）。

## 8. 语音使用示例

直接照着说，助手会自动选择 `show / compare / recommend / search / guide`：

- “富士 100 的彩色负片怎么样？普通版和业务卷有什么区别？”
- “Portra 400 和 Ultramax 400 阴天人像怎么选？”
- “推荐几款在产的 120 反转片。”
- “HP5 怎么测光、怎么冲？能推几档？”
- “黑白 400 度，想要颗粒粗一点、便宜一点的，有什么？”
- “倒易律失效是什么？夜景长曝光怎么补偿？”
- “C-41 可以自己冲吗？”
- “大画幅 4×5 皮腔延长怎么算曝光补偿？”

## 9. 常见问题

- **支持哪些 AI 助手**：仅收录支持双向语音对话的常用助手（按首字母）：ChatGPT、Claude、Copilot、Cursor、DeepSeek、Doubao（豆包）、ERNIE Bot（文心 / 文心一言）、Gemini、Grok、iFlytek Spark（讯飞星火）、Kimi、Perplexity、Qwen（通义千问）、Tencent Yuanbao（腾讯元宝）、Zhipu Qingyan（智谱清言）。接入方式取决于该平台是否支持 Agent Skills、自定义知识库 / 指令或附件；语音与知识库入口是否联动以平台当前版本为准。
- **为什么没有 WorkBuddy**：官方文档目前只显示语音输入转文字，没有双向语音对话，故不列入主清单；需要时仍可按第 7 节接入技能或资料库。
- **为什么没有 Custom GPT**：Custom GPT 已于 2026-12-11 停用，Custom GPT 语音也同日结束；ChatGPT 请改用 Projects / Plugins 和主应用 Voice / Live。
- **提示找不到命令 / Python**：确认已解压整个文件夹，使用 `python`（Windows）或 `python3`（macOS/Linux），并 `cd` 到包含 `SKILL.md` 的目录。
- **搜索“富士100”出来好几款**：这是正常的歧义提示；说“普通版 Fujicolor 100”或“业务卷 Industrial 100”即可锁定。
- **数据是实时的吗**：不是。数据核对到 2026-12-21，价格/库存需以经销商为准。
- **能离线用吗**：能。脚本与数据都在本地，不联网即可查询全部 410 款和三册通用指南。