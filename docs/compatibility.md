# 本地兼容性 / Local compatibility

[安装指南](../INSTALL.md)中的默认安装只在目标客户端的个人目录注册一个技能，包含 30 份内置指南。免 Python 首装可将 `product-ui-design-skill.zip` 中的完整目录复制到空缺位置。仅复制源码仓库的主技能会遗漏专项。下表的项目目录仅供需要限制作用范围时手动使用，管理器只处理个人目录。

The [install guide](../INSTALL.md) registers one skill with 30 guides in the chosen user profile. For a first install without Python, copy the complete folder from `product-ui-design-skill.zip` to a new destination. The repository's core folder alone omits the guides. Project paths are shown for manual, project-scoped use. The manager handles user directories only.

| 工具 / Host | 个人 / User | 项目 / Project | 手动使用 / Manual use |
| --- | --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/product-ui-design/` | `.agents/skills/product-ui-design/` | CLI / IDE · `$product-ui-design` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/product-ui-design/` | `.claude/skills/product-ui-design/` | `/product-ui-design` |
| [Google Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/product-ui-design/` | `.agents/skills/product-ui-design/` | CLI · `/product-ui-design` |

`~` 表示用户主目录。Codex 与 Antigravity 在同一项目中只需安装一次。Antigravity 的个人路径适用于 IDE 和 CLI。IDE 可在 **Customizations** 中查看技能，再在对话中点名使用。CLI 可用 `/skills reload` 刷新。

`~` means your home directory. Codex and Antigravity share one project copy. The Antigravity user path works for both IDE and CLI. Check **Customizations** in the IDE and mention the skill by name in chat. In the CLI, refresh with `/skills reload`.

管理器还会检查 Codex 旧位置 `$CODEX_HOME/skills/`（默认 `~/.codex/skills/`）与 Antigravity 旧位置 `~/.gemini/antigravity/skills/`。如设置了 `CLAUDE_CONFIG_DIR`，Claude Code 的目标为该目录下的 `skills/`。首次安装前也检查宿主可见的共享目录。遇到重复、链接或未经托管的同名技能时停止，保留所有副本。已有托管 v3 副本可用 `update` 原位手动更新。

The manager also checks legacy paths at `$CODEX_HOME/skills/` (normally `~/.codex/skills/`) and `~/.gemini/antigravity/skills/`. When set, `CLAUDE_CONFIG_DIR` determines the Claude Code configuration root and the target is its `skills/` subdirectory. Before a fresh install, check shared directories visible to the host as well. Stop on duplicates, links or an unmanaged same-name skill. Leave all copies intact. Use `update` to manually refresh a managed v3 copy in place.

## 规则文件 / Instruction files

默认安装与正常更新均保留全局配置。对于 Codex，只有明确选择[增强自动触发](../INSTALL.md#可选增强触发--optional-codex-trigger)才会追加[简短规则](../examples/AGENTS.ui.md)，已存在的托管段不会随升级重写。关闭增强触发或卸载时，仅删除本工具追加且未被改动的规则段。Claude Code 与 Antigravity 的指令文件始终由用户管理。

Default installation and regular updates leave global settings intact. An explicit [Codex trigger request](../INSTALL.md#可选增强触发--optional-codex-trigger) can append [short guidance](../examples/AGENTS.ui.md). Existing managed blocks stay unchanged during upgrades. Disabling or uninstalling removes only the tool's own unchanged block. Claude Code and Antigravity instruction files remain under user control.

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
