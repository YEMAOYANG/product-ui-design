# 可选的记录检查

日常设计直接看实图、试操作、修正再复测，无需写清单。需离线复盘、量化还原或交接已有记录时，可选用 `scripts/check_design_evidence.py`。它只检查记录结构和给定测量值，无法核实实际观看、审美或批准。不要为了通过检查而补写未观察的行为或引用。示例域名会被识别为占位符，其他地址仍需人工核实。

- 纯静态选 `"profile":"static"`。提供 `task`、`business`、`direction`。复验加 `review`，包含 `target`、`comparison`、`matches` 与记录目录内真实 PNG/JPEG 相对路径 `image`。无动效、地域或专项配额。静态不能代替动态复验。
- 动作对照可选 `"profile":"focused"`，按实际观察填写。保留所选动作的观察、原创建议或还原参数与复验要求，不要求其他候选、视觉来源数量或双专项。复验可附 `review.image`，单张图不能证明动作。
- 下面是兼容 v2 的专项对照格式，省略 `profile` 或填 `comparative` 时才执行原有对照数量和专项要求。仅适用于特意做该类对照的任务。独立专项路径用 `SKILL.md`，安装后的内置指导用 `specialists/<id>/GUIDE.md`。

## 旧版对照记录

1. 写清用户要完成的任务和业务判断。记录实际看过的国内和海外产品，写出影响构图的细节和取舍。文案和搜索摘要只能支持业务判断。两个语言版本的同一产品只算一个。
2. 原创与机制迁移按同一交互目标比较至少三个**独立来源**的动效。至少实际操作一个演示，或观看视频或连续帧。采纳的每个动作都要实看，记录关键动作、前后遮挡、节奏与回弹、如何中断或返回。视频未展示的行为要明确标注，并在原型验证。指定版本的严格复现直接研究该版本并核对源码及实录。
3. 按[协同分工](design-orchestration.md)实际读并应用相关设计与动效专项，写清每个技能改变了哪项决定。路径列表只帮助定位。脚本会读取本机 `SKILL.md` 的名称并核对角色。`skills` 只填本套件能核对的设计与动效专项。其他外部参考另行记录，不自动安装。
4. 先比较可行方向，暂拟一个与业务匹配的选项。用 `design` 检查证据后再确定方向。向用户简述最有用的视觉和动态来源、取舍和已用技能。无需为这一步增加审批。原有[先审稿再开发](design-preview.md)的要求仍然有效。

## 独立来源与原创取舍

- `motion[].source` 指向具体动作的页面、录屏、可操作文件或附件。一个网站的不同路径、子域、语言和查询参数通常只算一个来源。GitHub 按仓库区分项目。已知官网、原仓库和移植合并计算，例如 Vue Bits 与 React Bits 可比较平台差别，但合计只算一个来源。
- 同项目跨站镜像、转发或本地副本在 `origin` 标清原作者或上游项目的 HTTPS 链接。共用上游的作品合并计数，同一站点不能通过改填 `origin` 拆成多个来源。无上游信息的本地文件与附件合计最多算一个来源。输出的 `motion_sources` 仅为离线估计，工具不能辨认全部镜像或核实作者，人工核对后补充真实来源。缺少独立来源时优先换站。若用户只准在单库选型或访问受限，保持原模式并写 `limitations`，返回受限。
- `original` 与 `adapt` 为每项填 `decision` 和 `fit`。`use` 写出借鉴的规律及其价值，必须有 `seen`。`skip` 写具体冲突或成本。原创可全部放弃，仍需实看至少一个。原创另填 `innovation`，说明如何把观察转化为本项目独有的做法，写明触发、改变和可检查的用户收益。预览后用 `review.comparison` 复验这一主张。

## 原创方向的补充检查

需要检查选材记录时可按[选作品与打磨画面](selection.md)在现有艺术指导记录内追加 `selection`。设计运行 `python3 -B scripts/check_design_evidence.py --stage design --curate A.json`，复验用 `--stage review --curate`，完整连续操作再加 `--flow`。含 `art_direction.selection` 的记录自动检查。旧清单和只需原版艺术指导检查的任务仍可使用下列命令。

每个入选方向在原清单内放一个 `art_direction`，无需第二份文档。局部创新保留原来的轻量记录，按需启用扩展。旧清单仍可检查。出现 `art_direction` 时自动核对，严格复现无需该块。

对完整跨页或多状态的创作，在预览与实装复验时按[跨页看稿与操作推演](flow-review.md)把观察并入同一份 `review`，用 `--stage review --flow` 一次检查艺术指导和连续操作。局部任务或无连续操作的单一画面无需补整套记录。

