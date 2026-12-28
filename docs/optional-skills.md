# 可选技能 / Optional skills

`product-ui-design` 可以独立使用。在仓库根目录运行 `doctor` 只检查本机。确有需要时，用 `add` 指定一个技能。以下命令可分别运行，最后一行用于卸载示例中的技能。

`product-ui-design` works on its own. Run `doctor` from the repository root for a local check. Use `add` only for a skill you need. Run the examples separately. The last command removes the example skill.

```sh
python3 tools/manage.py doctor --agent codex
python3 tools/manage.py add ui-ux-pro-max --agent codex
python3 tools/manage.py remove ui-ux-pro-max --agent codex
```

`--agent` 默认为 `codex`，也支持 `claude`、`antigravity` 和 `all`。检测到同名技能时，请核实其来源与实际功能。技能不同版本的脚本及依赖可能不同。

`--agent` defaults to `codex` and also accepts `claude`, `antigravity` and `all`. A matching name alone cannot establish the source, version or runtime dependencies of an existing skill.

## 按需安装 / Install on request

[目录](../tools/catalog.json)固定了下列上游提交和子目录。`add` 需要访问 GitHub。第三方技能适用各自的上游许可，本仓库的 MIT 许可仅适用于本项目。先阅读上游说明，再决定是否运行脚本或修改项目。

The [catalog](../tools/catalog.json) pins the upstream commits and folders below. `add` requires GitHub access. Each third-party skill retains its own license. This project's MIT license covers only this project. Review upstream instructions before running scripts or changing project files.

| 技能 / Skill | 用途与限制 | Scope and limits |
| --- | --- | --- |
| [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/336a501bafa5d34c3d91f39b45d35636d410252b/.claude/skills/ui-ux-pro-max) | 用 Python 3 查询随附的配色、图表和体验资料。只读查询请省略 `--persist`。 | Search bundled palette, chart and UX data with Python 3. Omit `--persist` for read-only queries. |
| [design-taste-frontend](https://github.com/Leonxlnx/taste-skill/tree/73adb37611dbaf84d996d01131ab90f711947383/skills/taste-skill) | 品牌网站和作品集的构图与叙事。选用不带脚本或自动钩子的归档版本。 | Art direction and composition for brand sites and portfolios. This archived version has no scripts or automatic hooks. |
| [animate](https://github.com/emilkowalski/skills/tree/f1090bec277140d02ed202440185ad9d02ac1490/skills/animate) | Web 动效和交互示例。固定在[上游合并](https://github.com/emilkowalski/skills/commit/4d18fa4f080c007f8cee0c3f09ada306857c364a)前的独立版本。实现前核对项目的动画库版本。 | Web motion guidance and recipes from a standalone revision before the upstream merge. Check examples against the project's animation library version. |

## 仅检测 / Detection only

| 技能 / Skill | 原因与替代方案 | Reason and fallback |
| --- | --- | --- |
| [awesome-design-md](https://github.com/VoltAgent/awesome-design-md/tree/main/design-md) | 上游提供品牌资料库。只读查看选中品牌的 `DESIGN.md`，保留项目现有规范。 | The upstream catalog provides brand references. Read one brand's `DESIGN.md` directly and preserve project guidelines. |
| [impeccable](https://github.com/pbakaus/impeccable) | [启动器](https://github.com/pbakaus/impeccable/blob/4216d6b1d942f86182a098b63badabaff4019138/.agents/skills/impeccable/scripts/impeccable)可能下载平台专用程序。可直接按[验收与精修](../skills/product-ui-design/references/design-review.md)检查。 | The launcher can download a platform binary. Use the built-in review guide for a manual audit. |
| [imagegen](https://github.com/openai/skills/tree/main/skills/.system/imagegen) | 依赖宿主提供的生图能力或另行配置的 API。缺失时可用获授权的现有素材。 | Needs a host image tool or a separately configured API. Use approved assets when unavailable. |
| `frontend-engineering` · `desktop-bridge` · `backend-contracts` | 未确认对应的公开发行来源。依据项目组件、宿主文档、接口契约及测试开展工作。 | No verified public distribution for these integrations. Follow the project's components, host documentation, API contracts and tests. |
