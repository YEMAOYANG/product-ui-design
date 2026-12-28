# Stringers 设计参考

按具体缺口查询，例如列表难以横向比较、主操作被淹没、明暗主题层级不一致。点名品牌或风格时直达对应条目。创意任务包括局部美化和单件特效，先做[国内外同类产品调研](design-research.md)，主动查[动作目录](motion-discovery.md)和[技能索引](stringers-skills.md)。核实来源与适用性，向用户展示关键观察和采用理由。可跨行业借鉴同一问题的解法，避免套用示例的业务、色调或动作。

## 品牌语言

从 [品牌索引](https://github.com/komako-workshop/stringers/blob/main/design-md/README.md) 按名称找到实际链接。可在 GitHub 读取 `komako-workshop/stringers` 的 `design-md/<slug>/DESIGN.md`，或用下列地址读取原文。

```text
https://raw.githubusercontent.com/komako-workshop/stringers/main/design-md/<slug>/DESIGN.md
```

这些文件是第三方研究。区分通用原则与示例产品的规则。例如借鉴 Linear 弱化重复信息的做法，可把重复单位移入表头。用户需要比较多个指标时，应保留并列数据的可比性。

## 原创界面风格

从 [风格索引](https://stringers.io/styles/index.tsv) 读取表头，按以下线索筛选。索引不可用时可查[风格目录](https://stringers.io/styles/)中的条目和规范链接。

- 先匹配内容结构 `skeleton`。例如多指标工作台可看 `data-console`，阅读列表可看 `editorial-list`，素材浏览可看 `visual-grid`。同一行业可能有不同的核心任务。
- 用 `variants` 核对明暗主题覆盖，`mode` 只表示默认模式。再按 `mood`、`material`、`typeface`、`accent` 和 `reskin_fits` 判断适配度。
- 只取选中 `slug` 的规范。需要比较比例、密度或视觉重心时再看四屏参考图。

```text
https://stringers.io/styles/cards/<slug>.md
https://stringers.io/styles/refs/<slug>.jpg
```

## 落到项目

索引用于初筛。选中后核对规范正文中的目标平台、明暗模式和计量单位。索引与正文冲突时以具体规范为准，缺少的主题需另行适配，不能声称参考已覆盖。

选一个能贯穿主任务的方向，其他来源仅补足具体缺口。明确采用的关系、对应的项目组件或主题变量，以及哪些示例限制不适用。移动端规范中的尺寸可能以 iOS 点为单位。迁移到 Web 或桌面时，按真实窗口、信息密度、指针和键盘操作调整，不照搬底栏、手势或字体。

用典型页面和结构不同的相邻页面检验同一规则，例如从列表进入详情再返回，观察长文本、状态和主操作是否仍容易辨认。只将有复用价值且已采用的决定写入适用的项目规范。
