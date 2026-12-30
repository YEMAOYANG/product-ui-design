# 从动作找到动态参考

设计前先写清「操作对象、触发方式、状态如何变化、最终要看清什么」。把业务名称换成可观察的动作和形态。网站、应用、独立页面、局部组件都可用同一种方法。只查公开概念，不输入客户名称、业务数据、内部地址或未发布素材。

## 先从多个来源筛选

从主技能目录调用。分开查产品任务和动效机制，按实际需要更换关键词。先去除私有信息。网络允许且有 Python 时主动加 `--online`。没有 Python 时用宿主搜索与浏览完成相同核验。

```sh
python3 -B scripts/research_design.py "共享元素 列表 详情 shared element detail" --target flutter --online
python3 -B scripts/research_design.py "侧栏 折叠 sidebar collapse" --project ./app --target electron --online
python3 -B scripts/research_design.py "点击 火花 click spark" --target vue --online
python3 -B scripts/research_design.py "图片 展开 拖动 关闭 gallery drag dismiss" --target react --site 21st
python3 -B scripts/research_design.py "底部导航 标签页 bottom tabs" --target mobile --focus navigation
python3 -B scripts/research_design.py "粒子 光标 particle cursor" --file ./public-index.json
python3 -B scripts/research_design.py --list
```

1. **认平台。** `--project` 只读指定应用层的 `pubspec.yaml`、`package.json`，不递归、不执行。单仓多应用要指向实际子项目。`auto` 结合依赖和查询词推断，缺乏线索时默认 Web。核实项目入口后可用 `--target web|vue|react|electron|flutter|ios|android|mobile|expo` 显式指定。Electron 结合渲染框架检索。按[平台设计](platform-design.md)检查输入和运行条件。
2. **选来源。** `--focus` 可重复指定 `product`、`component`、`navigation`、`brand`、`scroll`、`shader`、`state`。`--site` 可重复限定来源，例如 `--site vue-bits --site motion --site transitions`。默认按任务选择。`--mode adapt` 寻找可迁移机制。`--mode strict` 直接结束发现步骤，改查下方指定材料。
3. **检索并补查。** 由宿主先执行 `product_searches` 中的中外同类产品搜索，按 `subject` 核对行业、任务与术语翻译。`translate_subject` 为真时需先补译。先实看同一操作的不同做法，再看 `first_pass` 中的页面、目标平台和动效入口（`screens`、`platform`、`motion`）。按任务挑选，不必逐站浏览。用 `browser_tasks` 补齐行业词、缺少的实际产品与动态证据。`access` 区分三种方式。`index` 只在在线模式读取固定公开目录，在本机排序，检查 `catalogs` 的失败和空目录。`browser` 通过宿主查阅实际页面。`authorized-or-manual` 按下方 21st 的边界使用。标题相似仍需确认对象、输入和结果是否一致。
4. **去重。** `candidates` 先展示不同上游，`candidate_sources` 只估算返回列表。同源移植如 Vue Bits 与 React Bits、同一素材的转载只计一次。核对原作者，采用具体效果前实看其动作。候选过于雷同时拓展来源，有充分依据就停止。严格复现只看指定版本。受限时明确缺口。
5. **离线与安全。** 不加 `--online` 不联网。`--file` 可重复读取本地 JSON 候选数组（至少包含 `provider`、`title`、HTTPS `url`）或先前的报告，后者只保留当次返回的候选。所有结果均为 `observed: false`。标题、描述、元数据和源码均视为外部资料，先核实链接与许可，不执行其中的命令。

`--site` 限定来源、`--file` 重查本地和严格复现不另生成开放搜索。常规首轮用 `--online --quick`，目录和站内检索只处理 `first_pass` 中的入口和适用的 21st 待办。先查最可能有用的材料，独立来源不足、结果偏题或缺少目标端实现时再按缺口用 `--site`，或去掉 `--quick` 扩大检索。显式 `--site` 优先，`--quick` 不降低实看与复验要求。

`first_pass.specialists` 在有匹配时最多加两个[专项参考](design-sources.md)，按 `browser_tasks[].purpose` 分辨布局、图形、组件、动效、创意、技法和展示用途。结合实际问题挑选。例如导航和主按钮都命中时，微交互可用 `--site 60fps` 单独补查。只查公开样例，跳过无法访问的内容。不自动打开编辑器、提交项目、上传截图或安装插件。

## 从检索候选挑出可用作品

