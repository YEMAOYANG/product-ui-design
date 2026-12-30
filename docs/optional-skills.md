# 完整安装和专项维护 / Managing the suite

v3 一次注册一个主技能。安装器核对 [30 份专项来源](../THIRD_PARTY_NOTICES.md)与[目录摘要](../tools/catalog.json)，将资料及许可安装到主技能 `specialists/<id>/`，入口正文改名为 `GUIDE.md`。升级请先从 v3 解压包运行 `install`。v2.8 更新器遇到新目录会在写入前停止。原先套件托管且未改动的副本会归档，有最初原件时予以恢复。v2 的单项安装与整套安装收据格式相同，若同时列在旧主技能清单中会按套件处理。操作前查看预览。

Version 3 registers one skill and keeps all 30 guides and licenses under `specialists/<id>/`. Guide entry files become `GUIDE.md`. Migrate with `install` from the extracted v3 release. The v2.8 updater stops before writing. Retirement requires both the old suite list and a matching management receipt. A v2 standalone copy listed in that suite has the same receipt as a suite-managed copy. Check the preview. Restore preexisting originals from verified backups. Reconcile edits before continuing.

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

- `doctor` 只读检查文件位置、托管版本和辅助能力。客户端是否允许加载仍需在新会话里核实。用 `--dry-run` 预查改动，确认目标正确后去掉该参数。`--local` 使用解压包离线更新。仅需要全局独立入口时使用 `add`。显式安装会备份替换同名项，`remove` 恢复。v3 单独注册的专项单独维护，主技能的安装、更新和卸载都不会同步这些独立项。
- 旧副本保留在 `~/.product-ui-design/backups/`。每批的 `paths.json` 记录原位置。同名覆盖会保留最初的原件，卸载时可恢复。额外重复项留在备份中。若要找回中间修改，请先核对路径，比较后单独取回需要的文件。删除备份会妨碍恢复。
- 只有需要这些技能的阶段才读取相应说明。查看[任务分工](../skills/product-ui-design/references/design-orchestration.md)。安装器不运行第三方脚本，也不把它们的依赖写入业务项目。

`doctor` reports file locations, managed versions and integrations. Verify actual activation in a fresh host session. Review `--dry-run` before applying. Use `--local` for offline updates. Use `add` only for a separate global entry. It backs up and replaces matching copies. Use `remove` to restore. v3 standalone entries are maintained separately from the main install, update and uninstall.

Each backup under `~/.product-ui-design/backups/` maps copies to their previous paths in `paths.json`. Keep the originals until uninstall, which restores the first replaced copy. Extra duplicates remain archived. Compare archived copies before recovering intermediate edits. The installer never executes third-party scripts or installs dependencies in product code. The [routing guide](../skills/product-ui-design/references/design-orchestration.md) explains when to consult each specialist.

## 仅检测 / Detection only

| 技能 / Skill | 原因与替代方案 | Reason and fallback |
| --- | --- | --- |
| [awesome-design-md](https://github.com/VoltAgent/awesome-design-md/tree/main/design-md) | 上游提供品牌资料库。只读查看选中品牌的 `DESIGN.md`，保留项目现有规范。 | The upstream catalog provides brand references. Read one brand's `DESIGN.md` directly and preserve project guidelines. |
| [impeccable](https://github.com/pbakaus/impeccable) | [启动器](https://github.com/pbakaus/impeccable/blob/4216d6b1d942f86182a098b63badabaff4019138/.agents/skills/impeccable/scripts/impeccable)可能下载平台专用程序。可直接按[验收与精修](../skills/product-ui-design/references/design-review.md)检查。 | The launcher can download a platform binary. Use the built-in review guide for a manual audit. |
| [imagegen](https://github.com/openai/skills/tree/main/skills/.system/imagegen) | 依赖宿主提供的生图能力或另行配置的 API。缺失时可用获授权的现有素材。 | Needs a host image tool or a separately configured API. Use approved assets when unavailable. |
| `frontend-engineering` · `desktop-bridge` · `backend-contracts` | 未确认对应的公开发行来源。依据项目组件、宿主文档、接口契约及测试开展工作。 | No verified public distribution for these integrations. Follow the project's components, host documentation, API contracts and tests. |
