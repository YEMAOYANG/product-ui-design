# 设计前和复验时如何查漏

创意设计、局部美化、单组件特效都要在**定方向及制作预览之前**核对调研。普通修补不走此流程。用户指定照稿实现时直接对稿，尊重禁联网、只读和仅提供方案的限制。

1. 写清用户要完成的任务和业务判断。记录实际看过的国内和海外产品，写出影响构图的细节和取舍。文案和搜索摘要只能支持业务判断。两个语言版本的同一产品只算一个。
2. 根据操作找至少三个不同的动效候选，说明各自适用或放弃的理由。至少实际操作一个演示，或观看视频或连续帧。先观察轨迹，再看代码或静态图补充参数。记录关键动作、前后遮挡、节奏与回弹、如何中断或返回。视频未展示的行为要明确标注，并在原型验证。
3. 按[协同分工](design-orchestration.md)实际读并应用相关设计与动效专项，写清每个技能改变了哪项决定。路径列表只帮助定位。脚本会读取本机 `SKILL.md` 的名称并核对角色。`skills` 只填本套件能核对的设计与动效专项。其他外部参考另行记录，不自动安装。
4. 先比较可行方向，暂拟一个与业务匹配的选项。用 `design` 检查证据后再确定方向。向用户简述最有用的视觉和动态来源、取舍和已用技能。无需为这一步增加审批。原有[先审稿再开发](design-preview.md)的要求仍然有效。

## 只读检查

从本技能目录运行。可省略文件名或传 `-`，从标准输入读取 UTF-8 JSON。相对路径以清单所在目录为准，标准输入时以工作目录为准。Windows 可把 `python3` 换成 `py -3`，路径可用正斜杠。命令行文件名含空格时加双引号。清单仅保留在当前会话或独立预览目录，不写进业务项目。脚本只读本地文件，不请求网页。没有 Python 时按同一清单逐项人工检查，说明限制。

**禁联网**时只整理已有本地材料和附件。**明确只要静态设计**时，单独核对构图、关键状态、内容与可达性，省略不适用的动效字段和动态复验。在 `limitations` 写清限制与适用范围，工具仍会列出未检查项并返回受限。交付时区分哪些静态目标已核实、哪些动态表现未涉及。减少动态模式属于实际交互的一种状态，仍应检查它能否传达结果。

```sh
python3 -B scripts/check_design_evidence.py --stage design /path/to/brief.json
python3 -B scripts/check_design_evidence.py --stage review /path/to/brief.json
```

下例是格式演示，`.example` 地址与观察均为虚构，技能路径按仓库根目录示意。实际使用须替换为真实证据。`source` 用公开页面地址、本地文件或 `attachment:附件标识`。`visual.kind` 支持 `page`、`screenshot`、`demo`、`video`。`seen.kind` 和 `review.kind` 支持 `interactive`、`video`、`frames`。

```json
{
  "task": "收起导航以便阅读正文，随时返回当前章节",
  "business": "收折只改变可用空间，当前章节和正文阅读位置应保留",
  "visual": [
    {"region":"cn","product":"甲","source":"https://cn.example/a","kind":"page","layout":"图标列与章节名分开对齐","take":"保留图标列作为定位点"},
    {"region":"global","product":"乙","source":"https://global.example/b","kind":"screenshot","layout":"当前章节左侧有垂直标记","take":"窄栏仍保留标记，避免仅用颜色区分"}
  ],
  "direction": "用可收折的图标栏保留定位线索，把阅读空间让给正文",
  "motion": [
    {"source":"https://effects.example/collapse","fit":"收折时能追踪当前章节",
     "seen":{"kind":"interactive","start":"章节名与图标并排","middle":"文字淡出，栏宽缩小","end":"只留图标和当前章节标记","layers":"标签裁切在栏内，正文不被盖住","timing":"文字先退，宽度减速收窄","interrupt":"再次点击从当前宽度反向展开"}},
    {"source":"https://effects.example/overlay","fit":"滑出浮层会遮住正文，桌面端舍弃"},
    {"source":"https://effects.example/dissolve","fit":"交叉淡化可减少大幅位移"}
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

## 对照复验

`design` 阶段省略 `review`。有预览或正式实现后再按真实条件填 `review`。观察了多个候选时，`review.reference` 填作为主要对照的 `source`。按[还原度检查](visual-fidelity.md)对齐触发动作、时间点和视口，实际重播、快速连续操作、中断返回并检查减少动态模式。对比原参考、确认稿中的取舍和结果。即使首尾画面一致，过渡时也可能遮挡内容。发现偏差时写 `matches: false`，记录差异，修正后重测，禁止单改结论。

- 退出码 `0` 表示记录齐备。工具无法证明已经观看、实际调用、达到还原度或获得批准，这些仍须以可核实的画面、交互、技能应用及用户确认判断。
- `1` 表示缺项或明确不匹配，`2` 表示输入或参数错误。先处理问题，再继续相应阶段。
- 无法联网、无法看到真实运行或缺少适用技能时，在顶层加 `"limitations":["具体限制及影响"]`。检查仍列出缺项，返回 `3` 并标为受限，明确不匹配优先返回 `1`。能补证则先补证，确实无法补齐时只在允许范围内继续，明确标注未验证部分。
