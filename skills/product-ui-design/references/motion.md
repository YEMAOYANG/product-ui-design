# 高级视觉特效与交互动效

完整新建或改版主动编排三层体验。围绕产品特征设计一处有视觉冲击力的主效果，用转场连接同一对象的前后状态，给按压、聚焦、选择、提交等高频操作即时反馈。各层共享节奏与材质。局部调整优先沿用项目习惯。用户明确限制动画时遵守要求。

## 选择表现与技术

- 简单反馈优先用现有组件与原生动画。弹层从触发位置展开，连续查看同组提示可减少重复等待。高频命令不要等待入场结束。需要动效实现可用 `animate`，曲线和中断判断可参考 [Emil](https://aiforui.dev/agents-with-taste) 的方法。
- Web 与 Electron 动效优先参考 [Transitions.dev](https://transitions.dev/) 的可用转场。按需要选共享元素、路径绘制、弹簧、错峰或时间线。滚动叙事保持正常滚动和键盘导航。用 [Emil 的动效评审](https://github.com/emilkowalski/skills/tree/main/skills/improve-animations) 思路核查反向、重复和退出，评审时只读。
- 主视觉可用 SVG、Canvas、WebGL、Shader、粒子或真实三维材质表达结构与空间。按目标平台和表现收益选择，不为使用某个库而改变技术栈。避免让每个区域同时循环。画面离屏或窗口隐藏时暂停昂贵效果，卸载时释放资源。低性能或渲染能力不足时保留轻量替代画面。
- [交互原型](design-preview.md)使用可重置的隔离模拟状态，明确模拟范围。正式实现的运行、生成、进度和错误反馈绑定真实状态。避免用动画结束或演示计时器决定业务成功。动效参数明确到来源或具体数值，并根据目标设备实测调整。

## 移动端和跨平台参考

需要移动端案例或用户指定 Stringers 动效时读取 [Motion 索引](https://stringers.io/motion/index.tsv)，按当前表头筛选。可用 [JSON 目录](https://stringers.io/motion/catalog.json) 的 `items` 或[在线目录](https://stringers.io/motion/)补查。以条目实际提供的预览和平台为准。

- 以 `category` 匹配控件或场景，以 `gesture` 匹配点击、拖动、长按等输入。常用控件优先看 `essential`，品牌展示或特殊反馈可看 `signature`。例如弹窗查 `menus_sheets`，按钮查 `action_buttons`。
- 用 `interactive` 判断是否可试玩。选中条目的预览地址为 `https://stringers.io/motion/?m=<slug>`。比较方案时可给出预览链接，注明哪些细节已实际观察。
- 需要研究曲线、手势阈值或中断处理时，核对 `stacks`，只读选中条目的 `swiftui_code` 或 `expo_code`。JSON 对应 `swiftui.code` 或 `expo.code`。站内根相对路径基于 `https://stringers.io` 解析。

## 迁移与验证

把参考拆成触发条件、起止状态、变化属性、时长与缓动或弹簧参数、打断与恢复、减少动态效果时的替代反馈。优先复用项目已有参数。Web 和桌面端使用现有组件和渲染能力，保留键盘与指针操作。正式实施时去掉样例的演示循环、模拟数据和无关依赖。

例如参考 [可反向过渡的弹窗](https://stringers.io/motion/?m=blur-scale-modal-dialog) 时，可以只采用从当前进度折返的行为。打开时让焦点进入弹窗，关闭后恢复到合理位置。关闭中立即重开时，上一轮回调不能移除新弹窗或抢走焦点。

按影响验证快速重复触发、反向操作、取消与失败。开启系统减少动态效果设置（Web 可用 `prefers-reduced-motion`）时减少位移、缩放和循环，保留文字、状态及焦点反馈。以目标设备实测判断流畅度，不把演示帧率当成项目结论。
