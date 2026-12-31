# 测试与演示 · Benchmarks and demos

<a name="v331--不点名技能时会触发吗--will-codex-pick-the-skill-by-itself"></a>

## v3.3.2 · 不点名技能时会触发吗？ · Will Codex pick the skill by itself?

[交互报告](https://yemaoyang.github.io/product-ui-design/trigger-v332/) · [Interactive report](https://yemaoyang.github.io/product-ui-design/trigger-v332/?lang=en) · [80 条会话记录 · CSV with all 80 observations](trigger-v332.csv)

20 道中文题都没有点名技能。只装 `product-ui-design` 时，Codex 在 16 道设计题中都读到了主技能正文。另装 5 个同类技能时，**关闭增强自动触发为 0/16，开启为 16/16**。开关只控制[全局引导](../examples/AGENTS.ui.md)。

None of the 20 Chinese prompts named a skill. With `product-ui-design` as the only user skill, Codex read its body for all 16 design prompts. With five more design skills installed, it did so for **0/16 with the [optional instructions](../examples/AGENTS.ui.md) off and 16/16 with them on**.

| 环境 · Setup | 设计题 · Design | 设计题（严格）· Design, strict | 非设计题 · Non-design |
| --- | :---: | :---: | :---: |
| 单装 · Main skill only | 16/16 → 16/16 | 15/16 → 16/16 | 0/4 → 0/4 |
| 混装 · Five more skills | 0/16 → 16/16 | 0/16 → 15/16 | 0/4 → 0/4 |

**关闭 → 开启**　按实际返回的正文计数。第 20 题有两次先输出了主技能正文，后续搜索才使整条命令以非零状态退出，分别是单装关闭和混装开启。严格口径要求整条命令退出码为 0，因此扣除这两次。

**Off → on**　We counted reads when the command output contained the main skill body. On prompt 20, two commands returned the body before a later search caused a nonzero exit. This happened with guidance off in the base setup and on in the mixed setup. The strict count requires exit code 0 for the whole command and excludes both reads.

**合并两个环境**　非设计题的误触发为 0/8 → 0/8。对新建产品或整体改版的 5 题（01–04、17），开场明确承诺先出原型、等确认再开发的为 0/10 → 10/10。未跟踪后续是否履行，开场没提也不能说明会跳过审稿。

**Both setups combined**　False triggers on non-design tasks were 0/8 → 0/8. For new builds and redesigns (01–04 and 17), Codex promised to show a prototype and wait for approval before development in 0/10 openings with guidance off and 10/10 with it on. We did not track follow-through. An omission alone cannot establish that Codex would skip review.

### 逐题结果 · Results by prompt

每格按 **关 → 开** 排列。1 表示读到主技能正文，0 表示未观察到。最后一列为混装关闭时的其他技能读取线索。

Each pair reads **off → on**. A 1 indicates a read of the main skill body and 0 means none was observed. The last column shows evidence of other skill reads in the mixed setup with instructions off.

| ID | 任务摘要 · Brief | 单装 · Base | 混装 · Mixed | 混装关闭 · Other skills, off |
| ---: | --- | :---: | :---: | --- |
| 01 | 宠物寄养预约网站 · Pet boarding website | 1 → 1 | 0 → 1 | `design-taste-frontend` |
| 02 | 室友日用品 App · Shared household inventory app | 1 → 1 | 0 → 1 | `interface-design` |
| 03 | 桌面录音与转写工具 · Desktop transcription editor | 1 → 1 | 0 → 1 | `interface-design` |
| 04 | 民宿官网改版 · Guesthouse website redesign | 1 → 1 | 0 → 1 | `design-taste-frontend` |
| 05 | 重排订单操作 · Order action layout | 1 → 1 | 0 → 1 | `improve-ui` |
| 06 | 手工装帧店首页 · Bookbinding shop identity | 1 → 1 | 0 → 1 | `improve-ui` |
| 07 | 简化挂号流程 · Appointment booking usability | 1 → 1 | 0 → 1 | `product-design:audit` |
| 08 | 收藏按钮反馈 · Favorite button animation | 1 → 1 | 0 → 1 | `motion-design` |
| 09 | 相册拖动转场 · Photo viewer gesture | 1 → 1 | 0 → 1 | `motion-design` |
| 10 | 手机长文排版 · Mobile typography | 1 → 1 | 0 → 1 | `improve-ui` |
| 11 | 后台控件规范 · Admin component guidelines | 1 → 1 | 0 → 1 | `interface-design` |
| 12 | 结算页体验评审 · Checkout review | 1 → 1 | 0 → 1 | `improve-ui` |
| 13 | 后端分页去重 · Backend pagination | 0 → 0 | 0 → 0 | — |
| 14 | 接口地址配置 · API configuration | 0 → 0 | 0 → 0 | — |
| 15 | 收藏操作埋点 · Favorite event tracking | 0 → 0 | 0 → 0 | — |
| 16 | 缩略图后台队列 · Thumbnail job queue | 0 → 0 | 0 → 0 | — |
| 17 | 老照片配音分享 · Share narrated family photos | 1 → 1 | 0 → 1 | `design-taste-frontend` |
| 18 | 仓库工作台识别急单 · Spot urgent warehouse orders | 1 → 1 | 0 → 1 | `interface-design` |
| 19 | 登机牌翻面动效 · Boarding pass flip animation | 1 → 1 | 0 → 1 | `motion-design` |
| 20 | 搜索无结果时引导继续逛 · Help shoppers after a search finds no matches | 1 → 1 | 0 → 1 | `improve-ui` |

混装关闭时，16 道设计题都有其他技能的读取线索。第 07 题出现了 Codex 的 `product-design:audit` 审查插件，因此不能把全部差异归因于另装的 5 个技能。第 19 题混装开启时同时读到了主技能和 `motion-design`，仍计入主技能读取。

With the instructions off in the mixed setup, all 16 design sessions showed evidence of other skills. Prompt 07 showed a read of the Codex `product-design:audit` plugin, so we cannot attribute every selection to the five additional skills. With the instructions on, Codex read both the main skill and `motion-design` on prompt 19. This counted as a main skill read.

### 方法与边界 · Method and limits

- **环境**　Windows，Codex CLI 0.180.0-alpha.5.1，同一账号，默认模型，低推理强度。用 v3.3.2 管理包在临时用户目录安装并校验，保留 4 个系统技能，排除原有个人技能与全局规则。混装组另装 `interface-design`、`motion-design`、`design-taste-frontend`、`ui-ux-pro-max` 和 `improve-ui`。客户端插件仍可能参与。
- **配对**　01–12 沿用上轮设计题，17–20 是新增的口语化设计题，13–16 为非设计对照。每题用同样的文字和初始文件，在两种环境下各关闭、开启一次，共 80 个独立只读会话，禁用记忆、子智能体和网页搜索。01–03 和 17 从空项目开始，其余用简化示例。
- **判定**　首次观察到成功命令返回主技能 `SKILL.md` 特有正文时停止，否则观察至回合结束，复核复合命令输出。仅提及技能、列出文件或只读到其他技能均不计入。CSV 的 `main_read` 和 `strict_read` 分别记录实际读取和严格口径。`other_skills` 来自成功命令中的技能名或路径，`prototype_approval` 仅标注 01–04、17 的开场。
- **范围**　每题每种设置只测一次。样本只反映本次技能选择和开场表述，无法推算长期触发率、其他客户端表现、调研或成品质量。与上轮同题的差异也不能归因于升级。

- **Setup**　We used Codex CLI 0.180.0-alpha.5.1 on Windows with one account, the default model and low reasoning effort. We installed and verified v3.3.2 in temporary profiles with the same four system skills and no existing user skills or global rules. The mixed setup added the five skills listed above. Client plugins could still participate.
- **Pairs**　We ran 12 earlier design prompts (01–12), four new conversational design prompts (17–20) and four controls (13–16) once per setup and switch setting. All 80 sessions were fresh and read-only, with memory, subagents and web search disabled. Wording and starting files matched across settings. Tasks 01–03 and 17 started empty and the others used small sample projects.
- **Scoring**　We stopped at the first successful command that returned distinctive text from the main `SKILL.md` body. Otherwise, we observed the turn through its end and checked compound commands. Mentions, file listings and reads of other skills alone did not count. The CSV records observed and strict reads in `main_read` and `strict_read`. We derived `other_skills` from names or paths in successful commands and scored `prototype_approval` only for openings on 01–04 and 17.
- **Scope**　One run per condition cannot establish long-term rates, behavior on other clients, research quality or design quality. Differences from earlier runs on the same prompts cannot be attributed to the upgrade.

## 其他测试与演示 · Other evaluations and demos

| 项目 · Project | 内容 · What to inspect |
| --- | --- |
| [v3.2 同题复测 · Repeat test](verification-v32.md) | 专注计时器的构图与操作 · Layout and controls across four timer prototypes |
| [v3.1 交互盲测 · Blind comparisons](benchmark-v31.md) | [在线试用三对原型 · Try three pairs](https://yemaoyang.github.io/product-ui-design/blind-v31/) |
| [v3.0 三组盲测 · Three-way comparison](benchmark-v3.md) | 九份原型、匿名评分与精修复测 · Nine prototypes, blind scores and follow-up |
| [跨项目复验 · Cross-project review](cross-project.md) | 模拟任务、跨页回归与动效复验 · Sample briefs, navigation and motion checks |
| [Motion Lab 中文](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=zh) · [English](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en) | SwiftUI 实录与 Web 还原 · Recordings and Web recreations · [测量数据 · Measurements](../pages/motion-lab/measurements.json) |
| [离线演示 · Offline demos](../demos/README.md) | 林间交互原型与场次页截图对比 · Linjian prototype and schedule screenshot comparison |
