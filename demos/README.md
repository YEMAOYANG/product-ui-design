[v3.1 交互盲测 · Three playable pairs](https://yemaoyang.github.io/product-ui-design/blind-v31/) · [方法与结果 · Method](../docs/benchmark-v31.md)

[三组原型盲测 · Nine interactive prototypes](../docs/benchmark-v3.md) · [离线对比画布 · Offline viewer](blind-v3/index.html)

# 林间 · Linjian

![悬停切换白鹭与蕨叶，从手记进入地点再返回。Hover to switch illustrations, open a field site and return to the notes.](linjian/preview.gif)

下载 [index.html](linjian/index.html) 并用浏览器打开。文件内置原型和高保真稿，无需联网或启动服务。选「手机」，把窗口拉宽到 780 像素以上，即可并排比较 V1 和 V2。V2 缩短了插画区域，让手记更靠上。窄窗口或「桌面」模式可切换版本。

试着悬停或用 Tab 聚焦「雨后蕨叶初展」，看看白鹭怎样切换为蕨叶。点击标题或按 Enter 进入「南坡」，再选「北塘」回到「清晨的白鹭」。并排时，两版会同步跳转。「高保真稿」可查看同一场景的静态截图。

Download [index.html](linjian/index.html) and open it locally in a browser. The prototypes and reference screens work offline. Select **手机** (phone) at a window width of 780 px or more to compare both versions. V2 uses a shorter illustration to bring the notes higher. On smaller screens or in **桌面** (desktop) mode, switch between V1 and V2.

Hover over the second note or focus it with Tab to reveal the fern. Click its title or press Enter to open the hillside. Choose the first site to return to the egret entry. Both versions navigate together in the side-by-side view. Select **高保真稿** to inspect the corresponding stills.

## 岛上映画 · Screening schedule

| 参考稿 · Approved | 修改前 · Before | 修改后 · After |
| --- | --- | --- |
| ![Approved](fidelity/approved.png) | ![Before](fidelity/before.png) | ![After](fidelity/after.png) |

三张图均为「全部」场次，视口 390 × 844，设备像素比为 1。注意片名和分隔线的起点，左右边距从 42 px 恢复为 20 px。用装有 Pillow 的 Python 3 在仓库根目录分别执行下面两条只读命令。

All three captures show the unfiltered schedule at 390 × 844 and DPR 1. Compare the start of each divider as the side margins change from 42 px to 20 px. Run these read-only commands separately from the repository root with Python 3 and Pillow.

```sh
python skills/product-ui-design/scripts/compare_screens.py demos/fidelity/approved.png demos/fidelity/before.png
python skills/product-ui-design/scripts/compare_screens.py demos/fidelity/approved.png demos/fidelity/after.png
```

在默认零容差下，第一条应报告 29,860 个差异像素并返回 1，第二条应报告 0 个并返回 0。可核对[结果记录](fidelity/evidence.json)。该结论只适用于这组静态截图。其他视口、交互和动效需单独验证。

At the default zero tolerance, expect 29,860 different pixels (exit 1) and then 0 (exit 0). See the [recorded results](fidelity/evidence.json). These findings apply only to these stills. Check other viewports, interactions and motion separately.
