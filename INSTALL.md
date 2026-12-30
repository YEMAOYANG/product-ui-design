# 让 AI 安装 Product UI Design · Install with an agent

```text
安装 https://github.com/YEMAOYANG/product-ui-design
```

```text
Install https://github.com/YEMAOYANG/product-ui-design
```

用户已经要求安装时，AI 可以按下列步骤直接完成。已在上文说明要安装，下一条只发仓库网址也可以。若只有链接且意图不明，先确认是否要安装。用户只要求介绍、检查或评审时保持只读。

Use these steps when the user asks for installation, including a link supplied after a request to install. If a bare link has no clear purpose, clarify intent before making changes. Keep review and explanation requests read-only.

**v3.3.0 · 默认只新增一个用户级技能。** 保留全局配置和其他技能。30 份专项与配套资料内置在 `product-ui-design/specialists/`，只注册一个入口。无需管理员权限、项目依赖或后台更新。安装请求只包含安装和核验，增强触发、旧版迁移、更新和卸载均需另有明确要求。

**v3.3.0 · Add one skill to the selected user profile.** Leave existing skills and global settings intact. The 30 guides live under `product-ui-design/specialists/`. Installation requires no admin rights, project dependencies or background updater. A request to install covers installation and verification. Enable the extra trigger, migrate, update or uninstall only when explicitly requested.

**如何向用户说明增强**　先完成普通安装并核验，无需为可选增强等待答复。可直接告知“默认安装不写全局配置。若你同意启用增强，安装器只在 Codex 当前生效的全局指令文件末尾追加一小段引导，保留全部原文和原有顺序，帮助 Codex 在设计任务中优先选用这个技能。” 启用前展示预览中的实际路径及待追加原文，明确授权后才执行。请准确说明追加行为，不把它称作覆盖，不保证每次触发。

**How to explain the optional trigger** · Finish normal installation and verification without waiting for an answer about the trigger. Tell the user “Default installation leaves global settings untouched. With your permission, the installer can append one short instruction to the end of the active global Codex instruction file. Existing text stays in its original order. The guidance helps Codex select this skill for design tasks.” Show the actual path and exact text from the preview before applying with explicit permission. Describe this as an append. Avoid claiming replacement or guaranteed activation.

## 1. 确定目标 · Choose one client

在目标电脑上操作。用户点名的客户端优先，否则选当前正在运行的客户端。多个客户端可以共用技能目录，不能只凭目录推断。无法判断时再问用户。远程沙箱中的安装只影响沙箱。没有目标电脑的终端或写入权限时，请提供[手动安装方法](README.md)，如实说明进度。

Work on the intended machine. Use the client the user names, otherwise use the current client. Ask if unclear. Shared folders can be misleading. Only use `--agent all` for an explicit request for all three. If the target filesystem or shell is inaccessible, offer [manual installation](README.en.md) and report what remains.

## 2. 核对发行包 · Check the release

