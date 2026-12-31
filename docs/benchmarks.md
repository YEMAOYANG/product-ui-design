# 测试与演示 · Benchmarks and demos

## v3.3.1 · 不点名技能时会触发吗？ · Will Codex pick the skill by itself?

12 道中文设计题都没有点名技能。**只装主技能时，无论是否开启增强自动触发，Codex 都在 12/12 题中读取了主技能。** 另装 5 个同类技能后，关闭时为 1/12，开启时为 12/12。开关只控制[全局引导](../examples/AGENTS.ui.md)，两组都安装了 `product-ui-design`。

With only `product-ui-design` installed as a user skill, Codex read it for **12/12 design prompts** with or without the [optional instructions](../examples/AGENTS.ui.md). With five other design skills installed, it read the main skill for 1/12 prompts with the instructions off and 12/12 with them on. None of the Chinese prompts named a skill.

| 环境与题型 · Setup and task | 关闭 · Off | 开启 · On | 两边都读 · Both | 仅开启 · On only | 仅关闭 · Off only | 都没读 · Neither |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 新装 · Base, design | 12/12 | 12/12 | 12 | 0 | 0 | 0 |
| 混装 · Mixed, design | 1/12 | 12/12 | 1 | 11 | 0 | 0 |
| 新装 · Base, non-design | 0/4 | 0/4 | 0 | 0 | 0 | 4 |

**开场说明**　新装环境下，第 01–04 题在两组都触发了主技能。开场明确提到先做原型、等用户确认再开发的，关闭时有 0/4，开启时有 4/4。此次未跟踪后续是否按约定审稿。

**Opening messages**　Both base groups read the skill for tasks 01–04. With the instructions off, 0/4 openings explicitly promised a prototype and approval before implementation. With them on, 4/4 did. Follow-through was outside the observation window.

### 逐题结果 · Results by prompt

[56 条会话记录与中文题目 · CSV with all 56 outcomes and exact Chinese prompts](trigger-v331.csv)

下表每格按 **关 → 开** 排列，1 表示读到主技能正文，0 表示未读到，— 表示未测。最后一列只列混装关闭时检出的其他设计技能。

Each pair reads **off → on**. A 1 means Codex read the main skill body, 0 means no observed read, and — means untested. The last column lists other design skills detected in the mixed setup with instructions off.

| ID | 任务摘要 · Brief | 新装 · Base | 混装 · Mixed | 混装关闭 · Other skills, off |
| ---: | --- | :---: | :---: | --- |
| 01 | 宠物寄养预约网站 · Pet boarding website | 1 → 1 | 0 → 1 | `design-taste-frontend` |
| 02 | 室友日用品 App · Shared household inventory app | 1 → 1 | 1 → 1 | 未检出 · None detected |
| 03 | 桌面录音与转写工具 · Desktop transcription editor | 1 → 1 | 0 → 1 | `interface-design` |
| 04 | 民宿官网改版 · Guesthouse website redesign | 1 → 1 | 0 → 1 | `design-taste-frontend` |
| 05 | 重排订单操作 · Order action layout | 1 → 1 | 0 → 1 | `improve-ui` |
| 06 | 手工装帧店首页 · Bookbinding shop identity | 1 → 1 | 0 → 1 | `improve-ui` |
| 07 | 简化挂号流程 · Appointment booking usability | 1 → 1 | 0 → 1 | `improve-ui` |
| 08 | 收藏按钮反馈 · Favorite button animation | 1 → 1 | 0 → 1 | `motion-design` |
| 09 | 相册拖动转场 · Photo viewer gesture | 1 → 1 | 0 → 1 | `motion-design` |
| 10 | 手机长文排版 · Mobile typography | 1 → 1 | 0 → 1 | `improve-ui` |
| 11 | 后台控件规范 · Admin component guidelines | 1 → 1 | 0 → 1 | `interface-design` |
| 12 | 结算页体验评审 · Checkout review | 1 → 1 | 0 → 1 | `improve-ui` |
| 13 | 后端分页去重 · Backend pagination | 0 → 0 | — | — |
| 14 | 接口地址配置 · API configuration | 0 → 0 | — | — |
| 15 | 收藏操作埋点 · Favorite event tracking | 0 → 0 | — | — |
| 16 | 缩略图后台队列 · Thumbnail job queue | 0 → 0 | — | — |

