# 30 份内置专项指南

**简体中文** · [English](specialists.en.md) · [返回主页](../README.md) · [设计与验收](capabilities.md) · [调研与参考库](references.md)

默认只注册一个主技能。表格中的源码链接指向仓库里的 `companions/<id>/SKILL.md`。安装后，对应指南位于主技能目录下的 `specialists/<id>/GUIDE.md`。已有独立专项优先使用。详见[专项维护与恢复](optional-skills.md)。

## 自动协同与设计决策

主技能根据产品类型、当前阶段和具体问题挑选少量专项。需要时读取实际说明，保留本项目技术栈、品牌和用户确认的边界。专项不能自行跳过审稿，也不能替用户批准安装依赖。详见[协同规则](../skills/product-ui-design/references/design-orchestration.md)。

- **品牌网站**　用 Taste 明确视觉重心，设计滚动或空间叙事，再按实际技术选 GSAP 或原生实现，最后核对键盘、SEO 和减少动态效果。
- **高频后台**　用 Interface Design 与 UI UX Pro Max 分配密度和对齐，把表现力集中在选中、执行、错误恢复与图表联动上。用 Impeccable 的文案、适配和异常处理能力做精修。
- **App 与桌面工具**　移动端重点验证手势取消、返回和触控区域，桌面端验证窗口变化、快捷键、焦点与宿主能力。
- **专项审查**　用反模板检查、动画诊断、实际渲染和旧版任务回归复核功能。仅有截图时不宣称动效已通过。

### 查看只读的专项选择示例

在仓库根目录运行以下只读命令。第一条为需要数据展示与动效编排的工作台原型选择专项，第二条只读取 Interface Design 的指定章节。去掉 `--root companions` 时检查默认技能目录与内置指南。返回的路径代表候选文件，是否启用以宿主为准。

```sh
python3 skills/product-ui-design/scripts/route_skills.py product preview data motion sequence --root companions
python3 skills/product-ui-design/scripts/route_skills.py component preview --only interface-design --section "One focal point per view" --root companions
```

## 分工与使用场景

这是选定并固定版本的专项集合。[查看每一项的提交号、出处与许可证](../THIRD_PARTY_NOTICES.md)。主项目使用 [MIT](../LICENSE)，每个上游目录保留自己的许可。GSAP 和 LottieFiles 条目提供设计与工程指导，运行时、付费插件或第三方服务仍需按项目情况配置。

### 产品设计、品牌与 Stitch

| 技能 · 可点开源码 | 分工 | 在什么情况下用 |
| --- | --- | --- |
| [ui-ux-pro-max](../companions/ui-ux-pro-max/SKILL.md) | 产品与行业 | 选行业风格、配色、字阶、图表。附本地可搜索数据和 Python 工具。 |
| [design-taste-frontend](../companions/design-taste-frontend/SKILL.md) | 品牌视觉 | 策划品牌站、活动页和作品集的构图、视觉重心与叙事。 |
| [interface-design](../companions/interface-design/SKILL.md) | 工作台 | 从任务、信息密度和操作频率推导后台、编辑器的组件与布局。 |
| [enhance-prompt](../companions/enhance-prompt/SKILL.md) | Google Stitch | 将模糊目标转成可设计的内容、布局与交互要求，用于指定的 Stitch 流程。 |
| [site-md](../companions/site-md/SKILL.md) | Google Stitch | 获准后整理站点任务与页面关系。不会提前创建 .stitch/SITE.md。 |

### 界面精修与可访问性

