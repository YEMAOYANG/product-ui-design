# 完整安装和专项维护 / Managing the suite

从 2.0 开始，`install` 从发行包安装主技能和 30 个专项，`update` 从 GitHub 最新正式版更新整套内容。升级 1.x 时先解压 2.x 并重新运行安装。这里沿用旧文档路径，便于从旧版链接进入。完整用途见[中文清单](../README.zh-CN.md)，版本、许可和改动见[来源表](../THIRD_PARTY_NOTICES.md)及[机器可读目录](../tools/catalog.json)。

Starting with 2.0, `install` uses the core and all 30 specialists in the extracted package. `update` refreshes the suite from the latest GitHub release. To migrate from 1.x, extract 2.x and run the new installer. This page keeps the old URL. See the [English guide](../README.md), [licenses and revisions](../THIRD_PARTY_NOTICES.md) and [catalog](../tools/catalog.json).

## 先检查再操作 / Inspect before applying

让 AI 代装时使用[安装指南](../INSTALL.md)。`verify` 会只读核对当前解压包与选定客户端的托管副本。`doctor` 适合查看路径与外部能力。若已通过在线更新安装了更高版本，请用对应版本的解压包进行独立复查。

See the [agent installation guide](../INSTALL.md). Use `verify` to compare the selected installation with the extracted release, and `doctor` to list paths and integrations. After updating online, use a matching ZIP for standalone verification.

在解压根目录执行需要的命令。Windows 可将 `python3` 换成 `py -3`。`--agent` 默认 `codex`，也可选 `claude`、`antigravity` 或 `all`。仅 Codex 的 `--with-rules` 可合并个人全局规则。以下命令相互独立。

Run individual commands in the extracted root. On Windows, use `py -3` for `python3`. Choose `codex` (default), `claude`, `antigravity` or `all`. The `--with-rules` option merges global preferences for Codex only.

```sh
python3 tools/manage.py doctor --agent all
python3 tools/manage.py verify --agent codex
python3 tools/manage.py install --with-rules --dry-run
python3 tools/manage.py update --local --dry-run
python3 tools/manage.py add animate
python3 tools/manage.py remove animate
python3 tools/manage.py uninstall --dry-run
```

- `doctor` 只读检查文件位置、托管版本和辅助能力。客户端是否允许加载仍需在新会话里核实。用 `--dry-run` 预查改动，确认目标正确后去掉该参数。`--local` 使用解压包离线更新。`add` 从本地包修复指定专项，`remove` 只移除该托管项。下次整套安装或更新会补齐。
- 旧副本保留在 `~/.product-ui-design/backups/`。每批的 `paths.json` 记录原位置。同名覆盖会保留最初的原件，卸载时可恢复。额外重复项留在备份中。若要找回中间修改，请先核对路径，比较后单独取回需要的文件。删除备份会妨碍恢复。
- 只有需要这些技能的阶段才读取相应说明。查看[任务分工](../skills/product-ui-design/references/design-orchestration.md)。安装器不运行第三方脚本，也不把它们的依赖写入业务项目。

`doctor` reports file locations, managed versions and integrations. Verify actual activation in a fresh host session. Review `--dry-run` before applying. Use `--local` for offline updates. `add` repairs one specialist from the current package. `remove` removes its managed copy. The next complete install or update brings it back.

Each backup under `~/.product-ui-design/backups/` maps copies to their previous paths in `paths.json`. Keep the originals until uninstall, which restores the first replaced copy. Extra duplicates remain archived. Compare archived copies before recovering intermediate edits. The installer never executes third-party scripts or installs dependencies in product code. The [routing guide](../skills/product-ui-design/references/design-orchestration.md) explains when to consult each specialist.

## 仅检测 / Detection only

| 技能 / Skill | 原因与替代方案 | Reason and fallback |
| --- | --- | --- |
| [awesome-design-md](https://github.com/VoltAgent/awesome-design-md/tree/main/design-md) | 上游提供品牌资料库。只读查看选中品牌的 `DESIGN.md`，保留项目现有规范。 | The upstream catalog provides brand references. Read one brand's `DESIGN.md` directly and preserve project guidelines. |
| [impeccable](https://github.com/pbakaus/impeccable) | [启动器](https://github.com/pbakaus/impeccable/blob/4216d6b1d942f86182a098b63badabaff4019138/.agents/skills/impeccable/scripts/impeccable)可能下载平台专用程序。可直接按[验收与精修](../skills/product-ui-design/references/design-review.md)检查。 | The launcher can download a platform binary. Use the built-in review guide for a manual audit. |
| [imagegen](https://github.com/openai/skills/tree/main/skills/.system/imagegen) | 依赖宿主提供的生图能力或另行配置的 API。缺失时可用获授权的现有素材。 | Needs a host image tool or a separately configured API. Use approved assets when unavailable. |
| `frontend-engineering` · `desktop-bridge` · `backend-contracts` | 未确认对应的公开发行来源。依据项目组件、宿主文档、接口契约及测试开展工作。 | No verified public distribution for these integrations. Follow the project's components, host documentation, API contracts and tests. |