- 设计时记录产品线索 `cue`、构图 `layout`、舍弃的不同解法与原因 `alternative`、跨状态规则 `language`、标志性操作 `signature` 和可观察的反馈 `feedback`。原有 `direction` 和 `innovation` 可简写结论和可验证收益。
- `study` 绑定此方向最关键的一条实看材料、观察和具体取舍。已有来源足够就复用。视觉用 `visual`，交互用 `interaction` 并指向有 `seen` 的同一个 `motion[].source`。未观察的检索建议不可填入。不能核实则标明受限。
- 复验时在已有 `review` 内增加 `critique`。按[独立检查](design-anti-patterns.md)记录谁看了、识别结果、同类替换结果和操作阻力。独立评审填 `independent`，分阶段自查填 `self`。保留方案填 `keep` 和 `reason`，改后通过填 `revised`、`revision`、`retest`。尚需返工填 `rework`，即便动效匹配也会返回不匹配。不能只改判定字段。

下列片段与后文导航示例合并即可试跑。设计阶段省略评审内容。字段只用于记录，结果仍需看实际画面。

```jsonc
{
  "art_direction": {
    "cue": "读者切换窄栏后常靠章节编号找回原段",
    "layout": "章号占固定列，标题展开时向右增加阅读宽度",
    "alternative": "完全折叠的浮层会拿走当前章节的定位点",
    "language": "章号与边注共用一条竖线，收起后标记仍在原列",
    "signature": "收起标题，沿原列返回正在读的章节",
    "feedback": "正文重排后首个可见段落不变，章节编号仍可见",
    "study": {
      "kind": "interaction", "source": "https://effects.example/collapse",
      "observation": "文字退出时图标仍在原位",
      "decision": "将固定图标替换成与正文对应的章号，方便定位"
    }
  },
  "review": {
    "critique": {
      "method": "self", "recognition": "隐藏名称后仍看出长文与章节关系",
      "peer_swap": "普通目录折叠会失去章号到段落的对应关系",
      "friction": "长章节名在收栏途中覆盖正文",
      "verdict": "revised", "revision": "限制标签绘制范围，单独保留章号",
      "retest": "长标题收放及快速反向后，原段落仍在首行，章号无遮挡"
    }
  }
}
```

## 只读检查

从本技能目录运行。可省略文件名或传 `-`，从标准输入读取 UTF-8 JSON。相对路径以清单所在目录为准，标准输入时以工作目录为准。Windows 可把 `python3` 换成 `py -3`，路径可用正斜杠。命令行文件名含空格时加双引号。清单仅保留在当前会话或独立预览目录，不写进业务项目。脚本只读本地文件，不请求网页。没有 Python 时按同一清单逐项人工检查，说明限制。

**禁联网**时只整理已有本地材料和附件。只核对构图、关键状态、内容与可达性时用上面的静态格式。旧版动态对照若缺少播放条件，用 `limitations` 说明。交付时区分哪些静态目标已核实、哪些动态表现未涉及。减少动态模式属于实际交互的一种状态，仍应检查它能否传达结果。

```sh
python3 -B scripts/check_design_evidence.py --stage design /path/to/brief.json
python3 -B scripts/check_design_evidence.py --stage review /path/to/brief.json
python3 -B scripts/check_design_evidence.py --art-direction --stage design /path/to/full.json
python3 -B scripts/check_design_evidence.py --art-direction --stage review /path/to/full.json
```

下例是格式演示，`.example` 地址与观察均为虚构，原样运行会返回缺项，技能路径按仓库根目录示意。实际使用须替换为真实证据。`source` 用公开页面地址、本地文件或 `attachment:附件标识`。`visual.kind` 支持 `page`、`screenshot`、`demo`、`video`。`seen.kind` 和 `review.kind` 支持 `interactive`、`video`、`frames`。