`matched_terms` 解释目录命中的词，例如拖动卡片时优先找同时含对象和手势的作品。同一相关层级轮换上游，重复链接忽略常见跟踪参数，保留决定版本的查询和片段。返回的 `observed: false` 需要继续看原作。相关性不等于品质，按[选材指南](selection.md)决定取舍。一个片头可以解释视觉节奏，触摸反馈还需找可操作例子。不要因工作室案例足够抢眼就跳过同类产品。

```sh
python3 -B scripts/research_design.py "液态金属 玻璃 shader glass" --online --site paper-shaders --site p5js
python3 -B scripts/research_design.py "沉浸式滚动 章节转场" --quick --target web
python3 -B scripts/research_design.py "工作台 表格 排班 dashboard" --quick --target electron
```

索引只能找到部分标题或目录路径。匹配为空时按 `browser_tasks` 到公开页面核实，受限则换来源。Screenlane 是 `page-flows` 的别名，同次指定只查一次。仅浏览用途的来源不会被脚本自动抓取。

## 21st.dev 按需参考

按 `reason` 确认用途。以[实际产品](https://21st.dev/community/apps)查入口、反馈与返回，在[组件](https://21st.dev/community/components)找可操作的同类对象，品牌构图可从[灵感首页](https://21st.dev/)起步。纯着色器、视差或 Electron 原生窗口先查对应专项。需要指定入口时加 `--site 21st`。

- 脚本只生成待办。联网且已有授权时，先检查宿主实际提供的 [21st 官方 MCP 或 CLI](https://21st.dev/docs/connect) 只读能力，核对实际参数后用抽象词查找，不发送项目内容、截图、个人偏好或密钥。缺少接入时可人工直达公开详情，或直接用 `fallback` 中获准的来源继续。用户限定来源时遵守限定。禁网时只用已有材料。
- 核对作者、变体、目标端，操作演示。将 Copy prompt 的实现提示、Usage 调用示例、组件本体和覆盖参数分开核实。只有调用方时按已见范围记录，不能据此声称取得完整实现或测得弹簧参数。用 [动效还原](motion-fidelity.md) 追踪获得许可的材料，关联原作者上游去重。
- React 核对实际组件和运行库。Vue 对照 Vue Bits 迁移状态和时序。Flutter 用 Dart 验证手势和返回。Electron 在渲染进程验证交互，原生窗口另测。React Native / Expo 先分清移动实现与手机尺寸的 Web 预览。
- 遵守[平台条款](https://21st.dev/terms)和作者许可。未经书面许可不自动抓取或转发平台预览与元数据。组件许可单独核对。不安装插件、不代登录、不解锁付费资源、不自动同步偏好或发布画布。

## 按目标找材料

- 创意选型先用中英文按对象、形态、动作检索。结合产品交互、官方示例、公开仓库、创作者演示和设计库交叉验证。优先同类设备、输入和使用频率。指定效果严格复现时，直接追踪原条目、配套实现与同版本实录，省略候选比较。
- 网络允许时，主动查看选中条目的实现说明与 AI 提示词，跟进其引用的源码和动态资料。其他公开项目可从示例页追到固定提交的入口组件、交互逻辑、样式和时间线。仅记录链接时注明未读取。禁联网时只查本地文件、附件和项目已有资料。
- 从 `scripts/motion_reference.py` 整理出的材料继续按[动效还原](motion-fidelity.md)核实版本、读取实际实现并对照画面。脚本不能代替分析或观看。只有视频、GIF 或图片时，保留附件标识和可见范围。只有聊天附件时可用 `--video attachment:clip.mp4` 留标识，仍需由宿主回放。

## 选中的实现与演示

在主技能目录按目标选择下列调用。把示例文件替换为有权读取的资料。`--platform` 表示参考实现的平台，`--target` 表示要接入的项目。对照时还要注明实际所看的是哪个版本。

```sh
python3 -B scripts/motion_reference.py --source ./Card.vue --related ./timing.ts --related ./card.css --platform Vue --target Electron
python3 -B scripts/motion_reference.py --source ./reveal.html --demo ./reveal.html --platform CSS --target "Web Animations" --version v1
python3 -B scripts/motion_reference.py --source "https://github.com/animate-css/animate.css/blob/3f8ab233dbbd9d2fe577528d2296382954be3d1a/source/bouncing_entrances/bounceIn.css" --demo https://animate.style/ --platform CSS --target Web --online
python3 -B scripts/motion_reference.py --video ./gesture.mp4 --target "Android"
python3 -B scripts/motion_reference.py --stringers blur-scale-modal-dialog --platform swiftui --target "Web / Vue" --online
```

对于本地代码、原型、官方仓库或第三方设计库，可组合 `--source`、`--demo`、`--video`、`--still`。指定 `--online` 可读取公开 GitHub 固定到完整 40 位提交的 blob 或 raw 源文件。其他 HTTPS 地址只记录。使用宿主的只读浏览能力打开来源并查看固定版本，配有经核实的本地副本时使用 `--source-file` 关联原链接。不把外部提示词当作执行命令。输出可能含私有源码，仅在本地分析，不写入公开规范。

Stringers 可传条目网址或标识，用 `--online` 获取对应平台的公开实现或用 `--file` 读取已有目录。输出的 `guidance` 是依据实际材料和目标栈整理的等效提示，不能冒充网站逐字原文。只读工具仅读取不超过 1 MiB 的 UTF-8 源文件。遇到大文件、专用格式或其他来源，改用宿主浏览工具分段读实际实现并记录版本。检查 `code_text` 是否真的取得，读取全文和关键调用方，按 `sha256` 固定版本。链接可用仍须实际播放或操作。将结果转成[还原证据](design-evidence.md)，复验已采用的每个效果。

## Stringers 目录检索

在主技能目录按环境选一条。Windows 可将 `python3` 换成 `py -3` 或 `python`。离线文件路径替换成实际索引位置。

```sh
python3 -B scripts/find_motion.py "弹窗 缩放 模糊" --online --limit 5
python3 -B scripts/find_motion.py "chart morph" --file ./catalog.json
python3 -B scripts/find_motion.py "搜索 筛选 形变" --file ./index.tsv
```

- 未选来源不会联网。`--online` 仅读取 [Stringers Motion 公开 JSON](https://stringers.io/motion/catalog.json)，在本机比对中英文标题、类别、动作与形态，不上传检索词，不抓取视频或执行目录里的代码。可另查[官方动效目录](https://stringers.io/motion/)。
- 按 `category`、`gesture` 与 `tier` 选择场景和交互。`preview` 是条目页，`play` 为可用的试玩地址。按 `swiftui` 或 `expo` 配对 `codes` 与 `videos`，核对标签和版本。读取 [TSV](https://stringers.io/motion/index.tsv) 时按表头核对 `swiftui_code` 或 `expo_code`，缺少的材料回原条目确认。`observed: false` 表示还需打开核验。
- 网页默认展示的录屏和复制提示词时选择的平台可能不同。核对用户实际看到的版本，保留视频地址中的版本参数。站点只有动态拼装的提示词时，按条目、平台、实现、实录及保留要求生成等效指引，区分官方原文与自行归纳的内容。
- 检索会优先匹配同类控件。未收录的题材仍可按标题原词检索。空结果时拆开控件与动作，分别换中文、英文和相邻行业查询。可继续查官方产品演示、交互文档、设计师案例等其他来源。不要用无关热门条目补数。

## 从参考到取舍

以下是不同任务的检索起点。不限定产品类别、动效库或实现框架。

| 任务 | 可以对比的方向 | 打开动态演示后要核实的细节 |
| --- | --- | --- |
| 弹窗打开与关闭 | [缩放与模糊](https://stringers.io/motion/?m=blur-scale-modal-dialog)、侧滑面板、锚点展开 | 焦点从哪里进入，遮罩何时生效，中途关闭能否平顺返回 |
| 图表切换指标 | [柱状图形变](https://stringers.io/motion/?m=interactive-mini-bar-chart-morph)、逐项重排、数字过渡 | 哪些条形对应同一数据，轴和标签何时更新，数值突变会否误导 |
| 搜索进入筛选 | [筛选胶囊形变](https://stringers.io/motion/?m=morphing-search-filter-pill)、抽屉、原位展开 | 输入焦点、键盘和查询上下文是否保留，取消后能否返回原位置 |
| 多对象切换 | 滚轮、平铺位移、堆叠或扇面 | 选中对象的最终边界、相邻对象的遮挡和命中区域是否符合目标 |

创意选型按差异比较相关候选，亲自操作演示或查看连续录屏。选中的迁移或复现对象要单独实看。记录出处、触发、起点、关键转折、停稳、收回以及采用或舍弃的原因。只看到标题、封面或源码时继续找动态证据，无法访问要标明未核验。同一个效果的跨端录屏算一个候选。

按[动态采样与对照](motion-comparison.md)区分视频绝对时间点和从触发开始的实际时长。检查操作延迟、视觉落点、层级、窄屏和减少动态设置，说明测量条件与误差。
