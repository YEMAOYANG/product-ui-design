# 设计调研与参考库

**简体中文** · [English](references.en.md) · [返回主页](../README.md) · [设计与验收](capabilities.md) · [30 份专项指南](specialists.md)

[选取案例](#作品筛选与视觉创新) · [80 个参考入口](#80-个参考入口) · [检索命令](#检索命令) · [Stringers](#怎样使用-stringers) · [其他方法](#其他方法和参考库)

## 先看真实产品，再决定怎么设计

用自己的话描述需求即可。新产品、整体改版、局部美化和单个特效都适用。以下选择融入设计流程，无需额外交表、安装浏览器插件或逐轮确认。

1. **先找同类。** 读项目后，首稿前，智能体主动用公开的任务和平台词，以中文和英文搜索国内外产品。优先看用户执行同一操作的画面，再用[参考库](#80-个参考入口)补充手法。
2. **实看实试。** 打开真实界面或官方实图。涉及动作，优先亲手触发，无法操作就回放实录并标明区别。遇到限制先换公开来源，仍不可见就指出缺口。
3. **比较取舍。** 看谁先呈现关键信息、动作在哪里发生、结果能否看清。检索先匹配对象和操作，同等匹配时轮换独立来源，同一作品的移植版靠后。
4. **避免反复套版。** 对照同类和当前可见旧稿，找出重复的轮廓、配色分工和反馈。替换一条样例后，布局与动效仍应适合这个产品。如果换字就能套给另一家，或只做了左右镜像，先改分组和操作位置。缺乏品牌依据却反复出现同一套底色、强调色和材质时，从另一条实看线索取色。保留已确认的品牌规范。
5. **交付一两句依据。** 链接关键案例，把实际观察和本案选择说清楚。例如 [Inspira UI](https://inspira-ui.com/docs/en/components/backgrounds/ripple) 的同心圆持续起伏，[Aceternity](https://ui.aceternity.com/components/background-ripple-effect) 的方格从点击处传开。要标明用户点了哪里，就选后者的传播方式，放弃常驻动画。

智能体使用宿主提供的搜索和浏览能力。禁联网就用本地材料，严格复现只看指定版本，简单修补直接验证。新产品与整体改版仍先在项目外审稿，确认后再开发。更新仍由你手动发起。

## 作品筛选与视觉创新

**把同一份内容排出不同的构图，再判断哪一版最有吸引力。** 比如为织物选样做对比，固定光线和比例，让拖动只改变两块布的可见面积。为雕塑做展示时，移动视角才能看到轮廓转折。选择特效的依据随产品改变。

- **挑作品。** 检索优先匹配操作对象和触发方式，同等相关性下轮换来源，合并常见跟踪链接。查看原作，去掉样机和宣传背景，比较两件解决同一问题的产品。说清借哪一点、舍弃哪一点。点赞和检索顺序不决定设计品质。
- **看布局与细节。** 固定内容、屏幕尺寸和任务，比较不同的主体比例、阅读路径和疏密。缩小看重心，原尺寸看最弱的局部，精修后同尺寸对照。让第二屏、异常和完成状态也延续原有气质。
- **让特效表达产品特点。** 用真实对象、手势或数据驱动变化。比较去掉效果和强化关键一帧的表现，实测触发、中断、落点与减少动态。工作室成片可以启发节奏，跟手和恢复要在可操作版本核验。
- **按需扩展。** 快速检索最多追加两个专项入口。Screenlane 已跳转至 [Page Flows](https://pageflows.com/)，旧名称仍可用于 `--site screenlane`，不重复计数。

需要结构化比较时，可选 [`--curate`](../skills/product-ui-design/references/selection.md) 核对选材，跨页复盘可加 `--flow`。脚本只查缺项，质量需要看实图与实际操作。

## 80 个参考入口

80 个入口包括 32 个公开索引、47 个浏览入口，以及需授权或手动访问的 [21st.dev](https://21st.dev/)。索引可能只包含部分目录或文档。需要登录、站点变更或无访问权限时换来源，记录限制。素材和运行库不随包分发，使用前核对许可。

| 任务 | 可读取公开索引 | 通过浏览工具查阅 |
| --- | --- | --- |
| 创意网站、提示词与术语 | [MotionSites](https://motionsites.ai/)、[Jiro](https://jiro.build/)、[NameThatUI](https://namethatui.com/) | — |
| 控件、Vue 动效与动画编排 | [Uiverse](https://uiverse.io/) 标签、[Inspira UI](https://inspira-ui.com/docs)、[Anime.js 文档](https://animejs.com/documentation/animation/) | — |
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

需要核对实现时，可以对照 [Anime.js 源码](https://github.com/juliangarnier/anime)。源码和文档属于同一个入口。

使用 **21st.dev** 时，智能体给出[页面](https://21st.dev/community/apps)或[组件](https://21st.dev/community/components)入口、用途和候选替代来源。已有授权时由智能体按需使用[官方 CLI 或 MCP](https://21st.dev/docs/connect)。没有接入可人工直达或换源。脚本不自动登录、抓站或解锁资源，遵守[平台条款](https://21st.dev/terms)。

以上总数已包括[历史版本](../CHANGELOG.md)的扩充。v2.7.0 新增了 10 个浏览入口，v2.8.0 再新增 7 个设计入口和 10 个创意特效入口，其中 8 个支持检索公开目录。

## 检索命令

在[主技能目录](../skills/product-ui-design/)运行。Windows 可用 `python` 或 `py -3`。检索脚本只在加 `--online` 时访问选中的公开目录，在本机用关键词排序。`--project` 只读指定应用的清单，`--file` 可重查本地候选 JSON。`product_searches` 给出待执行的中外同类搜索，先核对专业译名。`browser_tasks` 是待查入口，`observed: false` 表示尚未观看。详见[检索流程](../skills/product-ui-design/references/motion-discovery.md)。

```sh
python3 -B scripts/research_design.py --list
python3 -B scripts/research_design.py "点击 火花 click spark" --target vue --online
python3 -B scripts/research_design.py "卡片 拖动 回弹 card drag spring" --target flutter --online
python3 -B scripts/research_design.py "侧栏 折叠 sidebar collapse" --project ./app --target electron --online
python3 -B scripts/research_design.py "列表 详情 list detail" --target mobile --focus navigation
python3 -B scripts/motion_reference.py --source ./Card.vue --related ./timing.ts --related ./card.css --platform Vue --target Electron
```

## 怎样使用 Stringers

[设计 Skill 库](https://stringers.io/skills/)用于筛选 UI、动效、平面和视频方向的技能，查看实测报告、适用条件、许可线索和同源专项。[Motion](https://stringers.io/motion/) 用于找可操作演示和视频。还可查[品牌与页面参考](../skills/product-ui-design/references/stringers.md)。遇到空结果时换词或查其他产品与来源。公开索引与网站的收录量可能不同。安装包仍含 30 个专项，未打包站内素材或自动安装外部项目。

### 检索 Stringers、选择专项与检查证据的命令

在主技能目录运行下列独立示例，Windows 可把 `python3` 换成 `py -3`。脚本仅在指定 `--online` 时读取对应公共索引，在本机匹配关键词。两个检索工具也支持 `--file` 读取已有索引。[专项检索](../skills/product-ui-design/references/stringers-skills.md)不指定来源时仅匹配套件目录，[动效检索](../skills/product-ui-design/references/motion-discovery.md)要求指定来源。常规联网调研只使用公开的抽象关键词。

```sh
python3 -B scripts/find_stringers_skills.py chart data --category ui --online
python3 -B scripts/find_motion.py "search morph" --online
python3 -B scripts/route_skills.py component preview --only interface-design --outline
python3 -B scripts/check_design_evidence.py --stage design /path/to/brief.json
python3 -B scripts/check_design_evidence.py --stage review /path/to/brief.json
```

清单可用标准输入传入，或放在项目外。退出码 `0` 表示记录齐全，`1` 表示缺项或明确不符，`2` 表示输入错误，`3` 表示受限。检查器不能证明智能体确实看过、设计已还原或用户已批准。实际执行取决于宿主允许的技能、浏览和运行能力。

## 其他方法和参考库

| 来源 | 实际用法与限制 |
| --- | --- |
| [Stringers](https://stringers.io/) 与 [Awesome Design MD](https://github.com/VoltAgent/awesome-design-md) | 按品牌、场景、信息骨架查规范，按手势、组件、平台查动效和预览。[检索方法](../skills/product-ui-design/references/stringers.md)已内置，素材库按需在线读。 |
| [Transitions.dev](https://transitions.dev/) 与 [Three.js](https://threejs.org/examples/) | 参考 Web、Electron 转场、空间遮挡、镜头与材质。保留官方入口，不打包其效果库、引擎或素材。 |
| [Hallmark](https://github.com/Nutlope/hallmark)、[Unslop](https://github.com/heydamir/unslop)、[花叔设计](https://github.com/alchaincyf/huashu-design) | 把改版对照、去模板感和多方向探索转成[本地检查方法](../skills/product-ui-design/references/design-anti-patterns.md)。未附带三者的完整脚本和资产。 |
| [Google DESIGN.md](https://github.com/google-labs-code/design.md)、[Design Extract](https://github.com/Manavarya09/design-extract)、[Dembrandt](https://github.com/dembrandt/dembrandt) | [从多页面取样](../skills/product-ui-design/references/design-extraction.md)并[增量维护项目规范](../skills/product-ui-design/references/project-design.md)，按需参考结构化格式。外部 CLI 不会自动安装。 |
| [Vercel 设计实践](https://vercel.com/blog/how-our-agents-build-on-brand-pages-with-design-md) | 用可重复的场景检查变更，保留同一视口、内容、字体、主题和状态复测。 |
| 已有的六项外部能力 | `awesome-design-md`、`impeccable`、`imagegen`、`frontend-engineering`、`desktop-bridge`、`backend-contracts` 只检测并按需配合。缺少它们时仍可按本地方法继续。 |
