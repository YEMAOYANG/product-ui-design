# 让 AI 安装 Product UI Design · Install with an agent

```text
安装 https://github.com/YEMAOYANG/product-ui-design
```

```text
Install https://github.com/YEMAOYANG/product-ui-design
```

用户已经要求安装时，AI 可以按下列步骤直接完成。已在上文说明要安装，下一条只发仓库网址也可以。若只有链接且意图不明，先确认是否要安装。用户只要求介绍、检查或评审时保持只读。

Use these steps when the user asks for installation, including a link supplied after a request to install. If a bare link has no clear purpose, clarify intent before making changes. Keep review and explanation requests read-only.

**v1 / v2 → v3**　使用新版解压包的 `install`，先预览再就地迁移。保留旧安装及备份，勿先卸载。v2.8 更新器显示 `Missing companion catalog` 时，请换用 v3 安装器。已有 v3 后可使用手动更新命令。

For the first migration, use `install` from the new v3 archive. Leave the old installation and backups in place. The v2.8 updater stops with `Missing companion catalog` before writing. Subsequent updates use the v3 updater.

## 1. 确定目标 · Choose one client

在目标电脑上操作。用户点名的客户端优先，否则选当前正在运行的客户端。多个客户端可以共用技能目录，不能只凭目录推断。无法判断时再问用户。远程沙箱中的安装只影响沙箱。没有目标电脑的终端或写入权限时，请提供[手动安装方法](README.zh-CN.md)，如实说明进度。

Work on the intended machine. Use the client the user names, otherwise use the current client. Ask if unclear. Shared folders can be misleading. Only use `--agent all` for an explicit request for all three. If the target filesystem or shell is inaccessible, offer [manual installation](README.md) and report what remains.

## 2. 获取完整发行包 · Get the complete release

1. 打开 [GitHub 最新正式版](https://github.com/YEMAOYANG/product-ui-design/releases/latest)，从该版下载 [product-ui-design.zip](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design.zip)。确认来自 `YEMAOYANG/product-ui-design`，核对发行说明中的 SHA-256。离线时可使用用户提供的完整发行包。
2. 解压到独立的可写目录，避免覆盖项目文件。进入含 `VERSION`、`tools/`、`skills/` 和 `companions/` 的根目录。确认版本与发布标签一致，查看 [管理器](tools/manage.py)、[下载逻辑](tools/sources.py) 和适用的[全局规则](examples/AGENTS.ui.md)。仅复制主技能会遗漏 30 个专项。
3. 使用现有 Python 3.9+，无需管理员权限或额外 Python 包。下文用 `python3` 表示解释器，Windows 可用 `py -3` 或 `python`。缺少运行环境时说明缺项，遵守用户对安装额外软件的授权。

Check the publisher, release SHA-256 and `VERSION`, then inspect the installer in an isolated, extracted directory. Keep the full package. Use an existing Python 3.9+ interpreter with its standard library. Replace `python3` with `py -3` or `python` on Windows as appropriate. Installation from the extracted package works offline. Do not pipe remote code to a shell.

## 3. 安装并核验 · Install and verify

选择下面**一条**命令。先将末尾的 `--verify` 换成 `--dry-run` 检查目标、覆盖和重复项归档计划。符合已授权范围就执行原命令。发现同名冲突、链接路径、手改规则、客户端选错或超出授权的改动时停下，说明具体问题。尊重客户端的权限提示。

Pick **one** command. Preview it with `--dry-run` in place of `--verify`, review replacements and backups, then run the original command if the plan matches the request. Respect host permission prompts. Stop on conflicts or unexpected scope. Leave unrelated skills, client switches and project dependencies alone.

### Codex

```sh
python3 -B tools/manage.py install --agent codex --with-rules --verify
```

完整配置会合并 Codex 全局 UI 规则，优先选择非空的 `AGENTS.override.md`。已有个人设计规则时保留原文。用户只要技能时省略 `--with-rules`。安装器会维护此前由它管理的规则块。若明确要求禁止写入规则文件，先检查是否存在托管块。

The full Codex setup includes global UI instructions. Omit `--with-rules` for a skills-only install. Existing managed blocks still receive updates. If the user forbids rule edits, check for an existing managed block first.

### Claude Code

```sh
python3 -B tools/manage.py install --agent claude --verify
```

### Google Antigravity

```sh
python3 -B tools/manage.py install --agent antigravity --verify
```

Claude Code 和 Antigravity 只安装个人技能，不改写 `CLAUDE.md` 或 `GEMINI.md`。默认只注册主技能，把 30 份指南放在主目录内的 `specialists/`。原有个人专项保持原样。迁移只处理旧套件托管且未改动的专项，有原件则恢复。遇到托管内容的本地修改时暂停。备份保存在 `~/.product-ui-design/backups/`，批次目录里的 `paths.json` 记录原路径。

Claude Code and Antigravity keep their existing instruction files. Register one skill with 30 internal guides. Preserve personal specialists. Retire unmodified v2 managed copies and restore previous originals. Reconcile edited managed files before continuing. Keep the backup and its path map for recovery.

## 4. 检查结果 · Check the result

- **成功条件**　进程退出码为 0，所选客户端报告 `Verified 1/1 skill and 30/30 internal guides on disk.`。这说明本机文件与该发行包一致。另 6 个外部协作项与 Pillow 按需检测，不计入校验总数。
- **异常处理**　校验失败时，安装可能已经写入。保留备份，按错误定位，先只读复查。勿反复覆盖或自行启用用户禁用的技能。`doctor` 用于列出路径与可选能力，单看它的退出码无法确认完整安装。
- **交付**　说明版本、客户端、实际路径、核验结果、全局规则与备份情况。若当前会话未刷新，提示新开会话或重启客户端。可请它「只读说明新建应用时在哪一步等我确认」。预期是在展示同版高保真稿与可交互原型后暂停。没有实际测试客户端时，只报告文件验证结果。

Require exit code 0 and `Verified 1/1 skill and 30/30 internal guides on disk.` for the chosen client. Optional integrations and Pillow do not count toward the total. Verification failures can occur after installation. Inspect the reported problem before making further changes. Preserve disabled settings. Report version, target, paths, rule changes and backup location. Distinguish on-disk results from activation in a fresh client session.

### 只读复查与维护 · Recheck and maintain

以 Codex 为例。其他客户端按需替换 `--agent` 的值并去掉 `--with-rules`。独立 `verify` 对照当前解压包。`update --verify` 对照本次下载的正式版。卸载恢复已接管的原件，留存重复副本备份。

These examples use Codex. Substitute the matching client and omit `--with-rules` for other hosts. Run individual commands only when requested. Standalone verification compares against this extracted package. Update verification uses the freshly downloaded release.

| 操作 / Action | 命令 / Command |
| --- | --- |
| 只读检查 / Verify locally | `python3 -B tools/manage.py verify --agent codex --with-rules` |
| 查看可选项 / Inspect integrations | `python3 -B tools/manage.py doctor --agent codex` |
| 更新并验证 / Update and verify | `python3 -B tools/manage.py update --agent codex --verify` |
| 预览卸载 / Preview uninstall | `python3 -B tools/manage.py uninstall --agent codex --dry-run` |

[目录与兼容性 / Compatibility](docs/compatibility.md) · [备份与卸载 / Recovery](docs/optional-skills.md) · [许可与来源 / Licenses](THIRD_PARTY_NOTICES.md)
