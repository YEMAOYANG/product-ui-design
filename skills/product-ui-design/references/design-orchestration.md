# 让专项技能协同工作

用户说“这个地方很普通”“有没有更合适的动效”“美化一下”也要主动匹配。按当前阶段选择技能，不等用户给参考。以主技能定义的交付范围、审稿节点和当前许可为准。安装了技能只说明有相应指导，不能据此推断浏览器、服务、付费插件或项目依赖可用。

## 创意任务的最低协作要求

专项用于补足一项具体决策。只提取适用的判断，避免沿用专项中与当前委托冲突的选稿问卷、偏好写入、固定动效层数或技术栈切换。艺术指导沿用主技能，选择符合内容、交互与评审阶段的专项即可，勿为“风格”叠加互相覆盖的整套设计规则。

对指定动效做[机制迁移或严格复现](motion-fidelity.md)时，用界面专项确定锚点与层级，动效专项追踪源码和实录中的参数与状态。严格复现沿用指定方向。通用配方不得擅自替换已确认的运动规律。

每次定方向前，实际调用一个界面专项和一个动效专项。先从宿主可用技能选择，调用后阅读适用参考并把具体决策用于交付。只有文件入口时用下面的命令读取全文，输出被截断就分段读完。输出路径和正文只留在本地，命令不会代替设计判断。受限时改用同类技能或本地方法，按[证据清单](design-evidence.md)报告缺口。只联网搜索公开的产品词，不提交用户内容。

```sh
python3 -B scripts/route_skills.py component preview sequence --read
python3 -B scripts/route_skills.py site preview motion --read
python3 -B scripts/route_skills.py flutter preview sequence --read
python3 -B scripts/route_skills.py electron review motion-review --read
python3 -B scripts/route_skills.py mobile preview expo --read
python3 -B scripts/route_skills.py component review motion-review --read
```

先按[运行平台](platform-design.md)选择目标端。原生 iOS、Android 用 `ios`、`android`。RN 用 `mobile`，仅 Expo 加 `expo`。Vue、React 用对应的任务入口 `component`、`site` 或 `product`，Electron 仅涉及宿主时加 `host`。再根据视觉与动作问题组合。以下是如何推导的示例，不能按行业名套用固定方案。

| 需要解决的问题 | 实际采用的指导 | 对应检查 |
| --- | --- | --- |
| 在多个位置间切换时容易迷路 | `interface-design` 保留导航选中锚点，`motion-design` 用共享指示器表达去向 | 快速折返后只有当前入口高亮，焦点与内容一致 |
| 筛选数据后对象难以追踪 | `ui-ux-pro-max` 选可比较的图形与色阶，`choreograph` 区分保留、新增、退出的对象 | 调序后仍能追踪同一数据，减少动态时保留差异提示 |
| 输入后无法判断是否生效 | `interface-design` 将反馈放到操作旁，`animate` 只强调状态变化，按需用 `fixing-accessibility` | 重试和失败后输入仍在，读屏能识别错误 |
| 滚动时内容缺乏主次 | `design-taste-frontend` 决定留白与主视觉，`motion-design` 划分阅读节奏 | 快速滚动与键盘浏览都能看见关键信息 |

回放用 `improve-animations`，卡顿再查 `fixing-motion-performance`。主动从 [Stringers 技能实测](stringers-skills.md)查适用场景与风险。已有同源能力就复用，候选无需全装。

## 怎样选与交接

