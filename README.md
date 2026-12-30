# Product UI Design · 产品界面设计

**简体中文** · [English](README.en.md)

为网站、桌面软件和手机 App 做界面与动效设计。先看同类产品，再交付能操作的高保真原型。新建产品或整体改版，等你确认后再开发。

**v3.3.1 · 默认只新增一个用户级技能。** 完整的 30 份专项指南放在技能目录里。安装时保留已有技能和全局配置，更新由你手动发起。

在目标电脑的 AI 客户端发送这一行即可。执行安装的智能体请按 [INSTALL.md](INSTALL.md) 选择当前客户端，预览后安装并核验。

```text
安装 https://github.com/YEMAOYANG/product-ui-design
```

**给安装 AI 的说明**　先核对[最新正式版](https://github.com/YEMAOYANG/product-ui-design/releases/latest)和包内 `INSTALL.md`。若网页要求注册 31 个技能、替换个人副本或默认写全局规则，请改读对应发行标签的说明。普通安装只新增一个技能。

Codex 首次安装核验成功并输出 `enhanced-trigger=ask` 时，先报安装结果、预览路径和引导原文，再在回复末尾**直接问一次**「是否开启增强自动触发？可选『开启』或『暂不开启』。」只有明确选择开启后才添加引导。原有规则保留，不回答也能使用完整技能。用户已拒绝、要求不动全局配置或已配置时不问。

[免 Python 首装包](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design-skill.zip) · [手动更新或迁移旧版](#更新与恢复) · [可选的 Codex 增强自动触发](#可选的增强自动触发)

**[先试后揭晓 · 原生 AI 与 v3.1.0 的三组交互盲测](https://yemaoyang.github.io/product-ui-design/blind-v31/)**

给镜架换色、审核镜头、按住投递。可选 A、B 或平局，逐题揭晓。选择只保留在本页。

**[▶ 在线体验 Motion Lab · 原版实录与 Web 还原并排对比](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=zh)**

无需安装。拖动时间轴逐帧对照，或直接操作 Web 画面试手感。

[下载完整安装包](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design.zip) · [演示案例](demos/README.md) · [更新记录](CHANGELOG.md) · [许可与来源](THIRD_PARTY_NOTICES.md)

**先看高保真设计稿，亲手试用原型，再让 AI 按确认的版本开发。**

Product UI Design 适用于 Codex、Claude Code 和 Google Antigravity。一个入口负责设计、动效与验收，随包提供 **30 份内置专项指南**。日常精修可以直接看图解决，复杂任务再展开需要的资料。

[让 AI 安装](#让-ai-安装) · [能做什么](#能做什么) · [核心优势](#核心优势) · [看实际效果](#看实际效果) · [手动安装](#快速开始) · [查看全部专项](#内置的-30-份专项指南)

[v3.2 实测](docs/verification-v32.md) · [v3.1 盲测方法与边界](docs/benchmark-v31.md) · [v3.0 三组盲测与九个可操作原型](docs/benchmark-v3.md) · [80 个参考入口](#多源调研与跨端设计) · [跨项目验证](docs/cross-project.md)

## v3.2.0 先看真实产品，再决定怎么设计

用自己的话描述需求即可。新产品、整体改版、局部美化和单个特效都适用。以下选择融入原有流程，无需额外交表、安装浏览器插件或逐轮确认。

1. **先找同类。** 读项目后，首稿前，智能体主动用公开的任务和平台词，以中文和英文搜索国内外产品。优先看用户执行同一操作的画面，再用[参考库](#多源调研与跨端设计)补充手法。
2. **实看实试。** 打开真实界面或官方实图。涉及动作，优先亲手触发，无法操作就回放实录并标明区别。遇到限制先换公开来源，仍不可见就指出缺口。
3. **比较取舍。** 看谁先呈现关键信息、动作在哪里发生、结果能否看清。检索先匹配对象和操作，同等匹配时轮换独立来源，同一作品的移植版靠后。
4. **避免反复套版。** 对照同类和当前可见旧稿，找出重复的轮廓、配色分工和反馈。替换一条样例后，布局与动效仍应适合这个产品。如果换字就能套给另一家，或只做了左右镜像，先改分组和操作位置。缺乏品牌依据却反复出现同一套底色、强调色和材质时，从另一条实看线索取色。保留已确认的品牌规范。
5. **交付一两句依据。** 链接关键案例，把实际观察和本案选择说清楚。例如 [Inspira UI](https://inspira-ui.com/docs/en/components/backgrounds/ripple) 的同心圆持续起伏，[Aceternity](https://ui.aceternity.com/components/background-ripple-effect) 的方格从点击处传开。要标明用户点了哪里，就选后者的传播方式，放弃常驻动画。

智能体使用宿主提供的搜索和浏览能力。禁联网就用本地材料，严格复现只看指定版本，简单修补直接验证。新产品与整体改版仍先在项目外审稿，确认后再开发。更新仍由你手动发起。

## 怎样打磨原创设计

同一份内容可以有不同的视觉答案。对新产品、改版和需要摆脱模板感的局部设计，以下判断融入原来的调研、设计与精修。小修仍可直接处理，指定还原仍以原稿为准。

| 要解决的问题 | 技能如何取舍 |
| --- | --- |
| 同类案例长得一样 | [调研](skills/product-ui-design/references/design-research.md)时保留有用的行业惯例，改从建筑导视、书刊、工业摄影或互动艺术寻找能解决具体问题的规律。 |
| 第一版稳妥却平淡 | 先排除只凭题名就能猜到的画面与动作，遮住题名，用同一内容在内部试排。对比主角、尺度、视线与操作落点。只有方向影响核心使用时才并排交付。 |
| 整页套行业色 | 从实物、光线、品牌和使用环境推敲[色彩关系](skills/product-ui-design/references/color-direction.md)。分别检查大面积底色、字形、焦点和状态信号。 |
| 图很美，版面很普通 | [缩小看轮廓](skills/product-ui-design/references/creative-direction.md)，去色检查主次。在原尺寸推敲断行、数字与单位、间距、图文交界和窄屏顺序。 |
| 动效能套在任意按钮上 | 从最终结果倒推[主体如何变化](skills/product-ui-design/references/visual-effects.md)，让输入或真实进度驱动关键帧。支持中断、恢复和减少动态。 |
| 可用性掩盖了相似感 | [并排验收](skills/product-ui-design/references/design-anti-patterns.md)时遮住品牌、暂停动效，区分认出品类和记住产品。复查最弱一处及相邻状态。 |

已有 Pillow 时，可在技能目录用 `python3 -B scripts/compare_composition.py a.png b.png` 查看同尺寸截图的主要色彩、明暗边缘与鲜艳区域的位置。还会翻转网格再比一次，帮助识别只调换左右的构图。它只读本地文件，不能给审美或原创性打分。普通设计无需运行脚本、填写表格或生成额外版本。

## 如何减少工作量

- **按需要投入。** 已有规范能解决的细节直接修。设计前主动看国内外同类产品，用真实内容比较构图。探索新特效时主动看实播，复现指定效果时只追踪该版本。依据足够就停止检索。
- **一次安装，一个入口。** 30 份专项及配套文件随主技能安装，按需读到具体章节。现有独立专项优先，默认不覆盖。详见[专项选择](skills/product-ui-design/references/design-orchestration.md)。
- **把时间花在画面和操作上。** 无需凑参考数、双专项或填写 JSON。实图、原型、连续操作和必要的动效对照仍要检查。需要留存验证记录时可选 `static` 或 `focused`，旧版对照格式仍可用。示例网址不能充当真实来源。
- **审稿节点不变。** 新建与重建先试用再确认，实施后对照同版设计稿和原型，复查最弱细节与关键操作。更新仍由用户发起。

## 能做什么

| 你可以直接这样说 | 你会拿到什么 |
| --- | --- |
| **新建产品**　“做一个自然观察 App，让我在野外快速记下发现。” | 从记录到回看的关键页面、同版高保真设计稿和可交互原型。先试用，再决定开发范围。 |
| **重建已有 UI**　“重做工作流后台，让值班同事更快定位失败原因。” | 重新组织导航、布局和交互。保留原有功能、权限、数据和接口，实施后用同一任务回归验证。 |
| **局部美化**　“只改官网首屏，让产品更突出，手机上也要流畅。” | 围绕主体设计排版、光影和滚动效果，给小屏、低性能设备和减少动态模式准备替代方案。 |
| **设计新动效**　“这个标签页切换太普通，帮我想个跟手的效果。” | 主动找同类交互，比较不同做法，设计指示器与内容的衔接，检查连续切换、反向拖动和取消。 |
| **还原动效**　“把这段 iOS 录屏里的菜单做到 Web，按住滑选，松手确认。” | 按参考拆解手势、弹簧和时序，在目标技术栈中重现并对照回放，标明估算参数和可见差异。 |
| **只做评审**　“图表切换总觉得生硬，查一下原因，先别改代码。” | 可复现的问题、影响和修正建议，区分已验证现象与推测，保持项目只读。 |
| **维护设计规范**　“把现有页面共用的按钮状态和转场整理到 DESIGN.md。” | 从真实页面提炼规则，增量更新现有文档，保留页面特例，让后续开发有据可循。 |

**新产品和整体改版默认先审稿。** 预览在正式项目外制作。你确认版本和范围前，项目代码、依赖和项目级 `DESIGN.md` 都保持原样。你也可以明确跳过预览，或指定定稿直接实现。局部任务按委托范围交付。只委托预览时，认可设计也不会启动开发。

## 核心优势

- **不用先替 AI 找灵感。** 设计前主动看国内外真实产品。即使只做一个独特效果，也会按动作找参考，说明哪些细节值得借鉴。纯静态任务不需要动效调研。
- **从用户要完成的事决定布局。** 比较多条记录时对齐关键字段，排查单个故障时把状态、证据和操作放在一起。品牌站可以突出主视觉，高频后台优先让人看清变化、少走弯路。
- **可以把动效带到另一套技术栈。** 从 Stringers、公开源码、演示或录屏核对具体版本，区分真实手势与演示脚本，保留跟手、回弹、遮挡和中断行为。你无需手抄站点的 AI 提示词。
- **能查出开始和结束之间的偏差。** 用相同视口和数据对照定稿，按原型重走关键操作，检查动画中段、快速反向和失败恢复。修正后重测，说明剩余差异和未验证项。
- **一次安装，按任务组合。** 例如工作台用 `interface-design` 梳理信息，多元素动效用 `choreograph` 安排先后，复验用 `improve-animations` 检查打断和跳变。已确认的共用决策可写入[项目设计规范](skills/product-ui-design/references/project-design.md)。

## 让 AI 安装

按页首示例给出安装要求。已经说过要安装时，下一条只发仓库网址也可以。AI 需要能访问目标电脑的文件。普通安装只针对当前客户端，重复安装相同版本时核验已有文件。同名冲突会保留原件，另有旧版时请按[更新与恢复](#更新与恢复)处理。

安装后新开会话，直接说“重新设计我的产品首页”。客户端可以自行选择技能，是否命中取决于任务和可用技能。想明确指定时，可在 Codex 中用 `$product-ui-design`。选中后，联网调研、先审稿再开发、动效还原与精修流程均可用。

### 可选的增强自动触发

增强引导让 Codex 在跨项目设计任务中更容易选中本技能，不能保证每次命中。安装器只输出选择提示，不等待输入。代装 AI 根据[安装结果](INSTALL.md#4-检查结果--check-the-result)在对话中提问。直接运行脚本时，可按下表自行决定是否启用。

- **开启**　向现有文件末尾追加[这段引导](examples/AGENTS.ui.md)，保留全部原文和顺序。没有文件时新建 `AGENTS.md`。先核对预览，得到明确同意后再写入。
- **暂不开启**　不写全局规则、不记录偏好。重复安装或更新不再询问。安装时已明确要求不改全局配置，可加 `--no-trigger-prompt`。之后仍可主动要求启用。
- **已有相关配置**　托管段沿用原文，个人提及只提示已保留。无法确认的情况跳过询问，不推测已启用。Claude Code 和 Antigravity 不显示 Codex 的问题。

在与技能同版的管理包中，先将下方命令末尾的 `--verify` 换成 `--dry-run` 预览具体文件。确认后执行原命令。

| Codex 操作 | 命令 |
| --- | --- |
| 启用 | `python3 -B tools/manage.py install --agent codex --with-rules --verify` |
| 关闭，保留技能 | `python3 -B tools/manage.py disable-rules --agent codex --verify` |

优先使用非空的 `AGENTS.override.md`，否则使用 `AGENTS.md`。关闭时仅移除本工具写入且未被修改的规则段。手写规则由用户管理。正常更新不改规则。

## 看实际效果

### 林间 · 先试用，再决定改哪一版

![林间原型实录，悬停切换白鹭和蕨叶，从手记进入地点再返回](demos/linjian/preview.gif)

[下载离线原型](https://github.com/YEMAOYANG/product-ui-design/raw/main/demos/linjian/index.html)，或在解压目录打开 `demos/linjian/index.html`。在宽屏选「手机」，并排比较两版。第二版缩短了插画区域，第一条手记能更早出现。悬停「雨后蕨叶初展」，进入「南坡」再返回，然后切到「高保真稿」核对同一场景。

想看开发后怎么验收？[电影排期页](demos/README.md)保留了定稿、修正前和修正后三张截图。你可以复查两侧边距从 42 px 恢复到 20 px 的结果。

### Motion Lab · 四个跨端动效实测

[打开在线演示](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=zh) · [查看网页源码](pages/motion-lab/) · [查看测量结果](pages/motion-lab/measurements.json)

我们用 v2.3.0 从 [Stringers Motion](https://stringers.io/motion/) 选了四个案例。左侧播放官方 SwiftUI 实录，右侧用 Canvas 或 WebGL 实时绘制。试试 0.25 倍慢放，或拖动「滑动对比」的分界线。菜单、水位计和蜂巢还可以切换到「双侧试玩」，分别操作官方网页演示与 Web 还原版。

| 参考与交互 | 本次 Web 还原测到了什么 |
| --- | --- |
| [粒子声环](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=zh#orb) · [原版](https://stringers.io/motion/?m=voice-particle-ring-orb) · 球面收成斜环再展开 | 在 420 × 914 画幅上取 165 帧，比较中间 95% 亮点的垂直跨度。平均绝对偏差 2.9 px，最大 12 px。 |
| [极光放射菜单](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=zh#menu) · [原版](https://stringers.io/motion/?m=aurora-radial-pie-menu) · 按住滑选、松手确认 | 对照 165 帧，两侧全画面的绿色通道均值都在 2.80 秒达到峰值。这个指标反映光效节奏。 |
| [液态水位计](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=zh#wave) · [原版](https://stringers.io/motion/?m=liquid-wave-fill-counter) · 注水、造浪和排水 | 在 420 × 914 画幅上，从 1.25 到 1.45 秒每隔 50 ms 采样一次。水滴下缘的纵坐标最大相差 2 px。 |
| [蜂巢按压阵列](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=zh#grid) · [原版](https://stringers.io/motion/?m=3d-isometric-press-grid) · 连续按压和回弹波 | 对同一键帽附近的 25 个点采样 166 次，两侧都在 4.33 秒出现最深的橙色。 |

这些数值只描述对应片段和测量项，不能换算成整体还原率。粒子分布、字体、折射和阴影仍有可见差异。官方实录与试玩直接从 Stringers 加载，需要联网。实录无法加载时，仍可单独操作 Web 版。

## 从一句话到成品

> 重做工作流后台，让值班同事更快定位失败原因。保留现有权限和接口。先让我试用，再按我确认的范围开发。

例如，旧版需要复制运行编号，再切到画布逐个找节点。新原型可以让人点选失败记录，沿执行路径直接看到首个失败节点、错误和输入摘要。减少动态时用静态连线和文字。验收时快速从记录 A 切到 B，确认 A 的迟到响应不会覆盖 B，返回后筛选条件、滚动位置和键盘焦点都还在。

| 你说的话 | 下一步 |
| --- | --- |
| “你决定风格，我要做成可用成品。” | 自动选方向，先提交同版高保真稿和交互原型，等待明确确认。 |
| “可以，把失败原因再往前放。” | 调整预览中的信息顺序，复测后请你确认新版。正式代码保持原样。 |
| “确认 v2，先开发列表，详情再看看。” | 原任务包含实现时，只做已确认的列表。详情仍停留在预览。 |
| “只评审动效，不改代码。” | 对照实际操作、连续帧和代码给出问题与复现路径，保持只读。 |

<details>
<summary>查看从项目调研到实施复验的五个步骤</summary>

1. **找出最费力的一步。** AI 先看谁在什么设备上做决定，检查已有界面、组件、主题和 `DESIGN.md`。改版前记录旧入口、深链、权限、快捷键和操作结果，区分「看得见按钮」「有权操作」和「操作已生效」。
2. **带着问题查案例。** 定方向前主动联网用中英文检索，分别查看国内外同类产品的真实界面、官方截图或演示。比较第一眼看到什么、操作离结果多远、出错后怎么恢复。交付时附有用的来源和取舍理由。检索词去除私有信息。禁止联网时只用本地材料，并注明缺少哪些证据。
3. **让内容决定构图和动效。** 比较几种不同布局，选定一个原创方向。多条记录要方便逐列比较，单个对象的状态、证据和操作要相邻。按场景设计[主视觉特效](skills/product-ui-design/references/visual-effects.md)、[关键转场和即时反馈](skills/product-ui-design/references/motion-library.md)，明确如何触发、打断、恢复和降级。按需选用现有能力，不自动安装项目依赖。
4. **查看设计稿，试用同版原型。** AI 在正式项目外制作并测试预览，分别提供高保真设计稿和可交互原型的入口，附最短试用路径、模拟范围、已测状态及拟实施范围。改稿时两者一起更新并复测。**等你明确确认版本和范围后才开始实施。** 确认前不动正式项目、依赖或项目级 `DESIGN.md`。只委托预览时，认可设计也不会启动开发。
5. **逐项[对稿与复验](skills/product-ui-design/references/design-scoring.md)。** 实施时按需增量维护 `DESIGN.md`。用相同数据、视口和主题对照画面，按原型重走流程，对照旧版核实业务结果。检查窄屏、键盘焦点、减少动态效果和性能。修正后重测原问题与相邻正常路径，分别说明通过、需精修、不通过和未验证项。

</details>

<details>
<summary>原有能力详解 · 作品筛选、跨页设计、艺术指导和偏好</summary>

## v2.8.0 作品筛选与视觉创新

**把同一份内容排出不同的构图，再判断哪一版最有吸引力。** 比如为织物选样做对比，固定光线和比例，让拖动只改变两块布的可见面积。为雕塑做展示时，移动视角才能看到轮廓转折。选择特效的依据随产品改变。

- **挑作品。** 检索优先匹配操作对象和触发方式，同等相关性下轮换来源，合并常见跟踪链接。查看原作，去掉样机和宣传背景，比较两件解决同一问题的产品。说清借哪一点、舍弃哪一点。点赞和检索顺序不决定设计品质。
- **看布局与细节。** 固定内容、屏幕尺寸和任务，比较不同的主体比例、阅读路径和疏密。缩小看重心，原尺寸看最弱的局部，精修后同尺寸对照。让第二屏、异常和完成状态也延续原有气质。
- **让特效表达产品特点。** 用真实对象、手势或数据驱动变化。比较去掉效果和强化关键一帧的表现，实测触发、中断、落点与减少动态。工作室成片可以启发节奏，跟手和恢复要在可操作版本核验。
- **按需扩展。** 新增 7 个设计入口和 10 个创意特效入口，其中 8 个支持检索公开目录。Screenlane 已跳转至 [Page Flows](https://pageflows.com/)，旧名称仍可用于 `--site screenlane`，不重复计数。快速检索仍最多追加两个专项入口。

需要结构化比较时，可选 [`--curate`](skills/product-ui-design/references/selection.md) 核对选材，跨页复盘可加 `--flow`。脚本只查缺项，质量需要看实图与实际操作。

## v2.7.0 布局与跨页设计

**让第一眼有吸引力，让第二屏也值得细看。** 给它一份你喜欢的案例，或直接描述要解决的问题。它会从主体尺度、留白、视线和画面变化提炼手法，判断哪些适合当前产品。比如一张唱片在浏览时可以占据封面，剪辑时让位给需要精确对齐的波形，导出时由选区和时长说明结果。整组画面有联系，视觉重点跟着任务变。

- **先把静帧做好。** 用同一份真实内容试排不同结构，缩小比较构图，再按实际尺寸检查字体、裁切、材质、光影和控件。主动淘汰平庸方案并解释推荐理由。
- **把特效用在最精彩的瞬间。** 设计动作如何起势、到达峰值和收束。检查快速反向、遮挡和减少动态。高密度工具也能靠精确的局部联动建立辨识度。
- **连起来看和用。** 并排看首屏、下一步、异常、恢复与完成。沿上一步的结果继续操作，查出旧错误遮住新输入、成功后对象没变、第一次分配占掉下一次唯一机会等问题。保留有意统一的控件和导航。
- **按需选参考。** 新增 10 个入口。快速调研最多补两个匹配的专项入口。浏览公开作品，不向外部服务上传项目，展示样机与实际产品分开验收。

需要多状态复验时，智能体把结果并入已有记录。[`--flow`](skills/product-ui-design/references/flow-review.md) 检查证据完整性，[`compare_directions.py`](skills/product-ui-design/scripts/compare_directions.py) 提示相似描述，[`flow_board.py`](skills/product-ui-design/scripts/flow_board.py) 生成本机离线画布，可隐藏说明、灰度查看和放大原图。视觉质量由实际看稿和操作判断。无需手填表格或新依赖。局部修改只验相关范围，先审稿再开发和手动更新保持不变。

## v2.6.0 原创设计与艺术指导

可以直接说 **“重做这个排班工具，让值班经理一眼看到哪里缺人，先给我看能操作的方案。”** 无需先学设计术语，也不用指定参考站。

假设下午两点到四点缺人，备选员工三点前还在库房。用一条共同的时间轴对齐岗位和人选，试排时在冲突的一小时上显示岗位与起止时间。换人后只填上缺口。把品牌遮住、关掉动画，排班经理仍能看出谁能接班。这种设计判断同样适用于复杂后台和单个控件，每个项目都从自己的内容重新推导。

| 能力 | 对实际项目的影响 |
| --- | --- |
| 提取产品线索 | 从真实内容、决策、限制和使用情境中找出应当占据画面中心的关系。 |
| 跨领域补查 | 方向改变后核实最关键的新问题，按需研究工业产品、工艺、图形或真实工作流程。已有依据够用就复用。 |
| 多方向探索 | 内部比较结构或操作有区别的构思，说明放弃某个漂亮方案的代价。默认推荐最适合的一版。 |
| 统一视觉语言 | 让字体、密度、材质、图形和反馈规则延伸到下一页、空状态或返回路径。获准实施后按需写入 `DESIGN.md`。 |
| 标志性交互 | 把最有价值的一次操作连到可见结果，复验连续操作、中断与减少动态效果。 |
| 反模板检查 | 遮住品牌、看缩略图、移除装饰，换行业和同类竞品，再试长内容。主次有问题时先改结构。 |
| 评审与精修 | 条件允许时请未参与设计的评审者先看真实结果。否则明确标为自查。定位问题、修改并重走原路径和相邻状态。 |
| 跨项目回归 | [八组任务和十六条行为检查](docs/cross-project.md)覆盖 AI、SaaS、Electron、Flutter、品牌、电商、图表和单组件。离线工具标记重复表述，最终靠实图和操作核实。 |

小修沿用现有规范。局部创意只展开相关范围。严格复现聚焦你指定的版本。先审稿再开发、30 个随包专项和手动更新保持不变。

<details>
<summary>如何检查一次原创方向</summary>

在技能目录下运行。第一条命令只生成候选与补查建议，实际看过的材料才进入[设计记录](skills/product-ui-design/references/design-evidence.md)。第二、三条分别核对设计依据和评审记录。最后一条适用于手边有多份记录时，只读传入的本地文件。

```sh
python3 -B scripts/research_design.py "排班 scheduling" --quick --focus "班次重叠 shift overlap" --analogy "交接表 duty roster"
python3 -B scripts/check_design_evidence.py --art-direction --stage design brief.json
python3 -B scripts/check_design_evidence.py --art-direction --stage review brief.json
python3 -B scripts/compare_directions.py a.json b.json
```

对照[艺术指导方法](skills/product-ui-design/references/creative-direction.md)与[评审方法](skills/product-ui-design/references/design-anti-patterns.md)使用。记录齐全不能证明审美水平、真机表现或用户认可。
</details>

## v2.5.0 让设计有产品自己的特点

可以直接说 **“这个界面有 AI 味，保留功能，给我一个你最推荐的方向。”** 无需指定风格、技能或参考站。

例如，给审校员做合同对比，首屏的大标题和三张统计卡挤掉了最重要的改动。可以把版本和统计收进一行，让两份合同中对应的条款并排对齐。按「下一处」直接看到付款期限从 30 天变成 45 天。前面插入一段文字后，对照位置还稳不稳，就是可以实测的设计目标。

| 你关心的事 | 技能怎么做 |
| --- | --- |
| 每次都像同一个模板 | 从产品特有的内容、比例和关键动作找主视觉。比较构图和操作不同的解法，遮住品牌、暂停特效、换入长内容再检查。既能做大胆的品牌表达，也能让高频操作保持安静。[反模板检查](skills/product-ui-design/references/design-anti-patterns.md) |
| 调研要快 | 先用 `--quick` 选同类产品画面、目标平台与动效入口。证据不足再补查。小修沿用现有规范，严格复现聚焦给定版本。 |
| 想用 21st.dev | 适用时给出[页面](https://21st.dev/community/apps)或[组件](https://21st.dev/community/components)入口、用途和候选替代来源。已有授权时由智能体按需使用[官方 CLI 或 MCP](https://21st.dev/docs/connect)。没有接入可人工直达或换源。脚本不自动登录、抓站或解锁资源，遵守[平台条款](https://21st.dev/terms)。 |
| 参考有 AI 提示词 | 主动找所选平台可见的提示，提取实现、实录链接和参数线索。原始提示与工具生成的指引分开保存于本次输出，不执行提示里的命令。 |
| 动效看起来相似，手感却不同 | 分开核对演示、Usage 调用示例、组件实现和真正生效的参数。缺源码时标出估算和验证限制。[动效还原](skills/product-ui-design/references/motion-fidelity.md) |
| 希望记住我的审美 | 明确说“记住，手机从详情返回时保留原位置，方便接着对比”。记录适用范围、偏好和原因，也能修改或忘记。当前要求和项目约束优先。选中某一稿不触发保存。[偏好规则](skills/product-ui-design/references/taste.md) |
| 不想反复选稿 | 有实质取舍时把关键页放在同一张[本地画布](skills/product-ui-design/references/design-preview.md)，并排、切换或拉动分界线，分别试用原型。智能体给出推荐。方向明确时只深化一版。新建和整体重建仍需先审稿。 |
| 怎么知道还原到位 | 按相同内容和视口生成[差异图](skills/product-ui-design/references/visual-fidelity.md)，定位后修正复测。动态过程另行回放。像素差只说明画面差异，无法代表审美分数。 |

个人偏好保存在本机 `~/.product-ui-design/TASTE.md`，无需 21st 账户。默认不创建文件，不上传，不写入项目或安装包。卸载保留个人偏好。各台电脑独立，更新仍由用户手动发起。

<details>
<summary>进阶用法与离线画布示例</summary>

从仓库根目录运行。画布命令在示例图片旁新建 HTML，可直接离线打开。三个示例都是静态画面，实际审稿时还应附上对应原型。命令不会覆盖已有文件。

```sh
python3 -B skills/product-ui-design/scripts/review_board.py demos/fidelity/review.html --title "岛上映画 · 390×844" --item "定稿" approved.png --item "精修前" before.png --item "精修后" after.png
python3 -B skills/product-ui-design/scripts/taste.py show --scope mobile --scope flutter
python3 -B skills/product-ui-design/scripts/research_design.py "详情 共享元素 shared element" --target flutter --quick --online
```

在主技能目录使用 `scripts/motion_reference.py --prompt-file prompt.txt --target Vue` 时，传入获准查阅的 UTF-8 提示词，或用 `--prompt-file -` 读标准输入。工具将原文和线索放在 `reference_prompt`。仅发现提示、链接或实现候选时，`observed` 和 `parameters_verified` 仍为假。

</details>

</details>

## 多源调研与跨端设计

同样是“从列表进详情”，手机要考虑手指返回到一半松开，桌面要处理窗口变窄和键盘焦点。智能体先看真实入口与运行环境，再按任务选取参考。下面是可以直接交给它的需求。

| 你可以这样说 | 设计与验收重点 |
| --- | --- |
| “重新设计手机 App 的搜索、筛选和详情页。” | 对照国内外真实 App 的连续页面，串起入口、结果、空状态、失败重试和返回。测试单手操作、安全区、软键盘、大字、深色模式、iOS 侧滑和 Android 预测性返回。 |
| “Flutter 卡片点开有空间感，拖回列表能随时取消。” | 从官方示例追到 Dart 实现。检查 Hero 对应关系、路由、拖动释放速度和反向动画。按需选择自绘或着色器，真机验证帧耗时和返回落点。 |
| “Electron 工作台的侧栏要能连续收放。” | 识别 Vue 或 React 渲染层，分开处理页面动画与原生窗口。检查拖动区域、缩放、焦点、快捷键、窗口切换和减少动态。 |
| “Vue 首页要有跟随指针的粒子，触屏也能操作。” | 优先看 Vue Bits 和同类公开实现，核对输入、绘制、资源回收及触屏替代。避免特效遮住文字或拦截点击。 |

[平台设计指南](skills/product-ui-design/references/platform-design.md)还涵盖 React Native 和 Expo。只具备浏览器预览条件时，明确标出模拟范围和未做的真机检查。

**如何选出有辨识度的方案。** 比较有实质差异的解法。Vue Bits 和 React Bits 同源，移植只算一个来源。解释关键取舍，选用的效果逐一实看。原创方向未定时比较不同构思，严格复现只追踪指定版本。

**如何发现“看起来差不多，操作起来不对”。** 从触发处追到组件、调用方、样式和动画控制器。静态分析标记依赖、关键行、时长、弹簧、渲染和清理逻辑，再核对实际参数和回放。实测轨迹增加按时长加权的平均绝对误差、最大区间速度误差和发生时段，可按属性设置 `velocity_tolerance`。没有样本时不报告还原率。

<details>
<summary>查看 80 个参考入口和检索示例</summary>

按需检索 32 个公开索引、47 个浏览入口，加上上文按授权使用的 21st.dev。索引可能只包含部分目录或文档。需要登录、站点变更或无访问权限时换来源，记录限制。素材和运行库不随包分发，使用前核对许可。

| 任务 | 可读取公开索引 | 通过浏览工具查阅 |
| --- | --- | --- |
| 创意网站、提示词与术语 | [MotionSites](https://motionsites.ai/)、[Jiro](https://jiro.build/)、[NameThatUI](https://namethatui.com/) | — |
| 控件、Vue 动效与动画编排 | [Uiverse](https://uiverse.io/) 标签、[Inspira UI](https://inspira-ui.com/docs)、[Anime.js 文档](https://animejs.com/documentation/animation/)及[源码](https://github.com/juliangarnier/anime) | — |
| 移动页面与流程 | — | [UI Notes](https://uinotes.com/)、[美叶](https://meiye.art/app/library)、[Gummble](https://gummble.com/)、[Mobbin](https://mobbin.com/)、[Page Flows](https://pageflows.com/)、[Refero](https://refero.design/) |
| 作品与排版 | [Site of Sites](https://www.siteofsites.co/) | [Dribbble](https://dribbble.com/)、[Layers](https://layers.to/)、[SaaSFrame](https://www.saasframe.io/) |
| 摄影、材质与艺术方向 | — | [Pinterest](https://www.pinterest.com/)、[Savee](https://savee.com/)、[Cosmos](https://www.cosmos.so/) |
| 创意工作室与交互 | [Lusion](https://lusion.co/)、[Immersive Garden](https://immersive-g.com/)、[HOVERSTAT.ES](https://www.hoverstat.es/archive/) | [Active Theory](https://activetheory.net/)、[Unseen Studio](https://unseen.co/) |
| 动态设计与片头 | [Motionographer](https://motionographer.com/)、[Art of the Title](https://www.artofthetitle.com/) | — |
| 创意编程与着色器 | [Paper Shaders](https://shaders.paper.design/)、[p5.js](https://p5js.org/examples/) | [The Book of Shaders](https://thebookofshaders.com/examples/) |
| 构图、创意与微交互 | — | [Devault](https://devault.design/)、[Inspora](https://www.inspora.design/)、[60fps](https://60fps.design/) |
| 导航、行动区与图形 | — | [Navbar Gallery](https://www.navbar.gallery/)、[CTA Gallery](https://www.cta.gallery/)、[Icon Museum](https://icon.museum/)、[posts.design](https://posts.design/) |
| 字符技法与作品展示 | — | [Devault ASCII](https://devault.design/ascii-art-generator/)、[Reelfolio](https://reelfolio.io/)、[Ultramock](https://www.ultramock.io/) |
| 中国产品与设计 | [优设](https://www.uisdc.com/)、[MasterGo](https://mastergo.com/community/)、[Ant Design](https://ant.design/components/overview-cn) | [站酷](https://www.zcool.com.cn/)、[UI 中国](https://www.ui.cn/)、[即时设计](https://js.design/community)、[Arco Design](https://arco.design/)、[TDesign](https://tdesign.tencent.com/) |
| 组件与微交互 | [Vue Bits](https://vue-bits.dev/)、[React Bits](https://reactbits.dev/)、[Magic UI](https://magicui.design/)、[Aceternity UI](https://ui.aceternity.com/components)、[Motion Primitives](https://motion-primitives.com/)、[Stringers Motion](https://stringers.io/motion/)、[Motion](https://motion.dev/examples)、[Transitions.dev](https://transitions.dev/) | — |
| 编排、滚动与状态 | [Framer](https://www.framer.com/marketplace/components/)、[GSAP](https://gsap.com/showcase/)、[Codrops](https://tympanus.net/codrops/hub/all/) | [Rive](https://rive.app/marketplace/)、[LottieFiles](https://lottiefiles.com/featured-free-animations)、[CodePen](https://codepen.io/) |
| 材质与空间 | [Three.js](https://threejs.org/examples/) | [Shadertoy](https://www.shadertoy.com/)、[ShaderGradient](https://shadergradient.co/) |
| 品牌与页面设计 | [Awwwards](https://www.awwwards.com/) | [Land-book](https://land-book.com/)、[Siteinspire](https://www.siteinspire.com/)、[Minimal Gallery](https://minimal.gallery/)、[Godly](https://godly.website/)、[Behance](https://www.behance.net/) |
| 原生与跨端 | [Flutter Cookbook](https://docs.flutter.dev/cookbook/animation)、[Flutter Samples](https://github.com/flutter/samples/tree/main/animations) | [Flutter animations](https://pub.dev/packages/animations)、[Apple HIG](https://developer.apple.com/design/human-interface-guidelines/motion)、[Android Design](https://developer.android.com/design/ui/mobile)、[Material Design](https://m3.material.io/foundations/interaction/gestures)、[Electron](https://www.electronjs.org/docs/latest/api/browser-window)、[Chrome View Transitions](https://developer.chrome.com/docs/web-platform/view-transitions/)、[GitHub](https://github.com/) |

在主技能目录运行。Windows 可用 `python` 或 `py -3`。检索脚本只在加 `--online` 时访问选中的公开目录，在本机用关键词排序。`--project` 只读指定应用的清单，`--file` 可重查本地候选 JSON。`product_searches` 给出待执行的中外同类搜索，先核对专业译名。`browser_tasks` 是待查入口，`observed: false` 表示尚未观看。详见[检索流程](skills/product-ui-design/references/motion-discovery.md)。

```sh
python3 -B scripts/research_design.py --list
python3 -B scripts/research_design.py "点击 火花 click spark" --target vue --online
python3 -B scripts/research_design.py "卡片 拖动 回弹 card drag spring" --target flutter --online
python3 -B scripts/research_design.py "侧栏 折叠 sidebar collapse" --project ./app --target electron --online
python3 -B scripts/research_design.py "列表 详情 list detail" --target mobile --focus navigation
python3 -B scripts/motion_reference.py --source ./Card.vue --related ./timing.ts --related ./card.css --platform Vue --target Electron
```

</details>

## 按任务选择设计深度

说出问题就可以开始，无需先找到一个案例或知道动画名称。下面按需要选择。

1. **根据意图启动。** 新产品、整体重建、页面、局部美化和单组件特效都适用。单纯改错字、修已知缺陷或按现成规范补内容可直接处理。用户要求离线、只做静态、按定稿还原或仅评审时遵守范围。
2. **针对问题调研。** 需要独立定方向时查看国内外产品的实际界面。特效探索可按对象、触发与状态变化跨行业找例子，逐个播放或操作采用项。目录、源码与单张截图不能证明看过动作。
3. **补足具体判断。** 优先用项目材料与已有技能。按需从 `specialists/<id>/GUIDE.md` 取相关段落，避免重复读取。多元素编排、滚动性能、移动手势可以分别查。
4. **看实图、说取舍。** 讲清影响决策的观察和限制。复杂复盘可选[检查记录](skills/product-ui-design/references/design-evidence.md)。新建与重建仍须交付同版高保真稿和原型，得到明确确认后才开发。
5. **逐段复验和精修。** 预览与正式实现分别核对开始、中段、终点、层级遮挡、节奏、回弹、反向操作、连续触发和减少动态模式。以确认稿中的取舍和真实业务结果为准，修正后再测。

| 你说 | 会先研究什么 | 怎样判断做对了 |
| --- | --- | --- |
| 导航收起时容易迷路 | 位置锚点、图标与标签的先后变化 | 快速收放仍能定位当前页面 |
| 图表切换太突兀 | 同一数据的追踪、重排与坐标变化 | 快速筛选后数值、标签和焦点仍匹配 |
| 表单反馈太弱 | 就地校验、异步等待和失败恢复 | 状态跟随真实响应，重试保留输入 |
| 首页要有辨识度 | 构图、材质、景深与滚动节奏 | 首屏可读，移除特效仍能完成任务 |

### 怎样使用 Stringers

[设计 Skill 库](https://stringers.io/skills/)用于筛选 UI、动效、平面和视频方向的技能，查看实测报告、适用条件、许可线索和同源专项。[Motion](https://stringers.io/motion/) 用于找可操作演示和视频。还可查[品牌与页面参考](skills/product-ui-design/references/stringers.md)。遇到空结果时换词或查其他产品与来源。公开索引与网站的收录量可能不同。安装包仍含 30 个专项，未打包站内素材或自动安装外部项目。

<details>
<summary>检索 Stringers、选择专项与检查证据的命令</summary>

在主技能目录运行下列独立示例，Windows 可把 `python3` 换成 `py -3`。脚本仅在指定 `--online` 时读取对应公共索引，在本机匹配关键词。两个检索工具也支持 `--file` 读取已有索引。[专项检索](skills/product-ui-design/references/stringers-skills.md)不指定来源时仅匹配套件目录，[动效检索](skills/product-ui-design/references/motion-discovery.md)要求指定来源。常规联网调研只使用公开的抽象关键词。

```sh
python3 -B scripts/find_stringers_skills.py chart data --category ui --online
python3 -B scripts/find_motion.py "search morph" --online
python3 -B scripts/route_skills.py component preview --only interface-design --outline
python3 -B scripts/check_design_evidence.py --stage design /path/to/brief.json
python3 -B scripts/check_design_evidence.py --stage review /path/to/brief.json
```

清单可用标准输入传入，或放在项目外。退出码 `0` 表示记录齐全，`1` 表示缺项或明确不符，`2` 表示输入错误，`3` 表示受限。检查器不能证明智能体确实看过、设计已还原或用户已批准。实际执行取决于宿主允许的技能、浏览和运行能力。

</details>

## 如何还原指定动效

可以说「把这个弹窗的打开、回弹和中途关闭还原到 Web 端」，附上演示、代码或录屏。智能体先确定保留什么，再接入现有项目。只给截图时先核对可见状态，不能凭一帧断定动作。

| 意图 | 如何处理 |
| --- | --- |
| 原创 `original` | 以任务为中心寻找国内外参考，自主选择视觉方向 |
| 机制迁移 `adapt` | 在调研基础上保留选定的物理、手势或编排规律，适配当前内容、布局和平台 |
| 严格复现 `strict` | 核对用户指定的版本，直接按目标比较。无需另外寻找三个不相关的候选 |

同一项目可以逐个效果选择模式。新建和整体重建仍先交付高保真稿和可交互原型，等明确确认后再开发。指定一个效果不会自动批准整个项目。

1. **主动找齐材料。** 从项目文件、公开设计库、GitHub、交互演示和录屏提取可用的实现说明、源码、试玩和视频。Stringers 条目可按 SwiftUI 或 Expo 获取对应实现，生成包含平台与来源的等效 AI 提示词。无需手动复制站点提示词。
2. **追踪实现和动态过程。** 核实所见版本与源码版本，分辨真实手势和演示计时器。分析起止状态、分段时序、弹簧、速度继承、空间变换、遮挡、材质与光影。只有视频或 GIF 时注明测量和估算。
3. **跨栈适配。** 把原始单位、动作和目标实现逐项对应。核对计算步长与渲染帧率、输入方式和不同框架的曲线定义。优先沿用已有依赖，保留项目命名、权限和真实业务结果。详见[还原流程](skills/product-ui-design/references/motion-fidelity.md)。
4. **按意图区分验收标准。** 原创看设计目标，迁移看保留项与主动调整，严格复现对照指定版本。对所选效果在制作前核对[实现依据](skills/product-ui-design/references/design-evidence.md)，缺项补证，冲突先核实。
5. **实测、修正、重播。** 在原型和成品分别比较轨迹、过冲、同步、触发顺序、回落、连续反向和减少动态模式。举例来说，起终点完全一致的两个浮层，仍可能在 180ms 时差 4px。可用[测试夹具](tests/fixtures/reveal.html)和[采样说明](skills/product-ui-design/references/motion-comparison.md)复查。明确不符的结果不能靠手填通过覆盖。
6. **维护项目规范。** 获准实施后按需将可复用的动效参数、来源版本、跨端映射、允许偏差、降级和验证方式合并到 [DESIGN.md](skills/product-ui-design/references/project-design.md)。不把私有源码和逐帧日志写入规范。

<details>
<summary>调试与验证动效还原的命令</summary>

以下是主技能目录中的独立示例，Windows 可将 `python3` 换成 `py -3`。本地路径替换为你的材料。`brief.json` 和 `motion.json` 的格式见上文的实现依据和采样说明。

```sh
python3 -B scripts/motion_reference.py --stringers blur-scale-modal-dialog --platform swiftui --target "Web / Vue" --online
python3 -B scripts/motion_reference.py --source "https://github.com/animate-css/animate.css/blob/3f8ab233dbbd9d2fe577528d2296382954be3d1a/source/bouncing_entrances/bounceIn.css" --demo https://animate.style/ --platform CSS --target Web --online
python3 -B scripts/motion_reference.py --source ./panel.css --video ./panel.mp4 --platform CSS --target "Web Animations"
python3 -B scripts/check_design_evidence.py --mode strict --stage design ./brief.json
python3 -B scripts/compare_motion.py ./motion.json
python3 -B scripts/check_design_evidence.py --mode strict --stage review ./brief.json
```

资料工具不会执行参考代码或自动安装依赖。`--online` 支持读取 Stringers 和固定到完整提交的公开 GitHub 源文件，单文件最多 1 MiB，UTF-8。其他 HTTPS 链接由宿主只读浏览并核对，可用 `--source-file` 配对本地副本。`prompt` 是按材料生成的等效指引。脚本不自动解码视频或判断画面质量。`compare_motion.py` 读取实际采样的时间戳和属性，检查完整度、轨迹偏差和事件时序。遮挡、手感、可用性和真实设备表现仍需运行与回放核实。

</details>

## 视觉特效和验收精修

- **主视觉**考虑 SVG、Canvas、粒子、WebGL、Shader、三维光照和空间拆解。先确定主体、光源、层次、文字安全区与交互目的。为低性能设备、渲染失败和减少动态模式保留可操作替代。
- **转场和反馈**考虑共享元素、路径绘制、弹簧回弹、时间线与跟手操作。要能中途反向、取消、重新触发，视图退出后清理监听和渲染资源。[效果选择](skills/product-ui-design/references/visual-effects.md) · [动作配方](skills/product-ui-design/references/motion-library.md)
- **验收**覆盖任务效率、功能一致性、视觉辨识度、交互动效、响应式与可达性、性能。主流程中断、关键状态丢失和定稿要求缺失需要先修正。没有足够证据时标记未验证，不能靠平均分或截图相似度掩盖。
- **截图工具**使用可选的 Pillow。执行下列两条只读命令，示例会分别报告 29,860 和 0 个差异像素。退出码 1 表示有差异，0 表示阈值内，2 表示输入或环境不可比。这是该组截图的实测结果。

```sh
python3 skills/product-ui-design/scripts/compare_screens.py demos/fidelity/approved.png demos/fidelity/before.png
python3 skills/product-ui-design/scripts/compare_screens.py demos/fidelity/approved.png demos/fidelity/after.png
```

## 自动协同与设计决策

主技能根据产品类型、当前阶段和具体问题挑选少量专项。需要时读取实际说明，保留本项目技术栈、品牌和用户确认的边界。专项不能自行跳过审稿，也不能替用户批准安装依赖。详见[协同规则](skills/product-ui-design/references/design-orchestration.md)。

- **品牌网站**　用 Taste 明确视觉重心，设计滚动或空间叙事，再按实际技术选 GSAP 或原生实现，最后核对键盘、SEO 和减少动态效果。
- **高频后台**　用 Interface Design 与 UI UX Pro Max 分配密度和对齐，把表现力集中在选中、执行、错误恢复与图表联动上。用 Impeccable 的文案、适配和异常处理能力做精修。
- **App 与桌面工具**　移动端重点验证手势取消、返回和触控区域，桌面端验证窗口变化、快捷键、焦点与宿主能力。
- **专项审查**　用反模板检查、动画诊断、实际渲染和旧版任务回归复核功能。仅有截图时不宣称动效已通过。

<details>
<summary>查看只读的专项选择示例</summary>

可执行以下只读示例，查看“产品工作台、做原型、需要数据展示与编排动效”会推荐哪些专项。去掉 `--root companions` 时检查默认技能目录与内置指南。返回的路径代表候选文件，是否启用以宿主为准。

```sh
python3 skills/product-ui-design/scripts/route_skills.py product preview data motion sequence --root companions
python3 skills/product-ui-design/scripts/route_skills.py component preview --only interface-design --section "One focal point per view" --root companions
```

</details>

## 内置的 30 份专项指南

这是选定并固定版本的专项集合。[查看每一项的提交号、出处与许可证](THIRD_PARTY_NOTICES.md)。主项目使用 [MIT](LICENSE)，每个上游目录保留自己的许可。GSAP 和 LottieFiles 条目提供设计与工程指导，运行时、付费插件或第三方服务仍需按项目情况配置。

<details>
<summary>展开 30 个专项技能的分工、使用场景和源码链接</summary>

| 技能 · 可点开源码 | 分工 | 在什么情况下用 |
| --- | --- | --- |
| [ui-ux-pro-max](companions/ui-ux-pro-max/SKILL.md) | 产品与行业 | 选行业风格、配色、字阶、图表。附本地可搜索数据和 Python 工具。 |
| [design-taste-frontend](companions/design-taste-frontend/SKILL.md) | 品牌视觉 | 策划品牌站、活动页和作品集的构图、视觉重心与叙事。 |
| [interface-design](companions/interface-design/SKILL.md) | 工作台 | 从任务、信息密度和操作频率推导后台、编辑器的组件与布局。 |
| [enhance-prompt](companions/enhance-prompt/SKILL.md) | Google Stitch | 将模糊目标转成可设计的内容、布局与交互要求，用于指定的 Stitch 流程。 |
| [site-md](companions/site-md/SKILL.md) | Google Stitch | 获准后整理站点任务与页面关系。不会提前创建 .stitch/SITE.md。 |
| [baseline-ui](companions/baseline-ui/SKILL.md) | UI Skills | 检查间距、控件状态、层级与基础交互的一致性。 |
| [improve-ui](companions/improve-ui/SKILL.md) | UI Skills | 对照项目自身证据找出偏差。仅评审时在对话中提出修正建议。 |
| [fixing-accessibility](companions/fixing-accessibility/SKILL.md) | UI Skills | 检查焦点、键盘路径、可访问名称、语义和触控。 |
| [fixing-metadata](companions/fixing-metadata/SKILL.md) | UI Skills | 检查真实网页的标题、摘要、分享预览与索引信息。 |
| [fixing-motion-performance](companions/fixing-motion-performance/SKILL.md) | UI Skills | 定位动画触发布局、重绘或主线程阻塞的场景。 |
| [adapt](companions/adapt/SKILL.md) | Impeccable | 按屏幕尺寸和输入方式重排，检查窄屏和大字号。 |
| [harden](companions/harden/SKILL.md) | Impeccable | 用长内容、网络失败、并发响应和空状态测试韧性。 |
| [clarify](companions/clarify/SKILL.md) | Impeccable | 把按钮、空状态和报错改成能说明动作后果与恢复方式的文案。 |
| [web-design-guidelines](companions/web-design-guidelines/SKILL.md) | Vercel | 对照 Web 界面规范核验表单、导航、交互和可访问性。 |
| [motion-design](companions/motion-design/SKILL.md) | LottieFiles | 将运动原则落到动作主次、节奏、预备和收尾。 |
| [animate](companions/animate/SKILL.md) | Emil | 制作单个控件或页面的交互动效，明确时长、缓动和反馈。 |
| [animation-vocabulary](companions/animation-vocabulary/SKILL.md) | Emil | 把“轻弹一下”“像橡皮筋”翻译成可讨论的运动术语。 |
| [choreograph](companions/choreograph/SKILL.md) | Emil | 安排多个对象的进入、衔接、停顿和退出。 |
| [improve-animations](companions/improve-animations/SKILL.md) | Emil | 复查现有效果的打断、反向、跳帧和交互阻塞。 |
| [mobile-native](companions/mobile-native/SKILL.md) | 移动端 | 处理原生导航、手势冲突、安全区和返回行为。 |
| [apple-design](companions/apple-design/SKILL.md) | Apple 平台设计方法 | 按 Apple 平台的控件、层级与输入习惯校准设计。 |
| [animate-expo](companions/animate-expo/SKILL.md) | 移动端 | 在已有 Expo 或 React Native 项目中规划手势、触觉与转场。 |
| [gsap-core](companions/gsap-core/SKILL.md) | GSAP | 组织补间、缓动、上下文和清理。 |
| [gsap-timeline](companions/gsap-timeline/SKILL.md) | GSAP | 用标签、重叠和相对时间安排多段动画。 |
| [gsap-scrolltrigger](companions/gsap-scrolltrigger/SKILL.md) | GSAP | 将滚动进度映射到场景，处理刷新与断点切换。 |
| [gsap-plugins](companions/gsap-plugins/SKILL.md) | GSAP | 按实际环境选择可用插件并核对依赖。 |
| [gsap-react](companions/gsap-react/SKILL.md) | GSAP | 处理 React 组件作用域、更新与卸载清理。 |
| [gsap-frameworks](companions/gsap-frameworks/SKILL.md) | GSAP | 处理其他框架的挂载、路由切换和销毁。 |
| [gsap-utils](companions/gsap-utils/SKILL.md) | GSAP | 将输入范围映射为动画参数，控制吸附、取值范围和分布。 |
| [gsap-performance](companions/gsap-performance/SKILL.md) | GSAP | 分析滚动卡顿、重绘、重复计算和资源释放。 |

</details>

## 还有哪些方法和参考库？

| 来源 | 实际用法与限制 |
| --- | --- |
| [Stringers](https://stringers.io/) 与 [Awesome Design MD](https://github.com/VoltAgent/awesome-design-md) | 按品牌、场景、信息骨架查规范，按手势、组件、平台查动效和预览。[检索方法](skills/product-ui-design/references/stringers.md)已内置，素材库按需在线读。 |
| [Transitions.dev](https://transitions.dev/) 与 [Three.js](https://threejs.org/examples/) | 参考 Web、Electron 转场、空间遮挡、镜头与材质。保留官方入口，不打包其效果库、引擎或素材。 |
| [Hallmark](https://github.com/Nutlope/hallmark)、[Unslop](https://github.com/heydamir/unslop)、[花叔设计](https://github.com/alchaincyf/huashu-design) | 把改版对照、去模板感和多方向探索转成[本地检查方法](skills/product-ui-design/references/design-anti-patterns.md)。未附带三者的完整脚本和资产。 |
| [Google DESIGN.md](https://github.com/google-labs-code/design.md)、[Design Extract](https://github.com/Manavarya09/design-extract)、[Dembrandt](https://github.com/dembrandt/dembrandt) | [从多页面取样](skills/product-ui-design/references/design-extraction.md)并[增量维护项目规范](skills/product-ui-design/references/project-design.md)，按需参考结构化格式。外部 CLI 不会自动安装。 |
| [Vercel 设计实践](https://vercel.com/blog/how-our-agents-build-on-brand-pages-with-design-md) | 用可重复的场景检查变更，保留同一视口、内容、字体、主题和状态复测。 |
| 已有的六项外部能力 | `awesome-design-md`、`impeccable`、`imagegen`、`frontend-engineering`、`desktop-bridge`、`backend-contracts` 只检测并按需配合。缺少它们时仍可按本地方法继续。 |

## 快速开始

两份发行包的设计能力相同。先核对[正式版](https://github.com/YEMAOYANG/product-ui-design/releases/latest)中的文件名和 SHA-256。

- **首次安装，无需 Python。** 在独立目录解压 [product-ui-design-skill.zip](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design-skill.zip)。先检查[默认目录和旧位置](docs/compatibility.md)，如有同名技能、链接路径或目标已存在就停止。将完整的 `product-ui-design/` 文件夹复制到下表的个人技能目录，保留隐藏的 `.product-ui-design.json`。不要直接解压到已用目录。单独复制仓库的 `skills/product-ui-design/` 会漏掉专项。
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

如果客户端未发现新技能，请重启并检查技能开关。[各宿主的路径、规则与验证](docs/compatibility.md)。联网、生成图片、桌面控制与真机验证均取决于宿主和权限。

## 更新与恢复

**仅手动更新。** 无定时任务或后台检查。首次升级至 v3.3 请使用新版管理包，保留原安装与备份。命令示例均针对 Codex，其他客户端按需替换。更新、迁移前将 `--verify` 换成 `--dry-run` 预览。

- **检查**　`python3 -B tools/manage.py doctor --agent codex` 查看目录、独立技能、六项可选协作能力与 Pillow。用同版管理包执行 `verify --agent codex` 可核对磁盘内容。
- **已安装 v3**　在新版解压目录运行 `python3 -B tools/manage.py update --agent codex --local --verify`。以后去掉 `--local` 可从 GitHub 获取最新正式版。在线更新只更新技能与内置指南。安装器与启动器随管理包提供。
- **旧版**　仅在明确同意迁移 v2 托管套件后执行 `python3 -B tools/manage.py migrate --agent codex --verify`。该操作会移走旧套件托管的未改动专项，并在有备份时恢复最初原件。v1 或无管理记录的副本请先[核对来源](docs/optional-skills.md)，工具不会接管。
- **冲突与卸载**　遇到重复副本、链接路径、托管技能或规则段被手改时停止，保留原件。用 `python3 -B tools/manage.py uninstall --agent codex --dry-run` 预览，核对后去掉 `--dry-run` 卸载。卸载移除托管规则段，恢复历史上被接管的原件。备份见 `~/.product-ui-design/backups/` 下各批次的 `paths.json`。详见[专项维护与恢复](docs/optional-skills.md)。

[开发验证](.github/workflows/test.yml) · 在仓库根目录运行 `python3 -B -m unittest discover -s tests -v`。复现问题时请提供操作步骤、视口和脱敏截图。
