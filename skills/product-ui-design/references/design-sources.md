# 参考来源与技能分工

本技能负责最终的产品取舍。依据任务缺口从当前技能目录选用能补足能力的专项技能，实际读取其说明后再用。只加载与本次工作相关的部分。外部项目提供方法、案例或格式参考，不能假定本机已安装。工具缺失时直接用可用能力完成相同目标。

先用中英文按目标平台和具体任务找国内外同类产品，打开实际界面，对照同一操作的起点、反馈与结果。用[多源检索](motion-discovery.md)补足构图或动效线索。`python3 -B scripts/research_design.py --list` 返回全部来源、用途与访问方式。在[平台设计](platform-design.md)核实项目运行环境。

## 找到值得借鉴的作品

用[选材方法](selection.md)先决定哪一个设计问题需要作品支持。首轮从最相关的少数站点找原作。以下是适合补查的场合，括号内是检索器的 `--site` 名称。

| 想推敲的地方 | 入口和边界 |
| --- | --- |
| 网站构图和 SaaS 流程 | [Site of Sites](https://www.siteofsites.co/)（`site-of-sites`）对照章节节奏，回到原站看折叠与滚动。[SaaSFrame](https://www.saasframe.io/)（`saasframe`）看工作区与引导。Screenlane（`screenlane`）跳转到 [Page Flows](https://pageflows.com/)，按同源计。 |
| 字体、细节、实验性布局 | [Dribbble](https://dribbble.com/)（`dribbble`）和 [Layers](https://layers.to/)（`layers`）追到具体作者和原尺寸作品，核对真实内容能否放下。 |
| 材质、摄影、实物与艺术方向 | [Pinterest](https://www.pinterest.com/)（`pinterest`）、[Savee](https://savee.com/)（`savee`）、[Cosmos](https://www.cosmos.so/)（`cosmos`）。选一种构成关系在当前界面重新试排，找不到出处的图片只作线索。 |
| 空间感、滚动与交互叙事 | [Active Theory](https://activetheory.net/)（`active-theory`）、[Lusion](https://lusion.co/)（`lusion`）、[Immersive Garden](https://immersive-g.com/)（`immersive-garden`）、[Unseen Studio](https://unseen.co/)（`unseen`）。例如从 [项目页](https://immersive-g.com/projects/david-whyte-experience) 到 [实际作品](https://davidwhyte.com/experience/)，观察输入怎样驱动章节切换，何时归还阅读空间。 |
| 交互细节和动态图形 | [HOVERSTAT.ES](https://www.hoverstat.es/archive/)（`hoverstates`）查实验性交互，验证脱离悬停如何操作。[Motionographer](https://motionographer.com/)（`motionographer`）、[Art of the Title](https://www.artofthetitle.com/)（`art-of-the-title`）看分镜、字形和节奏，成片只能证明画面与时序。 |
| 原创绘制与着色器 | [Paper Shaders](https://shaders.paper.design/)（`paper-shaders`）、[p5.js](https://p5js.org/examples/)（`p5js`）、[The Book of Shaders](https://thebookofshaders.com/examples/)（`book-of-shaders`）。对照一项参数如何改变轮廓或光场，用项目数据或输入重新驱动。核对原作许可、现有渲染栈和弱设备降级。 |

## 按具体设计问题补查

- 说不清控件时，先用 [NameThatUI](https://namethatui.com/)（`namethatui`）确认 Web 或 macOS 术语，再带着操作和产品类别查实例。术语表只帮助搜索。
- 从 [MotionSites.ai](https://motionsites.ai/)（`motionsites`）的公开预览拆解滚动分镜，从 [Jiro](https://jiro.build/)（`jiro`）提取布局约束。提示词只作线索，跳过受限内容。拿项目的真实长标题、图片和操作另做排布，剔除换个品牌仍能套用的方案。
- [Uiverse](https://uiverse.io/)（`uiverse`）索引只到标签，进入具体作品再试聚焦、按下和取消。Vue 可对照 [Inspira UI 的涟漪](https://inspira-ui.com/docs/en/components/backgrounds/ripple)（`inspira-ui`）与 [Vue Bits](https://vue-bits.dev/)，React 可看 [React Bits](https://reactbits.dev/) 和 [Aceternity UI](https://ui.aceternity.com/components)。只在动作对应当前操作时采用，按输入和内容重新定节奏。
- 在 [Anime.js 文档](https://animejs.com/documentation/animation/)（`animejs`）实测错峰、弹簧或时间线，观察连续触发时如何中断和落定。查[上游仓库](https://github.com/juliangarnier/anime)核对版本和实现，两者算同一来源。目录或静态截图无法证明动作已验证。
- 页面流程用 [Devault](https://devault.design/) 比较关键画面的主次，风格探索用 [Inspora](https://www.inspora.design/) 找原作者和手法。回到真实产品核对状态。
- 看 [Navbar Gallery](https://www.navbar.gallery/) 的导航层级及收窄方式、[CTA Gallery](https://www.cta.gallery/) 的主次行动区。用 [60fps](https://60fps.design/) 找 iOS 触发到落定的片段，实播后再提炼运动。目标端另查实现。
- 看 [Icon Museum](https://icon.museum/) 的小尺寸图标轮廓、[posts.design](https://posts.design/) 的分享图版式。特定需要时参考 [Devault ASCII](https://devault.design/ascii-art-generator/) 的字符密度和明暗手法，与 Devault 算同一来源。
- 需要作品展示时参考 [Reelfolio](https://reelfolio.io/) 的剪辑节奏、[Ultramock](https://www.ultramock.io/) 的样机构图。展示效果不能代替真实 UI 或操作证据。仅观察公开作品，不向工具上传项目资料。遇到收费、失效或受限内容，换可核实来源。

## 看什么

| 问题 | 优先来源与使用方式 |
| --- | --- |
| 同类产品如何工作 | 国内外同类产品的实际页面、发布演示、帮助中心和设计团队复盘。工作台查编辑、执行和恢复路径，官网查首屏、案例、信任与转化。 |
| 中文排版和专业工具 | 从 [站酷](https://www.zcool.com.cn/)、[UI 中国](https://www.ui.cn/)、[优设](https://www.uisdc.com/) 找具体作品与复盘。对照 [Ant Design](https://ant.design/)、[Arco](https://arco.design/) 或 [TDesign](https://tdesign.tencent.com/) 的真实组件状态。 |
| 海外产品与品牌创意 | [Mobbin](https://mobbin.com/) 和 [Refero](https://refero.design/) 公开流程适合界面比较。[Awwwards](https://www.awwwards.com/)、[Godly](https://godly.website/)、[Behance](https://www.behance.net/) 适合视觉方向，[Codrops](https://tympanus.net/codrops/) 适合创意交互。 |
| 真实页面与可操作组件 | [21st.dev](https://21st.dev/) 按任务查页面、组件与动效，核实作者、演示、提示词、调用示例和组件本体。按[接入条件](motion-discovery.md)使用已授权的官方工具或人工直达，受限即换其他获准来源。 |
| 已知品牌、页面风格 | Web 从 [Awesome Design MD 目录](https://github.com/VoltAgent/awesome-design-md/tree/main/design-md) 找实际目录名，只读选中条目的 `DESIGN.md`，留意未覆盖的状态。移动端或跨品类探索看 [Stringers](stringers.md)。两库的品牌标识和目标界面可能不同。 |
| 手机端和桌面端 | UI Notes、美叶、Mobbin、Page Flows、Gummble 查实际任务流。Flutter 先看官方 Cookbook 和 Samples 对应 Dart 实现。Electron 分开对照 Chromium 页面转场和原生窗口 API。 |
| 组件、反馈和材质 | Vue Bits、React Bits、Magic UI、Aceternity、Motion Primitives 查同类对象。Motion、Transitions.dev 查跨状态连续性。Rive、LottieFiles 看状态和时间线。用 Shadertoy、CodePen 拆材质和输入响应，核实授权。 |
| 特效与交互 | Web、桌面和原生分别按[动效设计](motion.md)选素材。复杂滚动可看 [GSAP 案例](https://gsap.com/showcase/)，空间场景可看 [Three.js 示例](https://threejs.org/examples/)。按实际设备和现有技术选实现。 |

## 何时组合技能

- 行业惯例、图表、配色或中文易读性拿不准时，选 `ui-ux-pro-max` 的相应资料。指定品牌可用 `awesome-design-md` 查找线索，直接只读查原文，避免运行会覆盖项目规范的导入命令。
- 官网、作品集和品牌活动侧重 `design-taste-frontend` 的构图与视觉叙事。需要原创插画、场景或主视觉时选 `imagegen`，结合用户可用素材与项目约束。产品工作台优先展示真实工作内容。
- 新建交互动效可用 `animate`。Web 实施结合 `frontend-engineering`，涉及原生窗口、内嵌页面或离线加载才选 `desktop-bridge`。接口和数据确实要变时再用 `backend-contracts`。
- 需要专项评估和精修时，选 `impeccable` 的 critique、audit、polish、adapt 或 harden 中贴合问题的方法。选用可用的浏览器或宿主工具核对实际效果。评审和实施的授权范围分开。

同一问题有多套建议时，用用户要求、项目约定和代表性任务的实测结果裁决。拒绝会冲掉项目身份、改变业务契约或引入无关工作流的建议。

## 将外部方法用于明确的问题

- 重做旧站时，借鉴 [Hallmark](https://github.com/Nutlope/hallmark) 的入口和状态对照、[Unslop](https://github.com/heydamir/unslop) 的模板感诊断及[花叔设计](https://github.com/alchaincyf/huashu-design)的多方向探索。先比较信息顺序、取景和操作路径，筛掉只换色彩的方案。用[反模板检查](design-anti-patterns.md)检验入选方向。
- 需要提炼项目规范时，按[提取方法](design-extraction.md)在不同页面取样。把真正复用的规则带到[项目设计规范](project-design.md)，按需对照 Google DESIGN.md 的格式，保留手写约束与已有实现关系。Stitch 的设计提示和站点计划只在对应任务使用。
- 需要动效时，先看[动效库与原型](motion.md)，再按[协同表](design-orchestration.md)分配角色。第三方示例只作公开参考，不能把其代码、素材或运行库视为已随技能许可。外部服务需要用户的实际访问权限。
