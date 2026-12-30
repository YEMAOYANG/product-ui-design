# 三组交互盲测 · Three blind comparisons

**[打开匿名看板 · Try both designs](https://yemaoyang.github.io/product-ui-design/blind-v31/)**

可以先看画面，再亲手试一遍。点 A 或 B 放大，切换视图保留操作。选择更喜欢的一版或平局，点「揭晓本题」查看来源。页面不收集投票，刷新即清空。也可解压[完整发行包](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design.zip)，双击 [pages/blind-v31/index.html](../pages/blind-v31/index.html)。仅下载入口文件无法加载原型。

Compare at the same scale, switch between A and B, or choose a tie. Reveal one pair at a time. Choices stay in the page until you refresh. To play offline, extract the entire ZIP and open `pages/blind-v31/index.html`. The prototypes use Chinese copy.

| 任务 · Brief | 画面 · Viewport | 试试看 · Try it |
| --- | --- | --- |
| 折光 · Eyewear | 1440 × 900 | 岩银换成琥珀，加入试戴再撤销。Compare the frames in two finishes, save one and undo. |
| 片场 · Film review | 1440 × 900 | 筛选待审，选 S04，看导演备注，通过、撤销、回到全部。Filter pending shots, review S04, approve it, undo and clear the filter. |
| 纸间 · Time capsule | 880 × 600 | 按一半松开，再按满 1.4 秒，完成后再来。Release early, then hold for 1.4 seconds and start again. |

这些为本地模拟，不下单、不修改项目、不发送信件。镜架、镜头与动态画面都由代码绘制。推荐桌面浏览器，手机上可切换单版和原尺寸查看。

All interactions are simulated. No orders, edits to real projects or messages are sent. Artwork and motion are drawn in code. Desktop viewing is recommended. The viewer scales the desktop prototypes and offers a scrollable full-size mode on narrow screens.

## 设计条件 · Conditions

同一个模型在三个不共享上下文的会话中独立答题。原生组不读技能，两个技能组分别读取当时的[主技能](../skills/product-ui-design/SKILL.md)与[全局设计段](../examples/AGENTS.ui.md)，按需选读专项。各组均可查公开资料，使用相同的模拟内容、交互顺序、系统字体、自绘素材、单文件 HTML、离线运行和每组三题合计 15 分钟的时间上限。错峰开始，每个条件只做一次，组内可自测。没有规定配色、构图或动画形式。

Three fresh sessions of the same model received the same briefs and a 15-minute limit per set. One used the model alone. Two used successive versions of the skill and its managed UI instructions. All could research public material, check their own work and use system fonts with self-contained HTML and original artwork. No palette, composition or motion style was assigned. Starts were staggered. There was one run per condition.

[首轮对照 · First attempt](https://yemaoyang.github.io/product-ui-design/blind-v31/?round=1) 保留原生版和技能初稿。首轮的两版信件都变成了雪夜里的纸飞机。我们将脑中最先浮现的整套画面与动作设为创作反例，改从具体操作和跨领域材料寻找构图。随后由全新会话用相同题面重新做完三题，未向作者提供旧稿、评审或特定设计方向。默认看板展示这次重做的全部结果，与冻结的原生组逐题比较。两轮共九份作品，没有逐题择优。切换轮次后左右编号可能不同。建议先看默认看板，再回顾首轮。

The first pair of letter designs both folded into paper planes in a snowy night scene. We revised the direction guidance and ran all three briefs again in a new session without sharing previous designs, reviews or styling suggestions. The main viewer pairs all three new results with the original frozen baseline. The first round remains available. Nine designs appear across the two rounds. Labels may change between rounds. Reusing the baseline makes this a development comparison. A held-out evaluation would require fresh briefs.

各轮在看到该轮评审意见之前确定每题左右顺序，三题中两组均会出现在两侧。作者知道自己使用的工具。看板在揭晓前隐藏条件，查看源码可以找到映射。关注想留下的布局、色彩和动作，也指出仍然相似的地方。偏好与验收分开，不把功能通过换算为审美分数。

Left and right assignments were chosen before review, with each condition appearing on both sides across the three pairs. Authors knew their tools. The viewer hides the labels until reveal, though the mapping is in the source. Functional checks and aesthetic preferences are separate.

原生组未调研，初稿组查阅公开说明，部分参考图加载失败，未确认外部动效实播。原生组和定稿组均收到审片首载计时反馈，在时限内调整了画布读取配置。定稿组查阅镜架细节、审片界面、盐田摄影、隧道书和缆车结构。外部长按示例只看到静帧，动作在本地原创并实播检查。各组开始时间与机器负载不同。此次仅用自绘素材和模拟数据，不验证真实视频帧、服务端状态或订单。

The baseline used no external research. The first skill session consulted public descriptions but could not load some images or verify external motion playback. Both baseline and final authors received loading time feedback and adjusted canvas readback options during their allotted time. The revised author consulted eyewear, film review screens, salt pan photography, tunnel books and cable car structures. The external hold example was static. The interaction was originally implemented and checked in local playback. Start times and machine load varied.

## 复测 · Verification

在 Windows 无头 Chrome 通过本地文件离线回放。两轮各有六份页面，每份分别测试鼠标、键盘激活配合减少动态、模拟触控。定稿轮两份投递组件额外测试模拟触控加减少动态。共 38 次流程回放，含重复验证冻结的原生组。各页指定操作均完成，目标尺寸未见页面级溢出。投递还测试中途松手、模拟失焦、完成后抬手不应误触重试。修复了触摸结束时合成点击引起的意外重置，复跑正常与减动模式。

两轮看板在 1480 和 390 CSS 像素宽度下分别测试并排与单看、原尺寸、点击或触屏操作、投票与平局、重试保留选择、答案揭晓与收起、跨题和跨轮切换、刷新清空。小屏看板缩放固定尺寸原型，无法代表原生手机界面。未验真机、读屏器、所有键盘导航路径、系统切换应用或其他浏览器。

The offline Windows Chrome replay covered mouse, keyboard activation with reduced motion and simulated touch on all six pages in each round. Two additional touch runs with reduced motion covered the final letter pair. All 38 runs, including the repeated baseline, completed the specified paths. Release during a hold, simulated blur and an unwanted retry on touch release were checked. Both viewers were exercised at 1480 and 390 CSS pixels, including focus views, voting, ties, reveal, retry and reset. No physical device, screen reader, full keyboard traversal or cross-browser claims.

主入口按 LF 计 2,430 字符，v3.0 为 2,486 字符。全局 UI 正文从 277 变为 317 个非换行字符。没有额外的日常打分或提交物。原生组、技能初稿组和定稿组记录的用时分别约 14 分 04 秒、14 分 43 秒和 14 分 31 秒，包括各自调研、制作、自测和记录，不含之后的统一回放与评审。各组在时限内可修复本组问题。

Recorded authoring times were approximately 14m04s (baseline), 14m43s (first draft) and 14m31s (revised). Times include each author's research, implementation, local checks and notes. They exclude subsequent shared replay and judging. The skill entry shrank from 2,486 to 2,430 characters with LF endings. The managed UI body grew from 277 to 317 characters excluding line breaks.

### 从图片里能检查什么 · What the screenshots show

可选的 [compare_composition.py](../skills/product-ui-design/scripts/compare_composition.py) 只读本地图片。打开同尺寸的单版初始画面，各截一张图。已有 Pillow 时可从仓库根目录执行以下命令。

```sh
python3 -B skills/product-ui-design/scripts/compare_composition.py left.png right.png
```

例如审片首屏，两版最常见的色彩都落在 `#181818` 这一分箱内。一版镜头列表靠左，一版横排在底部，明暗边缘分布确有变化。具体色块占比随画面和字体变化。初轮信件两版的边缘分布重叠约 89%，真正说明构思重复的是回放中都出现了飞向雪夜的纸飞机。工具不识别物体，也不能按数字判定是否原创。

With Pillow installed, compare two opaque captures of the same viewport and state. The script groups RGB values into bins and measures where luminance edges fall on a 6 × 6 grid. In the review tool, dark neutrals remained dominant even though the shot list changed position. For the first letter pair, edge distributions overlapped by about 89%. Replaying the two paper-plane animations revealed the shared concept. The measurement cannot determine originality or rank the designs.

<details>
<summary>揭晓后查看评审意见 · Open after making your choices</summary>

每轮由两名未参与创作的 AI 评审独立判断，允许平局。第一位按品牌、工具、动效顺序查看普通模式的匿名帧序列，第二位以相反顺序操作匿名页面。每轮使用新的评审会话。评审知道任务，未提供分组与其他人意见。评审的偏好也不代表用户选择。

Two independent AI reviewers per round could pick either version or a tie. One saw anonymous frame sequences in brief order. The other used the interfaces in reverse order. Reviewers received no author key or earlier judgments. These are qualitative AI opinions.

| 轮次 · Round | 评审 · Reviewer | 折光 · Frames | 片场 · Review | 纸间 · Letter |
| --- | --- | --- | --- | --- |
| 首轮 · Initial | 画面 · Stills | B | A | B |
| 首轮 · Initial | 操作 · Interactive | B | A | A |
| 定稿 · Revised | 画面 · Stills | A | B | B |
| 定稿 · Revised | 操作 · Interactive | A | A | B |

**首轮**　两名评审均偏好满幅构图与底部规格栏，以及能定位导演备注的时间线。信件上，一位更喜欢邮戳和机翼上的航空信封条纹，另一位偏好可读的进度与纸质回执。两位都指出此题创意雷同。原生和初稿在「折光」均用水色与金属，「片场」都采用暗色列表配预览。

Both initial reviewers liked the full-bleed product composition and the review timeline. They disagreed on the letter, citing stamp and wing detail versus progress and receipt. Both called out how similar the concepts were.

**定稿**　两位评审都偏好光谱穿过镜框的构图与保持不动的背景，实际操作时按钮原位变成撤销也方便。镜片会跟着变暖，颜色到底代表镜框还是整副眼镜仍需说明。审片选择分歧最大。一位更喜欢横向镜头带和明确的移出回执，另一位更看重列表纵向核对与参考帧时间码。两版深灰与荧光绿仍相近。投递时两位都选择了缆车，提到随按压点灯、昼夜转换和邮戳回执。终点的抵达感仍可加强。

Both reviewers preferred the fixed backdrop for frame comparison and the cable car with changing light and a postmark. They split on film review. The horizontal strip and explicit removal message appealed to one, while the other favored vertical scanning and timecoded notes. The dark and lime palettes remained close. The lens tint and the arrival of the cable car still need clearer interpretation.

**分组**　首轮技能初稿为折光 B、片场 A、纸间 A。定稿技能版为折光 A、片场 B、纸间 B。其余为同一份原生作品。评审票只能说明这批作品的具体取舍。

**Key** · Initial skill versions in task order were B, A, A. Revised versions were A, B, B. Each alternative is the unchanged baseline for that task.

</details>

## 如何解读 · Limitations

这是一次小样本演示。题材、命名和绘制条件可能引导两组产生相似的第一反应。不同内容下需要重新检验。没有真人偏好统计、训练效果、可靠的速度或推理成本对比。看板投票不会写入本机技能、个人偏好或项目文件。

This small demonstration cannot establish a consistent improvement in originality, a human preference rate, cost or speed. Names, briefs and drawing constraints can lead to similar choices. Votes never change your skill, preferences or projects.

[上一轮 v3.0 的九个原型 · Previous nine prototypes](benchmark-v3.md)
