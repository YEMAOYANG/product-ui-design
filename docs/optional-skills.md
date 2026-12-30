# 完整安装和专项维护 / Managing the suite

v3.3 默认只注册一个主技能。管理器核对 [30 份专项来源](../THIRD_PARTY_NOTICES.md)与[目录摘要](../tools/catalog.json)，将指南、配套文件和许可放进 `specialists/<id>/`，专项入口改为 `GUIDE.md`。已有个人专项可继续独立使用。安装或手动更新主技能时，个人专项及全局规则保留原样。参见[安装指南](../INSTALL.md)。

Version 3.3 registers one skill by default. The manager checks the [sources](../THIRD_PARTY_NOTICES.md) and [catalog](../tools/catalog.json). It stores all 30 guides as `specialists/<id>/GUIDE.md` alongside their assets and licenses. Existing standalone skills and global instructions stay intact during normal installation and manual updates. See the [installation guide](../INSTALL.md).

## 先检查再操作 / Inspect before applying

使用新版 `product-ui-design.zip` 的根目录。Windows 可将 `python3` 换成 `py -3` 或 `python`。`--agent` 默认 `codex`，也可选 `claude` 或 `antigravity`。仅当用户指定三个客户端时才选 `all`。以下命令相互独立。对写入命令先用 `--dry-run`，预览符合要求再去掉该参数。要同时执行核验时用 `--verify` 替换预览参数。

Run individual commands in the extracted `product-ui-design.zip` root. On Windows substitute `py -3` or `python`. The default agent is `codex`. Choose `claude` or `antigravity` when needed. Reserve `all` for an explicit request for all three clients. Preview writes with `--dry-run`. After checking, omit the flag or substitute `--verify` for supported operations.

| 操作 / Action | 命令 / Command |
| --- | --- |
| 只读查看目录与能力 / Inspect paths and capabilities | `python3 -B tools/manage.py doctor --agent codex` |
| 只读对照同版发行包 / Verify against matching release | `python3 -B tools/manage.py verify --agent codex` |
| 安装预览 / Preview installation | `python3 -B tools/manage.py install --agent codex --dry-run` |
| 离线更新 v3 预览 / Preview offline v3 update | `python3 -B tools/manage.py update --agent codex --local --dry-run` |
| 迁移托管 v2 预览 / Preview managed v2 migration | `python3 -B tools/manage.py migrate --agent codex --dry-run` |
| 单独注册专项预览 / Preview standalone addition | `python3 -B tools/manage.py add animate --agent codex --dry-run` |
| 移除独立专项预览 / Preview standalone removal | `python3 -B tools/manage.py remove animate --agent codex --dry-run` |
| 卸载预览 / Preview uninstall | `python3 -B tools/manage.py uninstall --agent codex --dry-run` |

## 冲突与恢复 / Conflicts and recovery

- **默认安装**　同版本同内容免写。遇到同名无管理记录、重复副本、链接路径、不同版本或本地修改时停止，保留已有文件。独立专项仅在用户明确需要额外入口时用 `add`。同名个人专项受相同保护。`remove` 只维护独立入口，内置指南不受影响。
- **升级与迁移**　已安装 v3 用新版管理器手动 `update`。旧 v2.8 更新器可能报 `Missing companion catalog`。仅在用户明确授权后用新版 `migrate`，它会移出同时出现在旧主技能清单中且有托管收据的未改动专项，有原件则恢复。v2 独立专项若也在旧套件清单中，收据无法与套件副本区分，务必核对预览。v1 及没有有效管理记录的同名技能请保留并人工核对。
- **恢复**　备份位于 `~/.product-ui-design/backups/`，批次中的 `paths.json` 记录原技能路径。保留这些备份以便恢复旧版曾经接管的原件。卸载会恢复有记录的原件并移除工具追加的托管规则段。遇到托管内容被手改时，先保存差异并核对再继续。
- **调用**　安装器不执行第三方专项脚本或写入业务依赖。设计过程中按[任务分工](../skills/product-ui-design/references/design-orchestration.md)查阅需要的内容。

- **Default install.** An identical installed version requires no writes. Conflicting versions, duplicate copies, links, unmanaged matching names and local edits stop the operation. Use `add` only for a separate global entry. It preserves matching personal copies. `remove` manages standalone entries independently of the internal guides.
- **Updates and migration.** Use the new manager's manual `update` for v3. The v2.8 updater can stop with `Missing companion catalog`. A separately authorized `migrate` retires unchanged specialists identified by both a v2 suite list and a matching receipt. It restores originals where available. A v2 standalone specialist listed in that suite can have the same receipt as a suite-managed copy. Check every path in the preview. Preserve v1 and unmanaged copies for manual review.
- **Recovery.** Keep the batch folders and their `paths.json` maps under `~/.product-ui-design/backups/`. Uninstall restores tracked originals from older takeovers and removes the tool's managed instruction block. Preserve and review any local changes before proceeding.
- **Use.** The installer runs no third-party specialist scripts and adds no dependencies to product code. Consult the [routing guide](../skills/product-ui-design/references/design-orchestration.md) when specialist input is needed.

## 仅检测 / Detection only

| 技能 / Skill | 原因与替代方案 | Reason and fallback |
| --- | --- | --- |
| [awesome-design-md](https://github.com/VoltAgent/awesome-design-md/tree/main/design-md) | 上游提供品牌资料库。只读查看选中品牌的 `DESIGN.md`，保留项目现有规范。 | The upstream catalog provides brand references. Read one brand's `DESIGN.md` directly and preserve project guidelines. |
| [impeccable](https://github.com/pbakaus/impeccable) | [启动器](https://github.com/pbakaus/impeccable/blob/4216d6b1d942f86182a098b63badabaff4019138/.agents/skills/impeccable/scripts/impeccable)可能下载平台专用程序。可直接按[验收与精修](../skills/product-ui-design/references/design-review.md)检查。 | The launcher can download a platform binary. Use the built-in review guide for a manual audit. |
| [imagegen](https://github.com/openai/skills/tree/main/skills/.system/imagegen) | 依赖宿主提供的生图能力或另行配置的 API。缺失时可用获授权的现有素材。 | Needs a host image tool or a separately configured API. Use approved assets when unavailable. |
| `frontend-engineering` · `desktop-bridge` · `backend-contracts` | 未确认对应的公开发行来源。依据项目组件、宿主文档、接口契约及测试开展工作。 | No verified public distribution for these integrations. Follow the project's components, host documentation, API contracts and tests. |
