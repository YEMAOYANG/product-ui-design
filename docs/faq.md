# 常见问题与手动安装

**简体中文** · [English](faq.en.md) · [返回主页](../README.md) · [代装指南](../INSTALL.md)

[手动安装](#快速开始) · [更新与恢复](#更新与恢复) · [按客户端检查路径](compatibility.md)

### 只发 GitHub 地址就能安装吗？

已经告诉 AI 要安装时，下一条只发网址就可以。新会话建议直接发 `安装 https://github.com/YEMAOYANG/product-ui-design`。AI 需要能访问目标机器的文件，在远程沙箱里安装只会影响沙箱。默认只装到你指定的客户端，否则选当前客户端。只发网址且意图不明时，先确认用途。

### 已有其他设计技能，会冲突吗？

主技能自带 30 份内部指南，普通安装只注册一个入口。已有独立专项保留，执行任务时按需优先选用。重复安装同版只核验，发现同名个人副本、重复目录、链接、版本冲突或本地修改时先停下。[检查旧版与现有副本](optional-skills.md)

### 不开增强也能自动触发吗？

可以。新开会话，试着说「重做这个订单页，减少误点退款」。想指定这套流程，可以直接点名 `product-ui-design`。多套设计或动效技能并存时，建议开启增强自动触发。

在 v3.3.2 的 [80 次 Codex CLI 实测](https://yemaoyang.github.io/product-ui-design/trigger-v332/)中，16 道中文设计题都没点名技能。只装主技能时，无论是否开启增强，Codex 在 16 题中都读到了主技能正文。另装 5 个同类技能时，关闭为 0/16，开启为 16/16。每题每种设置只测一次，实际选择还取决于客户端、请求和其他可用技能。[逐题结果与统计口径](benchmarks.md)

### 会覆盖我的全局 AGENTS.md 吗？

默认安装不改全局规则。仅在[符合条件的 Codex 首装](../INSTALL.md#4-检查结果--check-the-result)核验通过后，代装 AI 会主动推荐增强自动触发，展示实际路径、追加或新建方式和完整引导，在对话末尾直接问一次「是否开启增强自动触发？可选『开启（推荐）』或『暂不开启』。」

- **开启（推荐）**　明确同意且预览一致后，同版管理器只改 Codex 用户级规则。优先使用非空的 `AGENTS.override.md`，否则选择 `AGENTS.md`。已有文件先备份，仅在末尾追加[带标记的设计段](../examples/AGENTS.ui.md)，保留原文和顺序。文件不存在才新建。关闭时仅移除未改动的托管段，保留技能与个人规则。
- **暂不开启或不答复**　不改规则、不记录选择，全部设计功能照常可用。拒绝全局改动或不希望被问时，在预览和安装命令中都加 `--no-trigger-prompt`。
- **已有个人引用或托管段**　保留原文，不重复询问。配置无法判断、技能被禁用、出现冲突、同版复装、更新或迁移时也不问。

管理器输出 `enhanced-trigger=ask` 和预览后直接退出，不等待终端输入。免 Python 复制安装没有这行提示，代装 AI 按随包的 [POST_INSTALL.md](../skills/product-ui-design/POST_INSTALL.md) 判断是否提问。自行安装时，可用同版管理包和 Python 3.9+ [预览、启用或关闭](../INSTALL.md#可选增强触发--optional-codex-trigger)。代装 AI 缺少工具时会说明条件，等你同意且工具可用后再核对预览，不自行安装软件或手改规则。

### 没有联网、截图或真机权限怎么办？

用本地项目、现有规范和你提供的材料开展设计，交付时标明没能核实的部分。只看静帧不能说明动效已经验证。在浏览器里试过原型也不能代替目标设备实测。

### 每项任务都要先等我审稿吗？

新建有界面的产品或整体改版默认先审稿。你可以指定已确认的版本直接实施或明确跳过预览。小修按范围直接验证，单独委托评审保持只读。只要求预览时，确认设计不会扩大到开发。

### 其他电脑会一起更新吗？

更新由你手动发起，每台机器分别操作。管理器不会设置后台任务。单独注册的同名专项按各自的维护方式处理。

## 快速开始

两份发行包的设计能力相同。先核对[正式版](https://github.com/YEMAOYANG/product-ui-design/releases/latest)中的文件名和 SHA-256。

- **首次安装，无需 Python。** 在独立目录解压 [product-ui-design-skill.zip](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design-skill.zip)。先检查[默认目录和旧位置](compatibility.md)，如有同名技能、链接路径或目标已存在就停止。按[免 Python 首装步骤](../INSTALL.md#免-python-首装--first-install-without-python)核对隐藏收据 `.product-ui-design.json` 和 `POST_INSTALL.md`。将完整的 `product-ui-design/` 文件夹复制到下表的个人技能目录，逐项比对文件后读取目标中的 `POST_INSTALL.md`。单独复制仓库的 `skills/product-ui-design/` 会漏掉专项。
- **使用安装器。** 解压 [product-ui-design.zip](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design.zip)，在其根目录执行命令。使用 Python 3.9+ 标准库，Windows 可将 `python3` 换成 `py -3` 或 `python`。无需管理员权限，安装不执行第三方脚本，不给业务项目添加依赖。

| Codex 启动器 | Windows | macOS |
| --- | --- | --- |
| 安装技能，保留全局配置 | `install.cmd` | `install.command` |
| 手动从 GitHub 更新 | `update.cmd` | `update.command` |
| 卸载托管副本 | `uninstall.cmd` | `uninstall.command` |

可双击启动器。Mac 无法直接打开时，检查脚本后在解压目录运行 `sh install.command`。命令行示例以 Codex 为例，Claude Code 和 Antigravity 分别将 `codex` 换成 `claude` 或 `antigravity`。预览符合预期再执行第二行。

```sh
python3 -B tools/manage.py install --agent codex --dry-run
python3 -B tools/manage.py install --agent codex --verify
```

| 客户端 | 个人技能默认目录 | 在新会话中调用 |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | CLI 或 IDE 使用 `$product-ui-design` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `/product-ui-design` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/` | CLI 使用 `/product-ui-design`，IDE 中可点名调用 |

如果客户端未发现新技能，请重启并检查技能开关。[各宿主的路径、规则与验证](compatibility.md)。联网、生成图片、桌面控制与真机验证均取决于宿主和权限。

## 更新与恢复

**仅手动更新。** 无定时任务或后台检查。首次升级至 v3.3 请使用新版管理包，保留原安装与备份。命令示例均针对 Codex，其他客户端按需替换。更新、迁移前将 `--verify` 换成 `--dry-run` 预览。

- **检查**　`python3 -B tools/manage.py doctor --agent codex` 查看目录、独立技能、六项可选协作能力与 Pillow。用同版管理包执行 `verify --agent codex` 可核对磁盘内容。
- **已安装 v3**　在新版解压目录运行 `python3 -B tools/manage.py update --agent codex --local --verify`。以后去掉 `--local` 可从 GitHub 获取最新正式版。在线更新只更新技能与内置指南。安装器与启动器随管理包提供。
- **旧版**　仅在明确同意迁移 v2 托管套件后执行 `python3 -B tools/manage.py migrate --agent codex --verify`。该操作会移走旧套件托管的未改动专项，并在有备份时恢复最初原件。v1 或无管理记录的副本请先[核对来源](optional-skills.md)，工具不会接管。
- **冲突与卸载**　遇到重复副本、链接路径、托管技能或规则段被手改时停止，保留原件。用 `python3 -B tools/manage.py uninstall --agent codex --dry-run` 预览，核对后去掉 `--dry-run` 卸载。卸载移除托管规则段，恢复历史上被接管的原件。备份见 `~/.product-ui-design/backups/` 下各批次的 `paths.json`。详见[专项维护与恢复](optional-skills.md)。

[开发验证](../.github/workflows/test.yml) · 在仓库根目录运行 `python3 -B -m unittest discover -s tests -v`。复现问题时请提供操作步骤、视口和脱敏截图。