混装关闭时，11 个未读主技能的会话都检出了其他设计技能。其中 `improve-ui` 出现 5 次，`design-taste-frontend`、`interface-design` 和 `motion-design` 各 2 次。第 5 个同类技能 `ui-ux-pro-max` 在这 11 次中未检出。

With the instructions off in the mixed setup, all 11 sessions that skipped the main skill showed another design skill. We detected `improve-ui` five times, `design-taste-frontend`, `interface-design` and `motion-design` twice each, and `ui-ux-pro-max` zero times in those sessions.

### 方法与边界 · Method and limits

- **环境**　Windows，Codex CLI 0.180.0-alpha.5.1，同一账号，默认模型，低推理强度。用 v3.3.1 安装器在隔离的临时用户目录安装并校验，保留相同的 4 个系统技能，排除原有用户技能和全局规则。每次新建只读会话，禁用记忆、子智能体和网页搜索。
- **配对**　同一环境下，每题用相同文字和初始文件各跑一次关闭和开启。01–03 用空项目，其余用对应的简化示例。12 道设计题 × 2 种安装环境 × 2 种开关状态，加上只在新装环境测试的 4 道非设计题 × 2 种开关状态，共 56 次。
- **判定**　首次观察到读取操作返回码为 0 且输出含目标 `SKILL.md` 正文时停止，否则观察至该轮结束。仅提及名称、列出文件或读取其他技能均不计入。混装时另按成功输出中可识别的技能名记录同类技能，一次可检出多个。样本小，每个条件只跑一次，无法推算长期触发率、其他客户端表现或成品质量。

We used Codex CLI 0.180.0-alpha.5.1 on Windows with one account, the default model and low reasoning effort. We installed and verified v3.3.1 in isolated temporary profiles, retaining the same four system skills and excluding existing user skills and rules. Each session was fresh and read-only, with memory, subagents and web search disabled.

Each pair used identical wording and starting files. Tasks 01–03 started empty and the others used small sample projects. We ran the 12 design prompts in both setups and the four controls only in the base setup, once per switch setting, for 56 sessions.

Observation stopped when a read returned exit code 0 and showed text from the main `SKILL.md` body, or when the turn ended. Mentions, file listings and other skills did not count. We also recorded recognizable skill names in successful output in the mixed setup. Multiple skills could appear. One run per condition cannot establish long-term rates, performance on other clients or design quality.

CSV 中 `main_read` 记录主技能读取结果，`other_skills` 只在混装时检测，`prototype_approval` 只标注新装环境 01–04 的开场。空白表示无记录。

In the CSV, `main_read` records the main skill read. We tracked `other_skills` only in mixed sessions and scored `prototype_approval` only for base openings 01–04. Blank cells indicate no recorded value.

## 其他测试与演示 · Other evaluations and demos

| 项目 · Project | 内容 · What to inspect |
| --- | --- |
| [v3.2 同题复测 · Repeat test](verification-v32.md) | 专注计时器的构图与操作 · Layout and controls across four timer prototypes |
| [v3.1 交互盲测 · Blind comparisons](benchmark-v31.md) | [在线试用三对原型 · Try three pairs](https://yemaoyang.github.io/product-ui-design/blind-v31/) |
| [v3.0 三组盲测 · Three-way comparison](benchmark-v3.md) | 九份原型、匿名评分与精修复测 · Nine prototypes, blind scores and follow-up |
| [跨项目复验 · Cross-project review](cross-project.md) | 模拟任务、跨页回归与动效复验 · Sample briefs, navigation and motion checks |
| [Motion Lab 中文](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=zh) · [English](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en) | SwiftUI 实录与 Web 还原 · Recordings and Web recreations · [测量数据 · Measurements](../pages/motion-lab/measurements.json) |
| [离线演示 · Offline demos](../demos/README.md) | 林间交互原型与场次页截图对比 · Linjian prototype and schedule screenshot comparison |
