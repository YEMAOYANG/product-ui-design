# Changelog · 更新记录

## 3.3.2

- 将增强自动触发的推荐放到中英文首页安装指令旁和[代装指南](INSTALL.md)开头。符合条件的 Codex 首装通过核验后，代装 AI 展示生效路径和规则原文，说明跨项目选用的好处，直接询问一次。免 Python 包自带同版 [POST_INSTALL.md](skills/product-ui-design/POST_INSTALL.md)。
- 默认保留已有配置。明确同意且预览一致才备份并在末尾追加，原文和顺序不变。暂不开启、已有引导、复装和手动更新均不重复询问。修复 Windows 受限进程可能无法访问自身暂存目录的问题。设计与审稿流程不变。
- 仅有规则文件写权限时，仍可撤销位于末尾的完整未改动段落。如果后面还有用户内容而目录不可写，管理器会保留原状并提示所需权限。
- Both READMEs, the installation guide and the verified Codex receipt now recommend enhanced selection on eligible first installs. The copy-only archive includes a matching preview and decision guide. The agent explains the benefit, shows the active path and exact text, then asks once.
- With explicit consent and a matching preview, the manager backs up the existing file and appends one section, preserving its contents and order. Reinstalls and manual updates skip the offer. Windows staging now works with restricted tokens. The design and approval workflow is unchanged.
- With file-only access, the manager can undo an unchanged final section. If later text requires a safe replacement and directory access is unavailable, it preserves both the instructions and the receipt and reports the missing permission.

## 3.3.1

- Codex 首次安装并核验成功后，代装 AI 可按安装器给出的路径和引导原文，直接询问是否开启增强自动触发。只有明确同意才写入。已有个人引用、已启用、无法判断、明确拒绝、重复安装、手动更新及其他客户端均跳过询问。
- 识别旧网页中的批量注册、替换个人技能和默认写全局规则等过期说明。安装时可用 `--release-tag` 在写入前核对正式标签与包版本。安装器不联网检查更新。双击安装和免 Python 首装的处理见[安装说明](INSTALL.md)。
- After a verified first Codex install, the agent can show the proposed instruction and ask once. The installer never waits for input. Global edits require separate consent. Existing guidance, uncertain status, refusals, reinstalls, updates and other clients skip the offer.
- Follow the selected release instead of stale search results. `--release-tag` checks the supplied tag against the package version before writing. The check works offline. See the [English README](README.en.md).

## 3.3.0

- GitHub 首页默认展示[中文说明](README.md)，可切换至 [English](README.en.md)。

- 安装器与双击入口默认仅新增一个技能和 30 份内置指南。相同版本免写，遇到同名、重复、改动或旧版时保留原件并说明原因。更新和旧套件迁移由用户分别发起。
- Codex 可选择启用或关闭全局引导。预览会列出规则路径和操作，普通安装与更新保留原有规则。独立技能包支持免 Python 首次安装。先审稿再开发、调研与动效验收流程保留。
- Install one skill with 30 internal guides. Identical installs leave files untouched. Conflicts and version changes stop before writing. Updates and legacy migration require separate actions.
- Opt into or remove a short Codex prompt. Previews identify rule edits. Routine installs and updates preserve existing instructions. A ready-to-copy ZIP supports a Python-free first install. Research, prototype approval and motion review remain part of the skill.
- [安装与手动更新 · Installation and manual updates](INSTALL.md)

## 3.2.0

- 首稿前主动搜索国内外同任务产品，实看界面和动效，对照可见旧稿，重排可套用的布局。交付简述证据与取舍。新增 MotionSites、Jiro、NameThatUI、Uiverse、Inspira UI、Anime.js，合计 80 个入口、32 个公开索引。改进相关性、同源去重和候选排序。可选实图对比新增镜像检查。
- Search for real Chinese and international peers before sketching, inspect the screens, try or replay chosen effects and explain a design choice with links. Compare visible prior work for repeated layouts. Six additional public indexes bring coverage to 80 destinations and 32 indexes. Improve relevance and upstream diversity. Optional screenshot diagnostics check mirrored layouts.
- [实测与边界 · Verification](docs/verification-v32.md) · [手动更新 · Manual updates](INSTALL.md)

## 3.1.0

