# 跨项目设计复验 / Cross-project review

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
