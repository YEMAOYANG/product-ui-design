# 设计与验收指南

**简体中文** · [English](capabilities.en.md) · [返回主页](../README.md) · [调研与参考库](references.md) · [30 份专项指南](specialists.md)

[工作流程](#从一句话到成品) · [任务范围](#按任务选择设计深度) · [原创设计](#怎样打磨原创设计) · [跨端设计](#多源调研与跨端设计) · [动效还原](#如何还原指定动效) · [Motion Lab](#motion-lab) · [验收](#视觉特效和验收精修)

## 从一句话到成品

> 重做工作流后台，让值班同事更快定位失败原因。保留现有权限和接口。先让我试用，再按我确认的范围开发。

例如，旧版需要复制运行编号，再切到画布逐个找节点。新原型可以让人点选失败记录，沿执行路径直接看到首个失败节点、错误和输入摘要。减少动态时用静态连线和文字。验收时快速从记录 A 切到 B，确认 A 的迟到响应不会覆盖 B，返回后筛选条件、滚动位置和键盘焦点都还在。

| 你说的话 | 下一步 |
| --- | --- |
| “你决定风格，我要做成可用成品。” | 自动选方向，先提交同版高保真稿和交互原型，等待明确确认。 |
| “可以，把失败原因再往前放。” | 调整预览中的信息顺序，复测后请你确认新版。正式代码保持原样。 |
| “确认 v2，先开发列表，详情再看看。” | 原任务包含实现时，只做已确认的列表。详情仍停留在预览。 |
| “只评审动效，不改代码。” | 对照实际操作、连续帧和代码给出问题与复现路径，保持只读。 |

### 从项目调研到实施复验的五个步骤

1. **找出最费力的一步。** AI 先看谁在什么设备上做决定，检查已有界面、组件、主题和 `DESIGN.md`。改版前记录旧入口、深链、权限、快捷键和操作结果，区分「看得见按钮」「有权操作」和「操作已生效」。
2. **带着问题查案例。** 定方向前主动联网用中英文检索，分别查看国内外同类产品的真实界面、官方截图或演示。比较第一眼看到什么、操作离结果多远、出错后怎么恢复。交付时附有用的来源和取舍理由。检索词去除私有信息。禁止联网时只用本地材料，并注明缺少哪些证据。
3. **让内容决定构图和动效。** 比较几种不同布局，选定一个原创方向。多条记录要方便逐列比较，单个对象的状态、证据和操作要相邻。按场景设计[主视觉特效](../skills/product-ui-design/references/visual-effects.md)、[关键转场和即时反馈](../skills/product-ui-design/references/motion-library.md)，明确如何触发、打断、恢复和降级。按需选用现有能力，不自动安装项目依赖。
4. **查看设计稿，试用同版原型。** AI 在正式项目外制作并测试预览，分别提供高保真设计稿和可交互原型的入口，附最短试用路径、模拟范围、已测状态及拟实施范围。改稿时两者一起更新并复测。**等你明确确认版本和范围后才开始实施。** 确认前不动正式项目、依赖或项目级 `DESIGN.md`。只委托预览时，认可设计也不会启动开发。
5. **逐项[对稿与复验](../skills/product-ui-design/references/design-scoring.md)。** 实施时按需增量维护 `DESIGN.md`。用相同数据、视口和主题对照画面，按原型重走流程，对照旧版核实业务结果。检查窄屏、键盘焦点、减少动态效果和性能。修正后重测原问题与相邻正常路径，分别说明通过、需精修、不通过和未验证项。

## 按任务选择设计深度

说出问题就可以开始，无需先找到一个案例或知道动画名称。下面按需要选择。

1. **根据意图启动。** 新产品、整体重建、页面、局部美化和单组件特效都适用。单纯改错字、修已知缺陷或按现成规范补内容可直接处理。用户要求离线、只做静态、按定稿还原或仅评审时遵守范围。
2. **针对问题调研。** 需要独立定方向时查看国内外产品的实际界面。特效探索可按对象、触发与状态变化跨行业找例子，逐个播放或操作采用项。目录、源码与单张截图不能证明看过动作。
3. **补足具体判断。** 优先用项目材料与已有技能。按需从 `specialists/<id>/GUIDE.md` 读取[专项指南](specialists.md)的相关段落，避免重复读取。多元素编排、滚动性能、移动手势可以分别查。
4. **看实图、说取舍。** 讲清影响决策的观察和限制。复杂复盘可选[检查记录](../skills/product-ui-design/references/design-evidence.md)。新建与重建仍须交付同版高保真稿和原型，得到明确确认后才开发。
5. **逐段复验和精修。** 预览与正式实现分别核对开始、中段、终点、层级遮挡、节奏、回弹、反向操作、连续触发和减少动态模式。以确认稿中的取舍和真实业务结果为准，修正后再测。

| 你说 | 会先研究什么 | 怎样判断做对了 |
| --- | --- | --- |
| 导航收起时容易迷路 | 位置锚点、图标与标签的先后变化 | 快速收放仍能定位当前页面 |
| 图表切换太突兀 | 同一数据的追踪、重排与坐标变化 | 快速筛选后数值、标签和焦点仍匹配 |
| 表单反馈太弱 | 就地校验、异步等待和失败恢复 | 状态跟随真实响应，重试保留输入 |
| 首页要有辨识度 | 构图、材质、景深与滚动节奏 | 首屏可读，移除特效仍能完成任务 |

### 如何减少工作量

- **按需要投入。** 已有规范能解决的细节直接修。设计前主动看国内外同类产品，用真实内容比较构图。探索新特效时主动看实播，复现指定效果时只追踪该版本。依据足够就停止检索。
- **一次安装，一个入口。** 30 份专项及配套文件随主技能安装，按需读到具体章节。现有独立专项优先，默认不覆盖。详见[专项选择](../skills/product-ui-design/references/design-orchestration.md)。
- **把时间花在画面和操作上。** 无需凑参考数、双专项或填写 JSON。实图、原型、连续操作和必要的动效对照仍要检查。需要留存验证记录时可选 `static` 或 `focused`，旧版对照格式仍可用。示例网址不能充当真实来源。
- **审稿节点不变。** 新建与重建先试用再确认，实施后对照同版设计稿和原型，复查最弱细节与关键操作。更新仍由用户发起。

## 怎样打磨原创设计

同一份内容可以有不同的视觉答案。对新产品、改版和需要摆脱模板感的局部设计，以下判断融入原来的调研、设计与精修。小修仍可直接处理，指定还原仍以原稿为准。

| 要解决的问题 | 技能如何取舍 |
| --- | --- |
| 同类案例长得一样 | [调研](../skills/product-ui-design/references/design-research.md)时保留有用的行业惯例，改从建筑导视、书刊、工业摄影或互动艺术寻找能解决具体问题的规律。 |
| 第一版稳妥却平淡 | 先排除只凭题名就能猜到的画面与动作，遮住题名，用同一内容在内部试排。对比主角、尺度、视线与操作落点。只有方向影响核心使用时才并排交付。 |
| 整页套行业色 | 从实物、光线、品牌和使用环境推敲[色彩关系](../skills/product-ui-design/references/color-direction.md)。分别检查大面积底色、字形、焦点和状态信号。 |
| 图很美，版面很普通 | [缩小看轮廓](../skills/product-ui-design/references/creative-direction.md)，去色检查主次。在原尺寸推敲断行、数字与单位、间距、图文交界和窄屏顺序。 |
| 动效能套在任意按钮上 | 从最终结果倒推[主体如何变化](../skills/product-ui-design/references/visual-effects.md)，让输入或真实进度驱动关键帧。支持中断、恢复和减少动态。 |
| 可用性掩盖了相似感 | [并排验收](../skills/product-ui-design/references/design-anti-patterns.md)时遮住品牌、暂停动效，区分认出品类和记住产品。复查最弱一处及相邻状态。 |

已有 Pillow 时，可在[技能目录](../skills/product-ui-design/)用 `python3 -B scripts/compare_composition.py a.png b.png` 查看同尺寸截图的主要色彩、明暗边缘与鲜艳区域的位置。还会翻转网格再比一次，帮助识别只调换左右的构图。它只读本地文件，不能给审美或原创性打分。普通设计无需运行脚本、填写表格或生成额外版本。

### 原创设计与艺术指导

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
| 跨项目回归 | [八组任务和十六条行为检查](cross-project.md)覆盖 AI、SaaS、Electron、Flutter、品牌、电商、图表和单组件。离线工具标记重复表述，最终靠实图和操作核实。 |

小修沿用现有规范。局部创意只展开相关范围。严格复现聚焦你指定的版本。先审稿再开发、30 个随包专项和手动更新保持不变。

#### 如何检查一次原创方向

在技能目录下运行。第一条命令只生成候选与补查建议，实际看过的材料才进入[设计记录](../skills/product-ui-design/references/design-evidence.md)。第二、三条分别核对设计依据和评审记录。最后一条适用于手边有多份记录时，只读传入的本地文件。

```sh
python3 -B scripts/research_design.py "排班 scheduling" --quick --focus "班次重叠 shift overlap" --analogy "交接表 duty roster"
python3 -B scripts/check_design_evidence.py --art-direction --stage design brief.json
python3 -B scripts/check_design_evidence.py --art-direction --stage review brief.json
python3 -B scripts/compare_directions.py a.json b.json
```

对照[艺术指导方法](../skills/product-ui-design/references/creative-direction.md)与[评审方法](../skills/product-ui-design/references/design-anti-patterns.md)使用。记录齐全不能证明审美水平、真机表现或用户认可。

### 布局与跨页设计

**让第一眼有吸引力，让第二屏也值得细看。** 给它一份你喜欢的案例，或直接描述要解决的问题。它会从主体尺度、留白、视线和画面变化提炼手法，判断哪些适合当前产品。比如一张唱片在浏览时可以占据封面，剪辑时让位给需要精确对齐的波形，导出时由选区和时长说明结果。整组画面有联系，视觉重点跟着任务变。

- **先把静帧做好。** 用同一份真实内容试排不同结构，缩小比较构图，再按实际尺寸检查字体、裁切、材质、光影和控件。主动淘汰平庸方案并解释推荐理由。
- **把特效用在最精彩的瞬间。** 设计动作如何起势、到达峰值和收束。检查快速反向、遮挡和减少动态。高密度工具也能靠精确的局部联动建立辨识度。
- **连起来看和用。** 并排看首屏、下一步、异常、恢复与完成。沿上一步的结果继续操作，查出旧错误遮住新输入、成功后对象没变、第一次分配占掉下一次唯一机会等问题。保留有意统一的控件和导航。
- **按需选参考。** 快速调研最多补两个匹配的[专项入口](references.md)。浏览公开作品，不向外部服务上传项目，展示样机与实际产品分开验收。

需要多状态复验时，智能体把结果并入已有记录。[`--flow`](../skills/product-ui-design/references/flow-review.md) 检查证据完整性，[`compare_directions.py`](../skills/product-ui-design/scripts/compare_directions.py) 提示相似描述，[`flow_board.py`](../skills/product-ui-design/scripts/flow_board.py) 生成本机离线画布，可隐藏说明、灰度查看和放大原图。视觉质量由实际看稿和操作判断。无需手填表格或新依赖。局部修改只验相关范围，先审稿再开发和手动更新保持不变。

### 让设计有产品自己的特点

可以直接说 **“这个界面有 AI 味，保留功能，给我一个你最推荐的方向。”** 无需指定风格、技能或参考站。

例如，给审校员做合同对比，首屏的大标题和三张统计卡挤掉了最重要的改动。可以把版本和统计收进一行，让两份合同中对应的条款并排对齐。按「下一处」直接看到付款期限从 30 天变成 45 天。前面插入一段文字后，对照位置还稳不稳，就是可以实测的设计目标。

| 你关心的事 | 技能怎么做 |
| --- | --- |
| 每次都像同一个模板 | 从产品特有的内容、比例和关键动作找主视觉。比较构图和操作不同的解法，遮住品牌、暂停特效、换入长内容再检查。既能做大胆的品牌表达，也能让高频操作保持安静。[反模板检查](../skills/product-ui-design/references/design-anti-patterns.md) |
| 调研要快 | 先用 `--quick` 选同类产品画面、目标平台与动效入口。证据不足再补查。小修沿用现有规范，严格复现聚焦给定版本。 |
| 想用 21st.dev | 适用时给出[页面](https://21st.dev/community/apps)或[组件](https://21st.dev/community/components)入口、用途和候选替代来源。已有授权时由智能体按需使用[官方 CLI 或 MCP](https://21st.dev/docs/connect)。没有接入可人工直达或换源。脚本不自动登录、抓站或解锁资源，遵守[平台条款](https://21st.dev/terms)。 |
| 参考有 AI 提示词 | 主动找所选平台可见的提示，提取实现、实录链接和参数线索。原始提示与工具生成的指引分开保存于本次输出，不执行提示里的命令。 |
| 动效看起来相似，手感却不同 | 分开核对演示、Usage 调用示例、组件实现和真正生效的参数。缺源码时标出估算和验证限制。[动效还原](../skills/product-ui-design/references/motion-fidelity.md) |
| 希望记住我的审美 | 明确说“记住，手机从详情返回时保留原位置，方便接着对比”。记录适用范围、偏好和原因，也能修改或忘记。当前要求和项目约束优先。选中某一稿不触发保存。[偏好规则](../skills/product-ui-design/references/taste.md) |
| 不想反复选稿 | 有实质取舍时把关键页放在同一张[本地画布](../skills/product-ui-design/references/design-preview.md)，并排、切换或拉动分界线，分别试用原型。智能体给出推荐。方向明确时只深化一版。新建和整体重建仍需先审稿。 |
| 怎么知道还原到位 | 按相同内容和视口生成[差异图](../skills/product-ui-design/references/visual-fidelity.md)，定位后修正复测。动态过程另行回放。像素差只说明画面差异，无法代表审美分数。 |

个人偏好保存在本机 `~/.product-ui-design/TASTE.md`，无需 21st 账户。默认不创建文件，不上传，不写入项目或安装包。卸载保留个人偏好。各台电脑独立，更新仍由用户手动发起。

#### 进阶用法与离线画布示例

从仓库根目录运行。画布命令在示例图片旁新建 HTML，可直接离线打开。三个示例都是静态画面，实际审稿时还应附上对应原型。命令不会覆盖已有文件。

```sh
python3 -B skills/product-ui-design/scripts/review_board.py demos/fidelity/review.html --title "岛上映画 · 390×844" --item "定稿" approved.png --item "精修前" before.png --item "精修后" after.png
python3 -B skills/product-ui-design/scripts/taste.py show --scope mobile --scope flutter
python3 -B skills/product-ui-design/scripts/research_design.py "详情 共享元素 shared element" --target flutter --quick --online
```

在主技能目录使用 `python3 -B scripts/motion_reference.py --prompt-file prompt.txt --target Vue` 时，传入获准查阅的 UTF-8 提示词，或用 `--prompt-file -` 读标准输入。工具将原文和线索放在 `reference_prompt`。仅发现提示、链接或实现候选时，`observed` 和 `parameters_verified` 仍为假。

## 多源调研与跨端设计

同样是“从列表进详情”，手机要考虑手指返回到一半松开，桌面要处理窗口变窄和键盘焦点。智能体先看真实入口与运行环境，再按任务选取参考。下面是可以直接交给它的需求。

| 你可以这样说 | 设计与验收重点 |
| --- | --- |
| “重新设计手机 App 的搜索、筛选和详情页。” | 对照国内外真实 App 的连续页面，串起入口、结果、空状态、失败重试和返回。测试单手操作、安全区、软键盘、大字、深色模式、iOS 侧滑和 Android 预测性返回。 |
| “Flutter 卡片点开有空间感，拖回列表能随时取消。” | 从官方示例追到 Dart 实现。检查 Hero 对应关系、路由、拖动释放速度和反向动画。按需选择自绘或着色器，真机验证帧耗时和返回落点。 |
| “Electron 工作台的侧栏要能连续收放。” | 识别 Vue 或 React 渲染层，分开处理页面动画与原生窗口。检查拖动区域、缩放、焦点、快捷键、窗口切换和减少动态。 |
| “Vue 首页要有跟随指针的粒子，触屏也能操作。” | 优先看 Vue Bits 和同类公开实现，核对输入、绘制、资源回收及触屏替代。避免特效遮住文字或拦截点击。 |

[平台设计指南](../skills/product-ui-design/references/platform-design.md)还涵盖 React Native 和 Expo。只具备浏览器预览条件时，明确标出模拟范围和未做的真机检查。

**如何选出有辨识度的方案。** 比较有实质差异的解法。Vue Bits 和 React Bits 同源，移植只算一个来源。解释关键取舍，选用的效果逐一实看。原创方向未定时比较不同构思，严格复现只追踪指定版本。

**如何发现“看起来差不多，操作起来不对”。** 从触发处追到组件、调用方、样式和动画控制器。静态分析标记依赖、关键行、时长、弹簧、渲染和清理逻辑，再核对实际参数和回放。实测轨迹增加按时长加权的平均绝对误差、最大区间速度误差和发生时段，可按属性设置 `velocity_tolerance`。没有样本时不报告还原率。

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
3. **跨栈适配。** 把原始单位、动作和目标实现逐项对应。核对计算步长与渲染帧率、输入方式和不同框架的曲线定义。优先沿用已有依赖，保留项目命名、权限和真实业务结果。详见[还原流程](../skills/product-ui-design/references/motion-fidelity.md)。
4. **按意图区分验收标准。** 原创看设计目标，迁移看保留项与主动调整，严格复现对照指定版本。对所选效果在制作前核对[实现依据](../skills/product-ui-design/references/design-evidence.md)，缺项补证，冲突先核实。
5. **实测、修正、重播。** 在原型和成品分别比较轨迹、过冲、同步、触发顺序、回落、连续反向和减少动态模式。举例来说，起终点完全一致的两个浮层，仍可能在 180ms 时差 4px。可用[测试夹具](../tests/fixtures/reveal.html)和[采样说明](../skills/product-ui-design/references/motion-comparison.md)复查。明确不符的结果不能靠手填通过覆盖。
6. **维护项目规范。** 获准实施后按需将可复用的动效参数、来源版本、跨端映射、允许偏差、降级和验证方式合并到 [DESIGN.md](../skills/product-ui-design/references/project-design.md)。不把私有源码和逐帧日志写入规范。

### 调试与验证动效还原的命令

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

## Motion Lab

[打开在线演示](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=zh) · [查看网页源码](../pages/motion-lab/) · [查看测量结果](../pages/motion-lab/measurements.json)

我们用 v2.3.0 从 [Stringers Motion](https://stringers.io/motion/) 选了四个案例。左侧播放官方 SwiftUI 实录，右侧用 Canvas 或 WebGL 实时绘制。试试 0.25 倍慢放，或拖动「滑动对比」的分界线。菜单、水位计和蜂巢还可以切换到「双侧试玩」，分别操作官方网页演示与 Web 还原版。

| 参考与交互 | 本次 Web 还原测到了什么 |
| --- | --- |
| [粒子声环](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=zh#orb) · [原版](https://stringers.io/motion/?m=voice-particle-ring-orb) · 球面收成斜环再展开 | 在 420 × 914 画幅上取 165 帧，比较中间 95% 亮点的垂直跨度。平均绝对偏差 2.9 px，最大 12 px。 |
| [极光放射菜单](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=zh#menu) · [原版](https://stringers.io/motion/?m=aurora-radial-pie-menu) · 按住滑选、松手确认 | 对照 165 帧，两侧全画面的绿色通道均值都在 2.80 秒达到峰值。这个指标反映光效节奏。 |
| [液态水位计](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=zh#wave) · [原版](https://stringers.io/motion/?m=liquid-wave-fill-counter) · 注水、造浪和排水 | 在 420 × 914 画幅上，从 1.25 到 1.45 秒每隔 50 ms 采样一次。水滴下缘的纵坐标最大相差 2 px。 |
| [蜂巢按压阵列](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=zh#grid) · [原版](https://stringers.io/motion/?m=3d-isometric-press-grid) · 连续按压和回弹波 | 对同一键帽附近的 25 个点采样 166 次，两侧都在 4.33 秒出现最深的橙色。 |

这些数值只描述对应片段和测量项，不能换算成整体还原率。粒子分布、字体、折射和阴影仍有可见差异。官方实录与试玩直接从 Stringers 加载，需要联网。实录无法加载时，仍可单独操作 Web 版。

## 视觉特效和验收精修

- **主视觉**考虑 SVG、Canvas、粒子、WebGL、Shader、三维光照和空间拆解。先确定主体、光源、层次、文字安全区与交互目的。为低性能设备、渲染失败和减少动态模式保留可操作替代。
- **转场和反馈**考虑共享元素、路径绘制、弹簧回弹、时间线与跟手操作。要能中途反向、取消、重新触发，视图退出后清理监听和渲染资源。[效果选择](../skills/product-ui-design/references/visual-effects.md) · [动作配方](../skills/product-ui-design/references/motion-library.md)
- **验收**覆盖任务效率、功能一致性、视觉辨识度、交互动效、响应式与可达性、性能。主流程中断、关键状态丢失和定稿要求缺失需要先修正。没有足够证据时标记未验证，不能靠平均分或截图相似度掩盖。
- **截图工具**使用可选的 Pillow。在仓库根目录执行下列两条只读命令，示例会分别报告 29,860 和 0 个差异像素。退出码 1 表示有差异，0 表示阈值内，2 表示输入或环境不可比。这是该组截图的实测结果。

```sh
python3 skills/product-ui-design/scripts/compare_screens.py demos/fidelity/approved.png demos/fidelity/before.png
python3 skills/product-ui-design/scripts/compare_screens.py demos/fidelity/approved.png demos/fidelity/after.png
```

### 开发验证与问题反馈

[开发验证](../.github/workflows/test.yml) · 在仓库根目录运行 `python3 -B -m unittest discover -s tests -v`。复现问题时请提供操作步骤、视口和脱敏截图。