| 技能 · 可点开源码 | 分工 | 在什么情况下用 |
| --- | --- | --- |
| [baseline-ui](../companions/baseline-ui/SKILL.md) | UI Skills | 检查间距、控件状态、层级与基础交互的一致性。 |
| [improve-ui](../companions/improve-ui/SKILL.md) | UI Skills | 对照项目自身证据找出偏差。仅评审时在对话中提出修正建议。 |
| [fixing-accessibility](../companions/fixing-accessibility/SKILL.md) | UI Skills | 检查焦点、键盘路径、可访问名称、语义和触控。 |
| [fixing-metadata](../companions/fixing-metadata/SKILL.md) | UI Skills | 检查真实网页的标题、摘要、分享预览与索引信息。 |
| [fixing-motion-performance](../companions/fixing-motion-performance/SKILL.md) | UI Skills | 定位动画触发布局、重绘或主线程阻塞的场景。 |
| [adapt](../companions/adapt/SKILL.md) | Impeccable | 按屏幕尺寸和输入方式重排，检查窄屏和大字号。 |
| [harden](../companions/harden/SKILL.md) | Impeccable | 用长内容、网络失败、并发响应和空状态测试韧性。 |
| [clarify](../companions/clarify/SKILL.md) | Impeccable | 把按钮、空状态和报错改成能说明动作后果与恢复方式的文案。 |
| [web-design-guidelines](../companions/web-design-guidelines/SKILL.md) | Vercel | 对照 Web 界面规范核验表单、导航、交互和可访问性。 |

### 动效设计与编排

| 技能 · 可点开源码 | 分工 | 在什么情况下用 |
| --- | --- | --- |
| [motion-design](../companions/motion-design/SKILL.md) | LottieFiles | 将运动原则落到动作主次、节奏、预备和收尾。 |
| [animate](../companions/animate/SKILL.md) | Emil | 制作单个控件或页面的交互动效，明确时长、缓动和反馈。 |
| [animation-vocabulary](../companions/animation-vocabulary/SKILL.md) | Emil | 把“轻弹一下”“像橡皮筋”翻译成可讨论的运动术语。 |
| [choreograph](../companions/choreograph/SKILL.md) | Emil | 安排多个对象的进入、衔接、停顿和退出。 |
| [improve-animations](../companions/improve-animations/SKILL.md) | Emil | 复查现有效果的打断、反向、跳帧和交互阻塞。 |

### 移动端与 Apple 平台

| 技能 · 可点开源码 | 分工 | 在什么情况下用 |
| --- | --- | --- |
| [mobile-native](../companions/mobile-native/SKILL.md) | 移动端 | 处理原生导航、手势冲突、安全区和返回行为。 |
| [apple-design](../companions/apple-design/SKILL.md) | Apple 平台设计方法 | 按 Apple 平台的控件、层级与输入习惯校准设计。 |
| [animate-expo](../companions/animate-expo/SKILL.md) | 移动端 | 在已有 Expo 或 React Native 项目中规划手势、触觉与转场。 |

### GSAP

| 技能 · 可点开源码 | 分工 | 在什么情况下用 |
| --- | --- | --- |
| [gsap-core](../companions/gsap-core/SKILL.md) | GSAP | 组织补间、缓动、上下文和清理。 |
| [gsap-timeline](../companions/gsap-timeline/SKILL.md) | GSAP | 用标签、重叠和相对时间安排多段动画。 |
| [gsap-scrolltrigger](../companions/gsap-scrolltrigger/SKILL.md) | GSAP | 将滚动进度映射到场景，处理刷新与断点切换。 |
| [gsap-plugins](../companions/gsap-plugins/SKILL.md) | GSAP | 按实际环境选择可用插件并核对依赖。 |
| [gsap-react](../companions/gsap-react/SKILL.md) | GSAP | 处理 React 组件作用域、更新与卸载清理。 |
| [gsap-frameworks](../companions/gsap-frameworks/SKILL.md) | GSAP | 处理其他框架的挂载、路由切换和销毁。 |
| [gsap-utils](../companions/gsap-utils/SKILL.md) | GSAP | 将输入范围映射为动画参数，控制吸附、取值范围和分布。 |
| [gsap-performance](../companions/gsap-performance/SKILL.md) | GSAP | 分析滚动卡顿、重绘、重复计算和资源释放。 |
