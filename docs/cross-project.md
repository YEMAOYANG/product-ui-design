# 跨项目设计复验 / Cross-project review

[v3.1 交互盲测 · Three playable pairs](https://yemaoyang.github.io/product-ui-design/blind-v31/) · [方法与结果 · Method](benchmark-v31.md)

[v3 三组盲测、实图与交互原型 · Blind prototype comparison](benchmark-v3.md)

[八组模拟任务](../tests/fixtures/art-direction/)用于检验不同产品的设计取舍。每份记录都含一套可行构思和一个换皮反例。其他解法只要符合任务，也可以通过。样例本身不提供实测结果。

These eight simulated briefs exercise design decisions across products. Each file includes one possible direction and a counterexample. Judge alternative designs by the task outcomes. The fixtures contain no results from real devices or users.

| 任务 / Brief | 要核实的结果 / Observable outcome |
| --- | --- |
| [智能体 / Agent](../tests/fixtures/art-direction/agent.json) | 单独重试失败分支，只有一份回执 / Retry one branch and send once |
| [排班 / SaaS](../tests/fixtures/art-direction/saas.json) | 识别一小时冲突，保留下一班次 / Catch the overlap and preserve the next shift |
| [桌面 / Electron](../tests/fixtures/art-direction/electron.json) | 取消预览，键盘处理重名 / Cancel a preview and resolve a collision by keyboard |
| [手机 / Flutter](../tests/fixtures/art-direction/flutter.json) | 转盘更新与中断返回后仍能核对箱签 / Keep bag status through a belt change and interrupted back gesture |
| [品牌 / Brand](../tests/fixtures/art-direction/brand.json) | 等比例辨认织法，带样号预约 / Compare weaves at equal scale and retain the swatch |
| [电商 / Commerce](../tests/fixtures/art-direction/commerce.json) | 同时验证组合尺寸、总价与购物车 / Check fit, total and basket together |
| [数据 / Data](../tests/fixtures/art-direction/data.json) | 区分峰值与缺测 / Distinguish a spike from a missing sample |
| [组件 / Component](../tests/fixtures/art-direction/component.json) | 连续标记后撤销一次 / Undo only the latest of two recording markers |

## 盲评与复测 / Blind comparison

1. **固定输入。** 升级前后分别用全新会话，仅提供 `task`、`surface`、`input`。固定素材、模型、运行端、视口、工具权限和时间预算。使用模拟操作，避免实际发送、购买或更改文件。只做隔离预览。
2. **隐藏版本。** 随机调换顺序，给未参与设计的评审者看同状态的真实截图。先遮住品牌、暂停动效、缩小看轮廓。记录首先看到的对象、推测的操作和辨识依据。恢复原图后，比较改成同类竞品时哪些设计仍可原样使用。无法独立评审时标为自检。
3. **操作原型。** 按 `checks` 顺序给出 `action`，先观察实际结果再对照 `expect`。重放中断、返回或连续输入，开启减少动态效果再试。记录具体差异、截图或时间点，区分模拟器、浏览器与真机。只有截图时，将交互标为未验证。
4. **揭示与修正。** 最后再看 `art_direction` 和 `counterexample`。按任务结果、专属线索和额外摩擦解释各自优势，允许平局。定位错误后重测原路径和相邻状态。保留已生效的共同规范，仅重做妨碍任务或缺少依据的重复套路。

1. **Control inputs.** Use fresh sessions for both versions. Give designers only `task`, `surface` and `input`, with identical assets, model, platform, viewport, tools and time budget. Keep previews isolated and simulate side effects.
2. **Hide provenance.** Randomize the order. Have a fresh reviewer inspect matched screenshots with branding masked, motion paused and the composition reduced to a thumbnail. Record the apparent task, first action and distinctive cues. Restore full size and test whether a competitor could reuse the design unchanged. Label self-review explicitly.
3. **Exercise prototypes.** Give each `action` in order. Record the result before checking `expect`. Replay interruptions, navigation or repeated input and try reduced motion. Keep screenshots or timestamps and name the test environment. Mark interactions unverified when only stills are available.
4. **Reveal and refine.** Read `art_direction` and `counterexample` last. Compare results, identity and friction. Allow ties. Retest failures and an adjacent state after revisions. Preserve justified design-system conventions.

## 重复线索 / Repeated decisions

在仓库根目录使用 Python 3 运行下行命令。实际评估时将示例目录替换为同一轮多个项目的独立设计记录目录，逐项复核工具指出的相似处。文字不同也可能画出相同的布局，最终仍需看图和操作。

Run from the repository root with Python 3. For a real comparison, substitute a directory of design records from the same round. Inspect flagged similarities. Distinct prose can still produce identical layouts, so check the rendered screens and behavior.

```powershell
$records = (Get-ChildItem tests/fixtures/art-direction/*.json | Sort-Object Name).FullName
python -B skills/product-ui-design/scripts/compare_directions.py $records
```

```sh
python3 -B skills/product-ui-design/scripts/compare_directions.py tests/fixtures/art-direction/*.json
```

## 跨页回归 · Cross-screen regression

v2.7.0 的六个浏览器原型测试场景如下。用本机模拟数据，每组取五个观察点。下表可用来复测自己的实现。示例原型和截图不随安装包发布。

These six browser scenarios use simulated data. Capture five moments per flow and compare the actual screens. The private test prototypes and images stay outside the package.

| 场景 · Product | 视觉焦点 · Visual focus | 连续操作 · Replay |
| --- | --- | --- |
| 调度台 · Scheduling | 共用时轴上的重叠带 · Overlap on one scale | 试排、占用阻断、改选后再排下一项、逆序撤回 · Preview, reject a conflict, reassign twice, undo twice |
| 合同审阅 · Review | 证据与批注对齐 · Notes aligned to clauses | 改判、撤销、继续审阅，核对原文与结果 · Reverse a decision, undo it, continue and check the text |
| 字幕编辑 · Captions | 波形和当前字幕 · Waveform and active line | 留空、补正、立刻切句并导出，旧提示不能遮挡 · Correct a blank, advance and export with no stale error |
| 器物比形 · Ceramics | 同尺轮廓与高度线 · Silhouettes at scale | 选超高器物、键盘调整、回到购物袋，焦点不压数值 · Change clearance by keyboard and verify the bag |
| 天体观测 · Astronomy | 轨道环面与尺度对比 · Ring plane and relative size | 旋转至边界、复位、换两个比较对象，核实两者均实际可见 · Reach the limit, reset, switch pairs and check both bodies |
| 影展票务 · Ticketing | 从海报到票根 · Poster to stub | 连座、短拖取消、完整核验后再看票根 · Select seats, cancel a short drag, validate and revisit |

按[跨页指南](../skills/product-ui-design/references/flow-review.md)合并记录并运行 `--stage review --flow`。故意让不同任务的完成画面都使用同一居中浮层，保留不同首屏，确认评审能发现重复。再用共用导航、不同主体的画面检查误报。描述不同也要看图，重复提示只供复核。

Use the [flow guide](../skills/product-ui-design/references/flow-review.md) to extend a record. As a negative control, keep the entry screens distinct and give unrelated tasks the same centered finish. Review it against a shared navigation system with distinct content. Check the images even when wording differs. Overlap warnings are advisory.

## v2.8.0 作品取舍与特效复验 · Selection and effect review

复用上表六条操作链的参考记录和产品原型，分别补充[两件作品的取舍](../skills/product-ui-design/references/selection.md)。复测使用同一版真实画面，区分旧调研与新回放。按同一操作抽查三个不同的动态问题。下表提供可迁移的复验方法。项目示例和浏览器计时不构成统一样式或时长要求。

Reuse the six flows above and separate existing reference notes from newly observed behavior. Compare candidate composition, the weakest visual detail and the effect in context. The checks below describe outcomes and can be applied to other projects.

| 画面 · Surface | 复验重点 · What to verify |
| --- | --- |
| 机位试排 · Resource preview | 连接线延伸到一半时原分配保持不变，连选只留最后候选。The live assignment stays unchanged mid-preview. Rapid changes leave only the last candidate. |
| 同尺比形 · Product comparison | 区分悬停、选中和焦点，在换色途中核对轮廓与读数。Check selection separately from hover during a color change, by pointer and keyboard. |
| 撕券 · Ticket validation | 短拉取消，长拉后印章与副券的交接可读，减少动态时票据状态一致。Short drags cancel. Committed drags change the ticket once, including with reduced motion. |

在仓库根目录单独运行下列离线用例。它们检查选材引用、去重、相关性、检索范围及反例。实际审美仍要看原图并操作。

Run these focused offline tests from the repository root to check references, ranking and boundaries. Review actual images and interactions separately.

```sh
python3 -B -m unittest discover -s tests -p test_selection.py
python3 -B -m unittest discover -s tests -p test_ranking.py
python3 -B -m unittest discover -s tests -p test_creative_sources.py
```
