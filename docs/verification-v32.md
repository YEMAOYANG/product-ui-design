# v3.2.0 实测与边界 · Verification

## 同题复测 · One brief, two rounds

两轮各交给两个隔离的设计会话。每次使用同一份中文需求、同一视口、相同交互要求。执行者看不到其他稿件，未指定构图、动效或配色。每轮使用当时的技能文本。此处记录过程和判断，测试稿保留在本地。

> 设计一个给独立创作者用的中文 Web 专注计时器。桌面视口 1280×800，任务为“校对《潮汐》第二章”，可选 15、25、45 分钟，默认 25 分钟。可开始、暂停、继续、重置。要有辨识度，界面精美，操作时有标志性动效。请仅交互预览，不写正式项目。

第一轮交互可用，视觉未通过。两个稿件都选了米白纸纹、橙红扇形物件、衬线读数和左右分栏。一个展开纸褶，另一个翻书。左右互换掩盖了结构雷同。对照后把“可替换的任务内容”和“产品长期成立的特征”分开，在画插图前先用内容和操作试排，镜像与换道具归入同一方向。

We ran the same Chinese focus timer brief twice per round in separate sessions. The agents received no art direction beyond the brief and could not see each other’s work. The first pair functioned correctly but both put orange paper forms beside a serif countdown on off-white stock. We revised the guidance to separate temporary content from product identity and check the layout without illustrations. Local prototypes stayed outside the repository.

第二轮改用同题、隔离会话重新生成。第一份把读数做成翻点阵列，状态与操作集中在表盘上。另一份让时长按钮落在横向折尺的对应刻度上。构图、操作位置和运动方式有了区别。两稿仍偏爱暖中性色和橙色，折尺的材质和名字也与第一轮其中一稿相近。因此补充了配色复查，要求遇到可见旧稿时复核背景、强调色与表面处理是否有延续理由。

四份本地原型在桌面 Chrome 断网环境使用同一套操作复验，覆盖时长切换、开始、暂停读数保持、继续、重置与减少动态下快速操作。不同会话可能选择不同来源。这是一次小样本设计检查，不能据此承诺每次生成都独特。没有跨项目自动记录偏好或检索私有设计历史。

In the second pair, a flip-dot display and a graduated folding scale organized the same task differently. Both kept warm neutrals and orange, and the scale echoed a previous name and material. This prompted an additional color and material check when earlier work is available. We exercised all four local prototypes offline in desktop Chrome, including duration choices, start, pause, resume, reset and rapid input with reduced motion. The sample is small and individual sessions could choose different references.

## 来源与观察 · Sources and observation

- 搜索“专注计时器 暂停”和“focus timer pause”，再用各地常见叫法和具体产品补查。实操中，[番茄人生](https://www.tomatolist.com/timer.html) 把常用时长放在进度条下方，[Pomolite](https://www.pomolite.com/) 启动后刻度环亮起，播放键原位切为暂停。这些是选时与反馈的参考。单独去看一张图片，无法判断点击后的效果。
- 在 Chrome 回放 [Inspira UI](https://inspira-ui.com/docs/en/components/backgrounds/ripple) 并点击 [Aceternity UI](https://ui.aceternity.com/components/background-ripple-effect) 演示中的方格。前者持续围绕固定中心起伏，后者从输入位置向外传播。前者适合强调一个持续状态，后者适合标明作用点。
- 本轮公开索引抽查返回 MotionSites 970、Jiro 2,201、NameThatUI 136、Uiverse 1,364、Inspira UI 155、Anime.js 329 条元数据。Uiverse 只查标签。检索结果随站点改变，所有候选保留 `observed: false`，不代表观看或授权。
- 复查上一版的波纹查询，三个库共 598 条目录记录，原先前 12 条全来自 Aceternity。调整后 12 条覆盖三个库，前九条为不同作品。React Bits 与 Vue Bits 按一个上游计算。先看相关性，再比较独立来源。不要用无关项凑数。

We inspected live timers and compared a looping ripple with a click-driven grid. The six new public indexes yielded 5,155 metadata entries in this run. The same ripple query went from one library in all twelve positions to three libraries across two upstreams. Catalog hits remain unobserved. Counts vary with the public sites.

## 复查方法 · Reproduction

从仓库根目录运行。Windows 可用 `python`。The first command proposes host searches. Only the next two commands read public catalogs. The last command runs local tests.

```sh
python3 -B skills/product-ui-design/scripts/research_design.py "专注计时器 暂停 focus timer pause" --quick
python3 -B skills/product-ui-design/scripts/research_design.py "ripple waves background animation" --site react-bits --site vue-bits --site aceternity --limit 12 --online
python3 -B skills/product-ui-design/scripts/research_design.py "涟漪背景" --target vue --site inspira-ui --site animejs --site namethatui --site uiverse --site jiro --site motionsites --online
python3 -B -m unittest discover -s tests -v
```

同尺寸截图可用 [compare_composition.py](../skills/product-ui-design/scripts/compare_composition.py) 比较。第一轮初始屏的鲜艳区域分布重叠从 31.78% 变为镜像后的 79.45%。算法只对比 6×6 网格中各格的相对信号量。人工复核版式、信息层级和实际反馈才能判断撞版。

Optional screenshot diagnostics compare 6×6 distributions. Mirroring the second grid raised the first pair’s color placement overlap from 31.78% to 79.45%. A tint or texture can dominate. These observations cannot establish a general improvement rate or guarantee unique designs.