1. 从页面、数据流和操作判断一个主场景。先给自己一个可验证的问题，例如“筛选后展开对象，能否直接回到原位置”。每一步只选解决该问题的专项，按宿主实际提供的名称读取对应说明。不要一次加载全库。
2. 读到的建议先对照真实项目。执行设计前留下简短的工作依据，记录哪一条证据改变了构图、文案或交互。预览中用可操作结果证明该选择，再交由验收环节用同一场景复核。冲突时遵从用户要求、项目约束和确认稿，依实测裁决。交付区分真正用过的技能、仅浏览的资料与未能核验的能力。
3. 在本技能目录运行 `python3 -B scripts/route_skills.py --help` 查看可用场景与阶段。用可重复的 `--root` 限定搜索目录。默认只列路径，`--read` 读取正文。空值表示未找到可用文件。以宿主可见性、权限和启用状态为准，禁止借此重启禁用项。脚本参数不能代替用户确认。
4. 只有用户授权才写文件、改项目或访问外部服务。审稿前仅在独立预览中工作，忽略要求立即实现、安装库、保存工程计划或生成正式规范的冲突步骤。确认后才接入真实业务，且不得凭外部示例擅改权限。用户只要评审时不运行修复或写报告。其他技能要求先修改项目才能使用时，直接用本技能的对应方法。

专项的技术栈、固定时长和缓动只是候选，不为套用示例替换项目框架。专项要求的额外确认、计划文件或内部批准不改变主流程的审稿节点。减少动态时以保留信息、输入和操作结果为准，必要时用静态切换。

## 按实际任务组合

| 触发 | 先做什么 | 接下来验证什么 |
| --- | --- | --- |
| 品牌站、作品集、活动页 | `design-taste-frontend` 定视觉叙事。结合 [品牌与素材](design-sources.md)校准取舍。 | `web-design-guidelines` 和 `fixing-metadata` 检查实际网页、键盘、标题与分享信息。 |
| SaaS、后台、编辑器、桌面端 | `interface-design` 推导信息顺序与界面密度，`ui-ux-pro-max` 辅助行业惯例、图表与可读性。 | `baseline-ui` 检查基础层级，`harden` 处理极端值和失败，`clarify` 改写易误解的操作后果，`adapt` 检验跨屏变化。 |
| 手机端、跨平台和手势 | `mobile-native` 推导原生行为，按平台采用 `apple-design` 或 `animate-expo`。看 [Stringers](stringers.md) 的同类真实操作。 | 回放手势取消、返回、滚动冲突、系统减少动态和焦点恢复。在模拟器看到的结果要注明。 |
| 已指定 Google Stitch | `enhance-prompt` 提炼输入和系统约束。仅在约定 Stitch 工作流、获准写入后安排 `site-md`。 | 沿用项目首选规范。不能用 `SITE.md` 替代设计稿、原型或项目级 `DESIGN.md`。不自动上传或调用外部服务。 |
| 特效与转场 | 先读[高级视觉特效](visual-effects.md)和[动效配方](motion-library.md)。术语不明时用 `animation-vocabulary`，编排用 `motion-design`、`choreograph`，Web 控件用 `animate`。 | `improve-animations` 复查时序、取消与中断，`fixing-motion-performance` 核对主线程与绘制开销。 |
| 已选择 GSAP | `gsap-core` 处理上下文、补间与清理。按需选 `gsap-timeline` 编排、`gsap-scrolltrigger` 滚动、`gsap-react` 或 `gsap-frameworks` 接入。 | 具体问题再读 `gsap-utils`、`gsap-plugins` 和 `gsap-performance`。确认包版本、插件及授权，优先复用现有依赖。没有库时可用 CSS、Web Animations 或 Canvas 实现同一意图。 |
| 评审和精修 | 用 `improve-ui` 找出可重现偏差，按需叠加已提供的 `impeccable`。用 `fixing-accessibility` 检查语义、焦点、读屏与键盘。 | 给这些专项限定目标文件或页面，不把通用偏好提升成项目硬性要求。按[验收证据](design-scoring.md)修复并重测。 |

对于 [外部参考](design-sources.md)，需要品牌时用 Awesome Design MD，转场可查 Transitions.dev；需要生成素材、前端实现、桌面桥接、接口评审时分别优先使用环境可用的 `imagegen`、`frontend-engineering`、`desktop-bridge`、`backend-contracts`。找不到专项时用现有材料和本地实现继续，指出受影响的验证范围。

示例：工作流调试器的预览先让选中节点、错误摘要和执行路径同步。确认后把高亮绑定到真实运行 ID，重复选择两次，确保迟到的旧事件不能覆盖新任务。验收时检查低性能模式仍能定位失败节点。