```json
{
  "mode": "original",
  "task": "收起导航以便阅读正文，随时返回当前章节",
  "business": "收折只改变可用空间，当前章节和正文阅读位置应保留",
  "visual": [
    {"region":"cn","product":"甲","source":"https://cn.example/a","kind":"page","layout":"图标列与章节名分开对齐","take":"保留图标列作为定位点"},
    {"region":"global","product":"乙","source":"https://global.example/b","kind":"screenshot","layout":"当前章节左侧有垂直标记","take":"窄栏仍保留标记，避免仅用颜色区分"}
  ],
  "direction": "用可收折的图标栏保留定位线索，把阅读空间让给正文",
  "innovation": "读长文时收栏，章节标记留在原图标旁，正文用同一段落锚点重排，读者不用重新找行。",
  "motion": [
    {"source":"https://effects.example/collapse","decision":"use","fit":"保留图标这一视觉锚点，收折时能追踪当前章节",
     "seen":{"kind":"interactive","start":"章节名与图标并排","middle":"文字淡出，栏宽缩小","end":"只留图标和当前章节标记","layers":"标签裁切在栏内，正文不被盖住","timing":"文字先退，宽度减速收窄","interrupt":"再次点击从当前宽度反向展开"}},
    {"source":"https://panels.example/overlay","decision":"skip","fit":"滑出浮层会遮住正文，桌面端舍弃"},
    {"source":"https://reader.example/dissolve","decision":"skip","fit":"整栏淡出也会隐藏当前章节标记"}
  ],
  "skills": [
    {"role":"design","path":"companions/interface-design/SKILL.md","use":"固定两种宽度下的图标和当前章节标记"},
    {"role":"motion","path":"companions/motion-design/SKILL.md","use":"收起时先淡出文字，展开时延后显示文字"}
  ],
  "review": {
    "target":"桌面端 1280px，预览 V2 的导航录像","kind":"video",
    "start":"显示章节名和图标","middle":"标签退出，正文区扩展","end":"窄栏保留图标和章节标记",
    "layers":"文字始终在栏内，正文无遮挡","timing":"文字先退，栏宽缓停","interrupt":"半途反向没有跳位",
    "replay":"连切三次，停在窄栏，阅读位置未变","reduced":"即时改变栏宽，保留当前标记",
    "comparison":"修正原先文字覆盖正文的偏差，慢放复测收折全程无遮挡","matches":true
  }
}
```

## 复用具体动效时要追加的证据

顶层 `mode` 与 `--mode` 应一致，原有无模式清单按 `original` 读取。只受启发的创作沿用上例。决定采用某项具体动作后要转用 `adapt` 或 `strict`。按每个效果单独检查，多个效果可共用相同业务和调研记录。

- `adapt` 机制迁移在上例基础上增加下方 `fidelity` 和复验字段。保留国内外界面与三个独立动效来源，`fidelity.reference` 必须指向实看并标为 `use` 的动作。用 `fidelity.deviations` 写明保留和调整的部分，可省略 `innovation`。
- `strict` 严格复现只需指定动态来源及对应实现，无需另找竞品。用户只给灵感或希望自主设计时不能选此模式跳过调研。两种模式都需实际使用专项，按[还原流程](motion-fidelity.md)完成资料核对。严格复现不意味着用户已经授权开发。
- 用 `motion_reference.py` 获取材料。将官方提示词中符合项目要求的约束或等效指引落实在 `mechanism`、`parameters` 和 `deviations` 中，逐一标出参考值、单位、目标端映射与理由。`version` 标明版本，`alignment` 说明如何核实看到的画面与源码一致。有冲突先核实，不能把不同版本拼在一起。
- 实际追到实现后填 `basis: "source"`、`source`、原始字节的 `sha256` 和 `trace`。`trace.implementation` 标出决定动作的文件和位置，`trace.effective` 解释调用方、触发条件和最终生效的覆盖值。没有覆盖也说明如何确认。优先填实际实现文件而非展示页，工具重算本地摘要，HTTPS 只做离线记录。旧清单中实现和演示共用同一本地文件且能识别动作代码时兼容缺失的 `trace`。
- 只有提示词、示例调用或录屏，或无法确定关键实参时，填 `basis: "estimated"` 和 `unavailable` 的具体原因，标出画面实测与估算，结果为受限。只有图片不能填动态观察。`motion_reference.py` 的原始结果不是验收清单，静态线索、文件摘要或链接不能代替核查。没有运行证据不能判定还原通过。

**只有聊天附件时**，`motion_reference.py` 的 `--video`、`--demo` 和 `--still` 接受 `attachment:附件标识`。例如 `python3 -B scripts/motion_reference.py --video "attachment:侧栏 v1.mp4" --target "Electron / Vue"`。工具只记录标识，不读取、播放或上传附件，`observed` 仍为 `false`。在宿主中实际回放后，才填 `seen`。不要把附件标识传给 `--source`、`--source-file` 或 `--related`，也不要把源码当成界面或动态证据。

仅有录屏时，`motion[].source`、`fidelity.reference` 和复验时的 `review.reference` 使用同一标识。`version` 标明录屏版本，`alignment` 记录实际核对的片段、时间段和触发条件。已确认是指定片段时填 `aligned: true`，仍按 `basis: "estimated"` 说明源码缺失，不能声称参数已从源码核实。仅在确有版本冲突时填 `aligned: false`。无法确定片段时省略 `aligned`，在 `limitations` 中说明缺口。

下面是可复测的离线格式样例。使用完整仓库根目录作为工作目录，通过标准输入传入或把示例路径改为实际位置。源码指向仓库的测试夹具，实施端记录仅为演示，不能作为项目证据。设计前可省略 `review`。

