# 手机 App 页面与跨端动效

先读路由入口、依赖清单、锁文件和目标平台配置。用实际调用确认 Flutter、原生、React Native、Expo 或 Electron 及其版本，按需读下方对应段落。Flutter 与 RN 手机项目也读「手机页面」。同一个 Vue 项目可能用于浏览器和 Electron，分别检查宿主。参考库采用的框架不决定项目选型。

复用主流程的[调研证据](design-evidence.md)和[审稿范围](design-preview.md)。新产品与整体改版在项目外交付同版高保真稿和可操作原型，确认前不改工程、依赖、权限或规范。仅有浏览器时可模拟手机和桌面操作，明示模拟内容。以下实现建议仅用于独立预览或已获准实施的范围。

## 手机页面

按一件事串起入口、选择、详情、操作、结果与返回。先用真实长度的标题、价格或状态设计首屏。决定首要信息、拇指可达的主动作和退出方式。多条记录对齐可比字段，详情页把条件、证据和动作放在一起。跨页保留选中对象与来源上下文。

- **看页面也看流程。** 做住宿搜索，可对照[携程旅行](https://apps.apple.com/cn/app/id379395415)和 [Airbnb](https://apps.apple.com/us/app/id401626263) 的手机预览，再看 [Airbnb 探索流程](https://mobbin.com/explore/flows/838a896f-fe0c-4d1c-9353-8d88f19266aa)。带着问题看日期和人数在哪修改、筛选选项何时生效、从详情回来能否继续比较。其他任务可查 [UI Notes 美团外卖](https://uinotes.com/app/640372676381805780)、[微信 iOS 位置发送](https://gummble.com/apps/wechat-ios)与[美叶应用库](https://meiye.art/app/library)。选与本次任务相符的产品，记录地区、版本和实际可见范围。商店宣传图不能证明回退行为，连续页面截图也不能证明动画时长。需登录或素材太旧时改查公开演示或获准使用的录屏。
- **用状态检验层次。** 例如列表筛选先保留旧结果并标明更新中。空结果可撤销条件，失败重试保留输入。区分加载失败、无数据、无权限和未提交。对照项目真实接口决定哪些操作可用。原型用模拟数据说明边界，避免真实支付、提交或授权。
- **给手势留空间。** 核对顶部安全区、底部系统栏、软键盘、侧滑返回和横向列表的竞争。拖动之外提供可见操作。检查小屏、大字、深色、横屏或分屏下的换行、焦点、触控范围和滚动可达性。大屏可将列表与详情并排，切回窄屏仍能回到原条目。

## iOS 与 Android

- **iOS**　尊重已有导航栈、弹层和系统返回手势。参考 Apple [列表与详情的缩放转场](https://developer.apple.com/videos/play/wwdc2024/10145/)，用稳定对象标识连接选中项和目标视图。检查交互式返回到一半又取消、列表重排、源项移除时的落点。系统版本或减少动态设置不适合缩放时，保留定位与文字反馈。
- **Android**　结合项目版本核对[预测性返回](https://developer.android.com/develop/ui/compose/system/predictive-back)。预览下一层时可跟随进度，取消恢复当前层，确认后只出栈一次。测试系统返回键、边缘手势、键盘和底部面板依次关闭时的目标。参考[自适应列表详情](https://developer.android.com/develop/ui/compose/layouts/adaptive/list-detail)，核对窗口缩放和折叠状态变化时的选中项。

## Flutter

- 先看现有 Navigator、Router 或项目路由包。整页转场参考 [PageRouteBuilder](https://docs.flutter.dev/cookbook/animation/page-route-animation)，检查进入、退出与前页的联动。共享对象用 [Hero](https://api.flutter.dev/flutter/widgets/Hero-class.html) 时，往返页面以同一稳定 tag 配对，同一路由内保持唯一，目标页动画首帧就要有对应对象。图片延迟加载时预留同尺寸占位。按系统检查手势返回，适用时通过 [PopScope](https://docs.flutter.dev/release/breaking-changes/android-predictive-back) 提前表达能否退出。
- 状态变化可用隐式动画。需要跟手、反向或错峰时参考 [AnimationController](https://docs.flutter.dev/ui/animations/tutorial)，按实际进度和释放速度接续，正确绑定 vsync、释放控制器。结合 [SafeArea 与 MediaQuery](https://docs.flutter.dev/ui/adaptive-responsive/safearea-mediaquery) 避免双重留白。
- 自绘优先缩小重绘区域。涉及材质时核对 [Fragment Shader](https://docs.flutter.dev/ui/design/graphics/fragment-shaders) 资源声明、编译目标、坐标系、采样尺寸及每帧参数，准备静态渐变等替代。用[真机 profile 模式](https://docs.flutter.dev/perf/ui-performance) 分看 UI 与光栅耗时，区分初次加载与持续拖动。

## React Native 与 Expo

沿用已有 [Expo Router Stack](https://docs.expo.dev/router/advanced/stack/) 或原生导航配置。核对[安全区](https://docs.expo.dev/develop/user-interface/safe-areas/)、标题栏和键盘由哪一层处理。按现有 [Animated](https://reactnative.dev/docs/animations) 或手势库连接拖动进度、松手速度和落点。验证快速切屏、手势取消、重复点击、应用退后台后恢复。Android 的 [BackHandler](https://reactnative.dev/docs/backhandler) 与原生弹窗关闭分开检查，离开页面清理监听。Expo 预览环境缺少原生能力时，标注尚需目标构建验证的部分。

## Electron

分清页面内容和原生窗口。侧栏、标签、面板和列表在渲染进程中做交互与动效。窗口最小化、最大化、全屏、系统菜单与多屏位置由[主进程及 BrowserWindow](https://www.electronjs.org/docs/latest/api/browser-window)处理，沿用受限的 [preload 和 IPC 接口](https://www.electronjs.org/docs/latest/tutorial/ipc)。用真实窗口事件同步状态，避免每帧跨进程通信或为动效开放额外权限。

自绘标题栏检查[拖动区域](https://www.electronjs.org/docs/latest/tutorial/custom-window-interactions)，将可点击控件排除在 `app-region: drag` 之外。分别试窗口缩放、跨屏像素比变化、失焦恢复、键盘切换和离线启动。检查渲染进程是否在隐藏时暂停昂贵特效、恢复时回到正确状态。浏览器预览只能验证页面部分。

## 对照验收

按同一数据、视口、输入与时间点[对照轨迹](motion-comparison.md)。例如进入详情，手势返回一半后取消，再完成返回，马上选择另一条。核对中段遮挡、回弹或减速、焦点与滚动位置、旧请求是否覆盖新选择。减少动态时重复同一任务。说明所测设备、系统、构建模式、刷新率和未测项。无真机或真实桌面宿主时，不推断触感、耗电、实际帧率和原生窗口行为。
