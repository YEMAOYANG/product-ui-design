# 三组设计盲测 · Blind design comparison

[打开对照画布源码 · Viewer](../demos/blind-v3/index.html) · [下载发行包 · Download](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design.zip)

下载解压后，在桌面浏览器打开 `demos/blind-v3/index.html`。每题都可切换 A、B、C 放大试用，保留操作进度。先选喜欢的方案，再点「揭晓分组」。切题会重置原型。九份页面都是自绘、离线、静音的 HTML 模拟。没有真实调度、播放或文件导出。各题分别轮换分组，以降低位置偏差。

Extract the release and open `demos/blind-v3/index.html` locally. Try each option in a desktop browser, then click 揭晓分组 to reveal the assignments. Switching tasks resets the examples. Each page is a self-contained simulation with no network requests, audio playback or file exports.

## 方法 · Method

三个独立、无共享对话历史的同模型会话分别运行原生 AI、冻结的 [v2.8.0](https://github.com/YEMAOYANG/product-ui-design/tree/fd18272ecf4e26c98baac413c6a547e3e2b96838) 和 v3.0.0 候选版。每组都收到相同的三题、数据、交互顺序、系统字体、技术限制和 15 分钟上限。允许调研，运行时离线，单页不超过 30 KiB。原生组不读技能，两组技能分别用对应版本的规则。每组只生成一次，组内可测试和修正。各组错峰开始。体感速度、缓存和机器负载没有完全控制。

两名未参加制作的 AI 评审只收到匿名标号和任务。第一位看实际画面和动作序列，第二位反向看题并在离线 Chrome 中操作。两人分别按布局主次、精美度、产品辨识度、反馈与动效、可操作性打 1–5 分。5 为出色，3 为够用，1 为妨碍使用。每题取两名评审总分的平均值。评审没有读取分组表。作者知道自己使用的工具。

Three independent sessions used the same model, fixed brief and 15-minute budget for three prototypes each. The baseline used no design skills. The others used v2.8.0 and a v3 release candidate. One AI reviewer inspected anonymized frames. Another used the interfaces in reverse task order. Both scored hierarchy, craft, identity, feedback and operability from 1 to 5. Each value below averages two reviewers. This was a single run per condition with staggered starts, no human panel and no controlled inference-cost measurement.

| 任务 · Task | 画面 · CSS px | 回放 · Replay |
| --- | --- | --- |
| 泊位调度 · Berths | 1360 × 850 | 1 号冲突 → 改选 3 号 → 确认 → 撤销 / Conflict, reassign, confirm, undo |
| 听野 · Nature recordings | 390 × 844 | 模拟播放 → 收藏 → 暂停 → 取消收藏 / Play, save, pause, unsave |
| 导出分轨 · Stem export | 900 × 560 | 三轨处理 → 两秒内完成 → 再导出 / Process three tracks, finish within two seconds, repeat |

两种动态偏好各回放九份原型，共 18 轮。三套都完成指定操作，未见阻断。桌面使用鼠标，手机模拟触控。减动验证确认各步仍能完成，不能据此推断真机性能、完整无障碍支持或跨浏览器效果。可在相应文件中按 `data-act` 定位，依次为 `assign → third → assign → undo`、`play → save → play → save`、`export → export`。每轮从刷新后的初态开始。

All 18 runs completed in desktop Chromium with normal and reduced motion. The phone viewport used simulated touch. Device performance, assistive technology and other browser engines were outside this check.

<details>
<summary>首轮分组、分项与耗时 · Reveal first-round scores and timing</summary>

| 条件 · Condition | 调度 /25 | 听野 /25 | 分轨 /25 | 合计 /75 | 制作、验证与记录 · Elapsed |
| --- | ---: | ---: | ---: | ---: | ---: |
| 原生 · Baseline | 23.5 | 21.5 | 24 | 69 | 13m 13s |
| v2.8.0 | 25 | 24.5 | 20.5 | 70 | 14m 03s |
| v3.0.0 候选版 · Candidate | 21 | 23.5 | 25 | 69.5 | 13m 08s |

| 题目 | 条件 | 评审一 · Frames | 评审二 · Interactive |
| --- | --- | --- | --- |
| [Desk A](../demos/blind-v3/desk-A.html) | v3 | 4 4 4 4 4 | 5 4 4 4 5 |
| [Desk B](../demos/blind-v3/desk-B.html) | v2.8 | 5 5 5 5 5 | 5 5 5 5 5 |
| [Desk C](../demos/blind-v3/desk-C.html) | Baseline | 5 5 5 5 4 | 4 5 5 5 4 |
| [Mobile A](../demos/blind-v3/mobile-A.html) | Baseline | 4 4 4 4 5 | 4 4 4 5 5 |
| [Mobile B](../demos/blind-v3/mobile-B.html) | v3 | 5 5 5 4 4 | 5 5 5 5 4 |
| [Mobile C](../demos/blind-v3/mobile-C.html) | v2.8 | 5 5 5 5 5 | 5 5 5 4 5 |
| [Part A](../demos/blind-v3/part-A.html) | v2.8 | 4 4 4 4 4 | 4 4 4 4 5 |
| [Part B](../demos/blind-v3/part-B.html) | Baseline | 5 5 5 5 4 | 5 5 5 5 4 |
| [Part C](../demos/blind-v3/part-C.html) | v3 | 5 5 5 5 5 | 5 5 5 5 5 |

- **调度台**　v2.8 将三个泊位的限制和主动作靠在一起。v3 候选版的插画比状态变化更抢眼，改选与确认距离远。
- **手机**　v3 的画面与波形呼应，但“继续听”可能误导，取消收藏缺少明文反馈。
- **分轨**　v3 以同一时钟驱动扫描、逐轨百分比、文件完成标记和总进度，两位评审均给满分。
- **局限**　三组在竹林播放器、金属机身等意象上明显趋同。受同一模型、相同素材限制和相近任务影响，本次无法证明长期原创性、统计上的质量等效或稳定提速。时钟来自每组第一次读取任务到完成记录，不包含独立评分或之后的精修。没有可复核的 Token 计数。

The candidate led on export feedback and trailed the previous version on berth conflict handling and mobile controls. The three results converged on similar visual ideas for the player and export controller. The sample does not establish statistical equivalence, sustained originality or a reliable speedup. Timing includes creation, checks and notes, excluding judging and subsequent revisions. Token counts were unavailable.

</details>

## 精修复测 · Separate follow-up

首轮保留原样。根据评审观察，我们在艺术指导中补充了如何跳出第一反应的构图，在验收中增加了对连续操作距离、可预知失败和反向反馈的检查。两个新会话只拿到各自的 v3 初稿和新版指导做局部精修。整合时另将“继续听”改为“更多自然录音”，加上限时的取消收藏反馈。首轮分数和耗时没有计入这些改动。

- [调度台精修稿](../demos/blind-v3/refined-desk.html)将试排与真正提交分开，冲突时提供就近改选入口，撤销给出回执。
- [手机精修稿](../demos/blind-v3/refined-mobile.html)对齐标题与心形、地点与收藏状态，快切时取消旧提示。切入减少动态模式时停止装饰动画。

另请两位未参加首轮的 AI 评审，按新的匿名编号和相反顺序比较两道题的初始画面和状态序列。每题两位评审各给 25 分以内的评价。原生组没有参加本轮，分轨题未重评。另行回放这六份页面的普通、减少动态共 12 轮。

| 两题复评 · Separate reassessment | 调度 · Berths | 听野 · Mobile | 平均分之和 · Sum /50 |
| --- | ---: | ---: | ---: |
| v2.8 原稿 · Original | 23 / 21 | 24 / 24 | 46 |
| v3 首稿 · First pass | 18 / 22 | 22 / 22 | 42 |
| v3 精修稿 · Refined | 23 / 25 | 25 / 25 | 49 |

额外精修投入了时间。第二轮只比较两项弱点，评审看到了同一设计的不同版本，可能识别两者的关系。结果支持这两处修改，不能把复评分数替换到首轮，也没有证明所有项目都能保持同样质量。

The original nine submissions remain unchanged. Two fresh sessions refined the candidate’s weak spots using revised direction and review guidance. Final integration also clarified the track list and added temporary unsave feedback. After reveal, open the extra link for either the scheduler or player. Two new AI reviewers judged anonymized frame sequences for these tasks only. The second review includes additional work and closely related variants. It cannot replace the original results or establish broader superiority.

## 可复查的体量 · Reproducible footprint

| 指标 · Metric | v2.8.0 | v3.0.0 |
| --- | ---: | ---: |
| 默认注册入口 · Default entries | 31 | 1 |
| 主文件字符数 · SKILL.md characters | 5,809 | 2,486 |
| 全局 UI 规则正文 · UI instruction body | 2,004 | 277 |
| 随附专项 · Included guides | 30 | 30 |
| 参考入口 · Destinations | 74 | 74 |

按 UTF-8 解码，主文件统一 LF。全局只统计模板中正文的非换行字符。用下列只读命令可对照同一份资料的完整文本与一节。输出正文从 29,304 字符降到 403 字符只适用于这个章节，不等于整轮推理成本变化。

Character counts use normalized LF for the skill file. Global instructions exclude wrapper comments, heading and newlines. This particular section returns 403 characters from a 29,304-character guide. That measures returned text only.

```sh
python3 -B skills/product-ui-design/scripts/route_skills.py component preview --only interface-design --read --root companions
python3 -B skills/product-ui-design/scripts/route_skills.py component preview --only interface-design --section "One focal point per view" --root companions
```
