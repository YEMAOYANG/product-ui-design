# 本地兼容性 / Local compatibility

三种工具可共用同一份 [`SKILL.md`](../skills/product-ui-design/SKILL.md)。选一个安装范围，把整个 `skills/product-ui-design/` 目录放到对应位置，保留 `references/` 和 `scripts/`。下表依据官方文档列出默认路径，尚未逐个平台实测。

All three tools use the same [`SKILL.md`](../skills/product-ui-design/SKILL.md). Choose one scope and copy the full `skills/product-ui-design/` folder, including `references/` and `scripts/`. The defaults below come from vendor documentation. End-to-end testing on each host is pending.

| 工具 / Host | 个人 / User | 项目 / Project | 手动使用 / Manual use |
| --- | --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/product-ui-design/` | `.agents/skills/product-ui-design/` | CLI / IDE · `$product-ui-design` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/product-ui-design/` | `.claude/skills/product-ui-design/` | `/product-ui-design` |
| [Google Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/product-ui-design/` | `.agents/skills/product-ui-design/` | CLI · `/product-ui-design` |

`~` 表示用户主目录。Codex 与 Antigravity 在同一项目中只需安装一次。Antigravity 的个人路径适用于 IDE 和 CLI。IDE 可在 **Customizations** 中查看技能，再在对话中点名使用。CLI 可用 `/skills reload` 刷新。

`~` means your home directory. Codex and Antigravity share one project copy. The Antigravity user path works for both IDE and CLI. Check **Customizations** in the IDE and mention the skill by name in chat. In the CLI, refresh with `/skills reload`.

已有 `~/.codex/skills/product-ui-design/` 时，请先检查旧副本，避免 Codex 同时列出两个版本。Antigravity 也可发现 `~/.agents/skills/` 中的技能，同名时优先使用 `~/.gemini/config/skills/` 中的版本。

Check for a legacy copy at `~/.codex/skills/product-ui-design/` to avoid duplicate entries in Codex. Antigravity can also discover `~/.agents/skills/` and prefers its own `~/.gemini/config/skills/` for matching names.

## 规则文件 / Instruction files

本仓库的全局规则自动合并仅支持 Codex。其他工具如需长期偏好，请手动选取适用内容。各工具读取规则的位置和优先级不同。

This repository supports automatic merging of global instructions only for Codex. For other hosts, manually adapt the preferences you want to keep. Each host applies its own discovery and precedence rules.

| 官方说明 / Official guide | 个人规则示例 / User example | 项目规则示例 / Project example |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | `~/.codex/AGENTS.md` | `AGENTS.md` |
| [Claude Code](https://code.claude.com/docs/en/memory) | `~/.claude/CLAUDE.md` | `CLAUDE.md` |
| [Antigravity](https://antigravity.google/docs/rules/) | `~/.gemini/GEMINI.md` | `AGENTS.md` 或 / or `GEMINI.md` |

Codex 使用 `CODEX_HOME` 指定的配置目录，默认是 `~/.codex`。同目录中非空的 `AGENTS.override.md` 优先于 `AGENTS.md`。

Codex uses `CODEX_HOME`, which defaults to `~/.codex`. A nonempty `AGENTS.override.md` takes precedence over `AGENTS.md` in the same directory.

## 验证 / Verification

在新会话中点名调用，试问“只读说明新建应用要在哪一步等待确认”。预期答复应提到先交付同一版本的高保真设计稿与交互原型，等明确确认后再开发。自动触发、联网、浏览器操作和截图能力取决于客户端与权限。可选的截图比较脚本需要 Python 和 Pillow。

In a fresh session, invoke the skill and ask “Without changing files, when should you pause on a new app?” Expect a high-fidelity design and a working prototype of the same version, followed by explicit approval before implementation. Automatic activation, web access, browser control and screenshots depend on the host and permissions. The optional screenshot comparison script needs Python and Pillow.