- 同类设计趋同时转向跨领域参考，用同一内容比较不同构图。加强色彩来源、文字排版、对象驱动的特效与并排评审。新增可选实图色块和边缘分布比较，保留一个技能入口、按需专项、先审稿再实施和手动更新。
- Broaden reference selection, compare compositions with the same content, ground palettes in materials, tune typography, tie motion to the object and review peer screens side by side. Optional local image diagnostics. One skill, on-demand guides, approval before implementation and manual updates remain in place.
- [三组交互盲测 · Three interactive comparisons](https://yemaoyang.github.io/product-ui-design/blind-v31/) · [实测方法 · Method](docs/benchmark-v31.md)

## 3.0.0

- 安装后只注册一个入口。保留 30 份内置指南和 74 个参考入口，支持按标题加载章节。精简全局规则、按任务调研，保留先审稿、明确批准后实施、实图复验和手动更新。
- 对照清单改为可选。支持静态实图与聚焦动效，拒绝示例域名。新增[三组匿名原型对照](docs/benchmark-v3.md)。
- **迁移**　从 v3 发行包执行 [install](INSTALL.md)，保留旧备份。v2.8 的更新器会在写入前停止。托管内容有本地修改时暂停。
- One registered skill, 30 internal guides and 74 destinations. Read relevant sections on demand. Research follows the task. Keep approval, rendered review and manual updates. Optional records support static screens and focused motion. Placeholder sources no longer qualify.
- **Migration** · Use [install](INSTALL.md) from the extracted v3 archive. Keep v2 backups. The v2.8 updater stops before writing. Managed edits pause replacement. See the [blind prototype comparison](docs/benchmark-v3.md).

## 2.8.0

- 从同一任务的两件实际作品中比较构图，记录借鉴和舍弃的依据。原尺寸精修最弱细节，对照静帧、特效峰值和落定结果。新增 [`--curate` 检查](skills/product-ui-design/references/selection.md)，兼容原有记录。
- 共 74 个参考入口，新增 7 个设计来源和 10 个创意特效来源，8 个新增公开目录可检索。Screenlane 与 Page Flows 合并计数。候选优先匹配对象和触发，合并跟踪链接并展示命中词。
- Compare two relevant products, refine visual detail at actual size and check the most expressive moment against a still frame. The new `--curate` check builds on existing art-direction records. Search now prioritizes object and trigger, deduplicates tracking variants and supports eight additional public indexes across 74 destinations. Approval and manual updates remain unchanged.

## 2.7.0

- 优先打磨布局、字体、图形细节与标志性特效。从参考中提炼构图和跨页变化，保留用户确认的风格与交互。
- 增加[跨页实图与操作复验](skills/product-ui-design/references/flow-review.md)、离线对照画布、单项目和跨项目重复提示。旧清单、局部轻量处理、先审稿再开发与手动更新保留。
- 增加 10 个按需浏览的设计参考入口。快速检索最多补两个相关专项，区分产品、动效、技法与展示用途。
- Prioritize composition, visual craft and signature effects. Compare rendered states offline, flag recurring descriptions and replay the next action against the prior result. Ten new browser destinations extend research selectively. Existing records, approval and manual updates remain supported.

## 2.6.0

- 从产品特有的任务、内容和约束推导布局、视觉语言和标志性交互。按需比较不同方向，补查针对新方向的实际材料。
- 完整原创设计增加 `--art-direction` 证据和独立评审或明确自查。发现问题要修正并复测，保留轻量维护、先审稿再开发与手动更新。
- 增加[八类跨项目回归样例](docs/cross-project.md)与本地重复描述检查，保留已确认的设计系统。
- Product-specific art direction, focused cross-domain research and signature interactions. Review the rendered work independently where available and document revisions. Eight regression briefs and a local direction comparison tool accompany the existing approval and manual update workflow.

## 2.5.0

- 从具体内容、用户决策和关键动作构思与复验，减少模板感。加入本机分场景偏好，明确授权才保存、修改或忘记。
- 按平台与目标优先检索，按需扩展至 47 个入口。21st.dev 仅通过已授权的官方工具或人工直达。离线提取可见 AI 提示中的线索，区分演示、调用、实现和生效参数。
- 增加离线多方案画布与可选像素差异图。保留先审稿再开发、增量维护 DESIGN.md、30 个专项和手动更新。
- Design from real product content and check for generic layouts. Recall local preferences by context. Only explicit requests change them.
- Prioritize relevant research, with 47 destinations including an optional 21st.dev handoff. Inspect visible prompts offline and distinguish demos, callers and effective motion parameters.
- Compare designs and open prototypes on offline boards. Locate visual changes with an optional pixel mask. Approval, incremental DESIGN.md updates, 30 specialists and manual updates remain in place.

## 2.4.0

- 加入 46 个国内外参考入口，按项目和操作选择 18 个公开索引与 28 个浏览入口。支持 Vue Bits、Flutter、Electron 和完整手机 App 页面流程，区分候选、实际观察与真机验收。
- 原创与迁移比较三个独立来源，移植与转载去重。记录原创收益、取舍和迁移偏差。严格复现聚焦指定版本。
- 支持关联源码的只读分析、关键参数定位、按时长加权的轨迹误差与可选速度容差。保留先审稿再开发、按需维护 DESIGN.md、30 个专项及手动更新。
- Route bilingual research through 18 public indexes and 28 browser destinations. Include Vue Bits, Flutter, Electron and mobile task flows. Distinguish discovery, observed playback and device checks.
- Compare independent sources and document original ideas or deliberate adaptations. Trace related source files, measure time-weighted error and optionally check velocity. Strict matching stays focused on the chosen reference.
- The preview approval step, incremental DESIGN.md workflow, 30 bundled specialists and manual updates remain in place.

## 2.3.0

- 区分原创、机制迁移和严格复现。按参考版本整理提示词、源码、录屏与演示，支持 Stringers、固定提交的公开 GitHub 文件、本地材料及通用链接。核对源码指纹、参数映射与无源码时的估算边界。
- 新增实测轨迹与事件对照，复查过冲、回弹和中途反向。按需增量维护项目级 `DESIGN.md`。保留审稿流程、30 个专项与手动更新。
- Added per-effect intent, reference intake, platform-aware source and replay checks, and equivalent prompts. Compare measured trajectories and events, flag missing or conflicting evidence, and carry approved parameters into project design guidance.
- Existing approval, 30 bundled specialists and manual updates remain in place.

## 2.2.0

- 将主动调研扩展到局部美化与单组件创意。按用户目标、对象、触发和状态变化跨行业找参考。分别检查国内外界面、业务和动态资料。
- 新增 Stringers 设计技能与动效只读检索。实际应用视觉与动效专项，设计前检查调研记录，预览与实装分别复验并精修。
- 核心判断原则、先审稿再开发和手动更新保持不变。同步更新中英文说明与全局规则示例。
- Creative changes of any size now start with bilingual research, separate interface and motion observations, and applied specialist guidance. Read-only Stringers helpers cover skill discovery and motion references.
- Check evidence before design and replay transitions during preview and implementation review. The core principles, approval workflow and manual updates remain in place.

## 2.1.0

在中英文首页添加一句话安装示例和 [AI 安装指南](INSTALL.md)。`install --verify` 和 `update --verify` 可在操作后核验主技能和 30 个专项。独立的 `verify` 只读取本机文件，遇到缺失、内容不匹配、重复副本或明确禁用的 Codex 路径时返回非零退出码。

Both READMEs now link to the [agent installation guide](INSTALL.md). Use `install --verify` or `update --verify` to check the suite after writing. The standalone `verify` command checks files and receipts offline and reports missing, altered, duplicate or explicitly disabled Codex entries with a nonzero exit status.

## 2.0.2

调整四个专项的说明头部字段以兼容 Codex 技能校验器，保留参数说明、版本信息和上游许可。为整套技能增加元数据回归检查。

Normalized four companion headers for the Codex validator. Parameter guidance, version information and licenses are retained. Added a metadata regression test across the suite.

## 2.0.1

在线更新通过本仓库的最新发行页定位正式版本，避免受 GitHub 匿名 REST API 限额影响。仍会核对仓库、标签、包内版本和专项摘要。2.0.0 用户请重新下载压缩包，以获得新版更新器。

The updater follows this repository's latest release page without requiring GitHub REST API quota. It checks the repository, stable tag, package version and companion digests. Download a fresh ZIP to replace the 2.0.0 updater.

## 2.0.0

- 只发布一个完整版。主技能和 30 个带来源及许可证的专项随包离线安装，另检测 6 种外部能力。按任务选择需要的设计、动效、工程和验收方法。
- 保留核心设计判断与先审稿再开发流程。新增特效选型、动效编排、还原度检查与修正后复验。补齐中英文使用指南与逐项清单。
- 安装和更新前校验专项，备份后覆盖同名技能，归档重复项，支持预查、失败回退和卸载恢复。1.x 用户请重新下载并运行 2.x 安装器。

The single edition ships the core and 30 pinned, licensed specialists for offline installation and detects six external capabilities. Task routing, visual effects, motion recipes and evidence-based review extend the original design principles and approval gate. Both guides cover each specialist. Install and update now validate bundled files, back up existing skills and archive duplicates. Dry runs, rollback and restoration on uninstall are supported. **Users of 1.x should download and run the new installer.**

## 1.0.0

- Research, high-fidelity screens, interactive prototypes, explicit approval, project design rules and visual QA.
- Install, update and remove the core skill for Codex, Claude Code or Google Antigravity. Detect nine optional skills and install three pinned integrations on demand.
- Two offline examples covering design revisions and reproducible screenshot comparison.

首个公开版本包含调研、同版高保真稿与交互原型、确认后开发、项目规范增量维护及还原度复测。支持三端安装管理，检测九项可选技能，按需安装其中三项。附两套离线演示。