```json
{
  "mode": "strict",
  "task": "按已有示例还原详情浮层入场",
  "business": "显示详情，重复触发时能及时关闭",
  "direction": "沿用当前组件和文案，保留入场的一次过冲",
  "motion": [{
    "source": "tests/fixtures/reveal.html", "fit": "指定行为",
    "seen": {"kind":"interactive","start":"下移且透明","middle":"略过目标后回落","end":"归零且不透明","layers":"不盖住开关","timing":"180ms 到峰，300ms 归位","interrupt":"关闭立即隐藏"}
  }],
  "skills": [
    {"role":"design","path":"companions/interface-design/SKILL.md","use":"保留原入口和内容位置"},
    {"role":"motion","path":"companions/motion-design/SKILL.md","use":"按峰值拆开两个阶段"}
  ],
  "fidelity": {
    "reference":"tests/fixtures/reveal.html","platform":"CSS Animation","target":"Web Animations",
    "version":"reveal v1","aligned":true,"alignment":"演示由同一 HTML 内的关键帧驱动",
    "basis":"source","source":"tests/fixtures/reveal.html","sha256":"0834ecb6b8df4fc84f605f2def875e565eca6088c32dc7de661eb2f5ff29a707",
    "trace":{"implementation":"reveal.html 7–14 行的 reveal 关键帧与面板动画","effective":"21–23 行点击切换 hidden，普通动态模式使用第 13 行 300ms linear，没有调用方覆盖"},
    "mechanism":"点击触发，先上行再回落。再次点击立即隐藏",
    "parameters":[
      {"name":"时间与曲线","reference":"300ms linear，峰值在 60%","target":"300ms 线性，关键帧偏移 0.6"},
      {"name":"Y / 透明度","reference":"20px → -4px → 0px，0 → 1 → 1","target":"逐帧保留原位移和透明度"}
    ],
    "deviations":"只替换执行方式，保持触发和时序",
    "acceptance":"三个关键点偏差不超过 0.5px 和 0.01 透明度，减少动态时直接显示"
  },
  "review": {
    "target":"预览 v1，桌面浏览器","reference":"tests/fixtures/reveal.html","kind":"interactive",
    "start":"下移 20px","middle":"上行至 -4px","end":"归零","layers":"开关无遮挡",
    "timing":"180ms 过冲，300ms 归位","interrupt":"关闭立即隐藏","replay":"连续开关无残影",
    "reduced":"减少动态时直接显示","comparison":"在相同触发点读取计算样式并对照",
    "parameter_check":"位移、透明度和峰值时刻一致","performance":"只采样位置和透明度，未测真机帧耗时",
    "checkpoints":[
      {"at":"0ms","expected":"20px / 0","actual":"20px / 0","matches":true},
      {"at":"180ms","expected":"-4px / 1","actual":"-4px / 1","matches":true},
      {"at":"300ms","expected":"0px / 1","actual":"0px / 1","matches":true}
    ],
    "matches":true
  }
}
```

在目标预先约定允许偏差。`review.reference` 指向核定的基准，分别记录预览与实装结果。有数值轨迹优先把 `checkpoints` 换成 `"measurements":"motion.json"`，按[采样指南](motion-comparison.md)提供两组实测值。检查器会重新运行对比，任何超差均优先判定不符。遮挡、材质等难以量化的行为可用至少三组按时间或触发阶段定位的 `checkpoints` 逐项对照，切勿用笼统结论代替。帧率及真机等未验证的关键项另列 `limitations`。

## 对照复验

`design` 阶段省略 `review`。有预览或正式实现后再按真实条件填 `review`。观察了多个候选时，`review.reference` 填作为主要对照的 `source`。按[还原度检查](visual-fidelity.md)对齐触发动作、时间点和视口，实际重播、快速连续操作、中断返回并检查减少动态模式。对比原参考、确认稿中的取舍和结果。原创以获准的设计目标和原型为准，也可附轨迹或检查点。所有模式均会复核提交的 `measurements` 和 `checkpoints`。发现偏差时写 `matches: false`，记录差异，修正后重测，禁止单改结论。

- 退出码 `0` 表示记录齐备，所附数值测量也在给定容差内。工具无法证明已经观看、实际调用、达到还原度或获得批准，这些仍须以可核实的画面、交互、技能应用及用户确认判断。
- `1` 表示缺项或明确不匹配，`2` 表示输入或参数错误。先处理问题，再继续相应阶段。
- 无法联网、无法看到真实运行或缺少适用技能时，在顶层加 `"limitations":["具体限制及影响"]`。检查仍列出缺项，返回 `3` 并标为受限。明确不匹配或缺少 `task`、`business`、`direction` 任一项优先返回 `1`。能补证则先补证，确实无法补齐时只在允许范围内继续，明确标注未验证部分。