从 [YEMAOYANG/product-ui-design 最新正式版](https://github.com/YEMAOYANG/product-ui-design/releases/latest) 选择一份，按发行说明核对文件名、版本和 SHA-256，解压到独立目录。离线时可用用户提供的正式包。两份包的设计能力相同。

- **默认使用管理包 [product-ui-design.zip](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design.zip)**。进入含 `VERSION`、`tools/`、`skills/` 和 `companions/` 的根目录。检查[管理器](tools/manage.py)与[下载逻辑](tools/sources.py)。使用已有 Python 3.9+ 标准库。Windows 可将 `python3` 换为 `py -3` 或 `python`。安装可离线完成。
- **首次安装且没有 Python**，可用 [product-ui-design-skill.zip](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design-skill.zip)，直接按第 3 节的免 Python 方式操作。只复制源码仓库的主技能会遗漏内置指南。

Select one asset from the official release above. Match its name, version and SHA-256 against the release notes and extract it to a separate directory. An offline copy supplied by the user also works. Both packages provide the same design capabilities.

- Prefer `product-ui-design.zip` with an existing Python 3.9+ interpreter and its standard library. Check `VERSION` and inspect the manager and download logic before running commands in the extracted root. On Windows use `py -3` or `python` as appropriate. Installation works offline.
- For a first install without Python, use `product-ui-design-skill.zip` and the copy instructions in step 3. Copying only the source repository's core folder omits all 30 guides.

## 3. 安装并核验 · Install and verify

仅处理目标客户端。先检查[个人及旧版目录](docs/compatibility.md)。有同名个人副本、重复项、链接路径、本地修改或不同版本时停下，报告具体路径与原因。勿覆盖、合并目录、归档、删除、重命名或清理旧副本。遇到冲突不要改用另一安装方式绕过检查。

Check the [current and legacy paths](docs/compatibility.md) for the chosen client first. A matching personal copy, duplicate, link, local edit or different version calls for a stop. Report the path and reason. Leave existing copies in place. Never switch installation methods to bypass a conflict.

### 管理包 · With the manager

选择下列一条命令。先将末尾的 `--verify` 换成 `--dry-run`，检查计划只新增目标技能或同版免写，且没有全局规则改动。符合请求就执行原命令，无需用户另选安装模式。尊重客户端权限和禁用设置。

Choose **one** command. Preview it with `--dry-run` in place of `--verify`. Expect a single new skill or an unchanged installation of the same version and no instruction edits. If the plan matches, run the original command. Respect host permissions and disabled settings.

### Codex

```sh
python3 -B tools/manage.py install --agent codex --verify
```

### Claude Code

```sh
python3 -B tools/manage.py install --agent claude --verify
```

### Google Antigravity

```sh
python3 -B tools/manage.py install --agent antigravity --verify
```

### 免 Python 首装 · First install without Python

先确认当前及旧版位置均无同名技能，也无链接路径。将解压出的整个 `product-ui-design/` 复制到[目标客户端的个人技能目录](docs/compatibility.md)，仅允许新建，目标已存在即停。保留隐藏文件 `.product-ui-design.json`。核对复制前后的文件清单和内容，确认只有一个 `SKILL.md`、30 个专项目录及各自的 `GUIDE.md`。以后可以用管理包手动更新。

Confirm the name is unused across current and legacy locations and the target path is free of links. Copy the entire extracted `product-ui-design/` folder into the client's [personal skills directory](docs/compatibility.md). Create a new directory exclusively. Stop if it exists. Include the hidden `.product-ui-design.json` receipt. Compare all files and bytes against the extracted source. Check for one `SKILL.md` and 30 specialist directories, each with `GUIDE.md`. Future manual updates can use the manager.

## 4. 检查结果 · Check the result

- **安装核验**　管理器退出码应为 0，所选客户端报告 `Verified 1/1 skill and 30/30 internal guides on disk.`。免 Python 首装报告实际对比结果。6 个外部协作项和 Pillow 按需检测，不计入校验总数。
- **异常处理**　核验失败时可能已经写入。先只读复查，不反复覆盖。保留备份及禁用设置。`doctor` 仅列出路径和可选能力。
- **交付**　简述版本、客户端、实际路径、核验结果和规则是否变化。可在新会话试问“只读说明新建应用时在哪一步等我确认”。预期是在展示同版高保真稿与可交互原型后暂停。未试用客户端时仅报告文件核验结果。

Require exit code 0 and `Verified 1/1 skill and 30/30 internal guides on disk.` from the manager. For a Python-free install report the file comparison. Optional integrations and Pillow are separate. A failed check can follow a completed write. Inspect first, preserve backups and disabled settings, and avoid repeated writes. Report the version, target, actual path, verification and any instruction changes. Distinguish file checks from activation in a fresh session.

## 可选增强触发 · Optional Codex trigger

支持隐式调用的客户端可自行选择该技能，不保证每次命中。需要时直接点名。若用户另行要求在各项目优先使用本技能，使用同版本管理包预览并启用[简短引导](examples/AGENTS.ui.md)。仅 Codex 支持该操作，优先使用非空 `AGENTS.override.md`，否则使用 `AGENTS.md`。已有托管段保持原文。关闭时仅移除本工具加入且未改动的段落，保留个人规则和技能。

Hosts that support implicit activation can select this skill on their own. Selection varies, and you can always mention the skill explicitly. Only when requested, use the matching manager to enable a [short Codex instruction](examples/AGENTS.ui.md) across projects. It targets nonempty `AGENTS.override.md` first, otherwise `AGENTS.md`. It creates `AGENTS.md` when absent. Existing managed blocks and personal mentions of `product-ui-design` are preserved without adding another block. Disabling removes only this tool's unchanged block and keeps the skill and personal instructions.

| Codex 操作 / Action | 命令 / Command |
| --- | --- |
| 预览启用 / Preview enabling | `python3 -B tools/manage.py install --agent codex --with-rules --dry-run` |
| 启用 / Enable | `python3 -B tools/manage.py install --agent codex --with-rules --verify` |
| 关闭 / Disable | `python3 -B tools/manage.py disable-rules --agent codex --verify` |

## 只读复查与手动维护 · Read-only checks and manual maintenance

命令以 Codex 为例。其他客户端按需替换 `--agent` 的值。关闭触发、更新或迁移前，将 `--verify` 换成 `--dry-run` 预览。首次升级至 v3.3 请用新版管理包，保留原安装及备份。正常更新及迁移都保留原规则。只有明确迁移 v2 托管套件时，才会移出未改动的旧托管专项并在有原件时恢复。v1 和无托管记录的副本不接管。卸载时核对计划后去掉 `--dry-run`，这会移除本工具写入的托管段。

Substitute the chosen client below. Replace `--verify` with `--dry-run` to preview disabling, updates or migration. For the first upgrade to v3.3 use the new manager and retain existing files and backups. Updates and migration preserve instruction text. Only an explicit managed v2 migration retires unchanged legacy specialists and restores previous originals where available. Leave v1 and unmanaged copies untouched. Omit `--dry-run` to uninstall after review, including removal of the tool's managed block.

| 操作 / Action | 命令 / Command |
| --- | --- |
| 对照同版发行包 / Verify locally | `python3 -B tools/manage.py verify --agent codex` |
| 查看目录与可选项 / Inspect paths and integrations | `python3 -B tools/manage.py doctor --agent codex` |
| 从当前包更新 v3 / Update v3 from extracted files | `python3 -B tools/manage.py update --agent codex --local --verify` |
| 从正式版更新 v3 / Update v3 from GitHub | `python3 -B tools/manage.py update --agent codex --verify` |
| 迁移托管 v2 / Migrate a managed v2 suite | `python3 -B tools/manage.py migrate --agent codex --verify` |
| 预览卸载 / Preview uninstall | `python3 -B tools/manage.py uninstall --agent codex --dry-run` |

[目录与兼容性 / Compatibility](docs/compatibility.md) · [备份与卸载 / Recovery](docs/optional-skills.md) · [许可与来源 / Licenses](THIRD_PARTY_NOTICES.md)
