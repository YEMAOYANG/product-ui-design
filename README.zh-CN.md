# Product UI Design · 产品界面设计

[English](README.md) · [下载最新版本](https://github.com/YEMAOYANG/product-ui-design/releases/latest) · [体验演示](demos/README.md) · [MIT 协议](LICENSE)

**先看高保真设计稿，亲手试过原型，确认后再让 AI 开发。** 适用于 Codex、Claude Code 和 Google Antigravity，支持新建产品、整套 UI 重建和局部体验评审。

![林间原型实录，悬停切换白鹭和蕨叶，从手记进入地点再返回](demos/linjian/preview.gif)

[下载「林间」离线原型](https://github.com/YEMAOYANG/product-ui-design/raw/main/demos/linjian/index.html)，或在解压后打开 `demos/linjian/index.html`。选择手机视图，对比两版插画和内容布局。悬停「雨后蕨叶初展」，点击进入「南坡」，再回到手记。[另一个案例](demos/README.md)展示如何复现截图差异、精修和复测。

## 你说「帮我重建整个项目的 UI」之后

1. **摸清现有功能。** 记录入口、深链、权限、快捷键和操作结果。可彻底重做导航、视觉与交互，保留原有业务能力和数据契约。
2. **调研和设计。** 默认用中英文搜索，实际查看国内外同类产品。按需参考 Stringers 等公开设计和动效资料，提炼原创视觉方向、特效和转场。禁止联网时只使用本地材料。
3. **先看稿再决定。** 在正式项目之外制作同版高保真稿和可交互原型。你可以要求改稿、只确认部分范围，或确认整套方案。确认前不修改正式项目及项目级 `DESIGN.md`。
4. **按确认稿实施。** 按需生成或增量维护 `DESIGN.md`。在相同视口与状态下对照实装截图，实测动画、键盘和功能路径，精修后重复验证。

这是供 AI 遵循的工作流程。实际效果取决于客户端的网络、浏览器、模型与写入权限。局部修补沿用项目习惯。明确指定已定稿版本直接实现，或明确跳过预览时，按你的要求执行。

## 给 Codex 一键安装

先[下载发行包](https://github.com/YEMAOYANG/product-ui-design/releases/latest)并解压，保留整个目录供后续更新、卸载使用。启动器需要 **Python 3.9 或更新版本**，仅使用标准库。安装前可查看[将要合并的 UI 规则](examples/AGENTS.ui.md)。

| 操作 | Windows 双击 | Mac 双击 |
| --- | --- | --- |
| 安装核心技能并合并 Codex 规则 | `install.cmd` | `install.command` |
| 从 GitHub 最新正式版更新 | `update.cmd` | `update.command` |
| 卸载托管副本，移除对应规则段 | `uninstall.cmd` | `uninstall.command` |

如果 Mac 未能直接启动，在解压目录打开终端，检查脚本后运行 `sh install.command`。无需管理员权限。只想安装技能可执行 `python3 tools/manage.py install`。Windows 下把本文的 `python3` 换为 `py -3` 或 `python`。

也可以在 Codex 中打开解压目录，告诉它：

> 请先检查安装脚本，再帮我安装 product-ui-design 和对应的 Codex 全局 UI 规则。保留已有设置，遇到同名副本先比较。安装后验证审稿流程，不创建业务项目。

没有 Python 时，可将[完整技能目录](skills/product-ui-design)复制到[对应位置](docs/compatibility.md)，自行合并 UI 规则。手动安装的副本由你自行维护。

## Claude Code 和 Google Antigravity

在解压目录按需选择一条命令。使用 `all` 时三端都会安装技能，`--with-rules` 只影响 Codex 的全局指令。

```sh
python3 tools/manage.py install --agent claude
python3 tools/manage.py install --agent antigravity
python3 tools/manage.py install --agent all --with-rules
```

| 客户端 | 个人技能根目录 | 在新会话中调用 |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | CLI 或 IDE 使用 `$product-ui-design` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `/product-ui-design` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/` | CLI 使用 `/product-ui-design`，IDE 可点名调用 |

[查看项目级安装、规则差异和验证方法](docs/compatibility.md)。以上目录依据官方文档适配。测试使用隔离的用户目录，具体客户端版本的自动触发和交互体验需要单独验证。

## 检查和按需安装相关技能

核心技能可独立使用。`doctor` 只检查本机目录和 Pillow 是否存在。`add` 从 GitHub 下载指定技能的固定版本，安装时不执行第三方脚本。先查看[完整清单和限制](docs/optional-skills.md)。

```sh
python3 tools/manage.py doctor --agent all
python3 tools/manage.py add animate --agent codex
python3 tools/manage.py remove animate --agent codex
```

支持按需安装 `ui-ux-pro-max`、`design-taste-frontend`、`animate`。其余六项只检测。浏览器、模型权限、第三方素材库需另行准备。可选的[截图比对脚本](skills/product-ui-design/scripts/compare_screens.py)需要 Pillow。

- 更新或卸载时指定原来的目标，例如 `python3 tools/manage.py update --agent claude`、`python3 tools/manage.py uninstall --agent claude`。同样支持 `antigravity` 和 `all`。离线可在新版目录执行 `python3 tools/manage.py update --local`。
- 联网更新只刷新核心技能和已托管的规则段。要更新启动器或可选技能清单，请下载新发行包。可选技能通过 `add` 和 `remove` 单独维护。
- 遇到旧目录、同名手动副本或本地改动时，安装器会停止并提示检查。备份位于 `~/.product-ui-design/backups/`。卸载保留原有配置及规则段之外的内容。

## 参与改进

提交前运行 `python3 -B -m unittest discover -s tests -v`。界面相关修改请注明用户任务、视口、参考依据和实测结果。演示中不要放入私有产品数据。

[更新记录](CHANGELOG.md) · [MIT 许可证](LICENSE) · 第三方技能和外部资源沿用各自许可证。
