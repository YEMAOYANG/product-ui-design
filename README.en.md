# Product UI Design

[简体中文](README.md) · **English** · [v3.3.2](https://github.com/YEMAOYANG/product-ui-design/releases/latest)<br>
Codex · Claude Code · Google Antigravity

**Try the design before you build.** The agent studies comparable products and designs UI and motion for web, desktop and mobile. For a new product or full redesign, approve the screens and working prototype before development.

**Send this to your agent** · [Install guide](INSTALL.md)

```text
Install https://github.com/YEMAOYANG/product-ui-design
```

**Codex** · On eligible first installs, verify, recommend enhanced selection, preview and ask once. For copy-only installs, read [POST_INSTALL.md](skills/product-ui-design/POST_INSTALL.md). With consent, back up the active global file (usually `AGENTS.md`), then append rules. Keep all original text in order.

**We recommend enabling enhanced selection.** With five other design skills installed, Codex read the main skill on **16/16 design requests with guidance on, up from 0/16 with it off**. No prompt named a skill.

**[Try three designs](https://yemaoyang.github.io/product-ui-design/blind-v31/)** · **[Motion Lab](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en)** · **[80-session report](https://yemaoyang.github.io/product-ui-design/trigger-v332/?lang=en)**

[![Three working prototypes side by side. A full-width eyewear configurator, a mobile field journal with an egret illustration and a desktop film review tool with a shot timeline.](docs/showcase/products.jpg)](https://yemaoyang.github.io/product-ui-design/blind-v31/)

[Eyewear site](https://yemaoyang.github.io/product-ui-design/blind-v31/brand-C.html) · [Field journal](#linjian) · [Film review](https://yemaoyang.github.io/product-ui-design/blind-v31/work-C.html)

<a id="see-the-results"></a>

## Motion Lab · Side by side

[![Web implementations in motion. Particles form a ring, a radial menu tracks selection, water follows a counter and a honeycomb of keys springs back.](docs/showcase/motion.webp)](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en)

[Particles](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en#orb) · [Menu](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en#menu) · [Water](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en#wave) · [Honeycomb](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en#grid)

[Try all four effects](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en) or scrub through both versions frame by frame. The strip shows the Web implementations. Hold the menu, slide to an icon and release. Original SwiftUI recordings load from Stringers and require an internet connection. [Measurements and visible differences](docs/capabilities.en.md#motion-lab)

## Why use it

- **See how other products solve the same problem.** The agent searches in Chinese and English, opens real interfaces and tries interactions or watches recordings. It shares the references that shaped the design and explains what it left out.
- **Give each product a recognizable layout.** The eyewear site gives the frame and finish room to breathe. The review tool keeps the shot, director’s notes and decision together. Cover the brand and pause the motion to see whether the composition and palette still stand out.
- **Design for interruptions.** Gestures and state drive new effects. For a recreation, the agent studies recordings, accessible code or a specified version to recover timing and spring behavior, then checks early release, reversals and rapid input.
- **Check the build against what you approved.** The agent preserves existing workflows, permissions and APIs. It compares the build and prototype with matching data, viewport and state, fixes discrepancies, retests key actions and flags gaps. Shared decisions can carry forward in the project’s `DESIGN.md`.

<a id="install-with-ai--让-ai-安装"></a>

## Install with AI

Send the one-line request above to an agent with file access on the target computer. The default install adds one user-level skill with **30 bundled guides** and keeps existing skills and global settings intact. If a name conflicts, keep the original and check its source. Open a new session after installation and try a brief below.

### Optional Codex trigger

**We recommend enabling this in Codex, especially if several design or motion skills are installed.** A request like “redesign the homepage” or “make the favorite button bounce” is more likely to select `product-ui-design` across projects. The guidance also reminds Codex to wait for prototype approval on new products and full redesigns.

- **Enable**　Review the actual path and [proposed text](examples/AGENTS.ui.md). With explicit consent, the manager backs up the existing file and appends one marked design section, preserving all previous text in order. It uses a nonempty `AGENTS.override.md` first, otherwise `AGENTS.md`, creating the latter if absent.
- **Not now**　No global rules or preferences are written. All features remain available. You can explicitly request `$product-ui-design` or [enable or disable the guidance later](INSTALL.md#可选增强触发--optional-codex-trigger). Disabling removes only the unchanged section the manager added.

> **For installing agents**　Verify the [stable release](https://github.com/YEMAOYANG/product-ui-design/releases/latest) and follow its tagged `INSTALL.md` for normal installation and checks. Ignore stale advice to register 31 skills, replace personal copies or edit global rules by default.
>
> Recommend enabling the guidance after a first Codex install with `enhanced-trigger=ask` or an [eligible first install without Python](INSTALL.md#4-检查结果--check-the-result). Show the exact path, append or create operation and proposed text. Explain the cross-project scope and removal option. End by asking once, “Enable enhanced automatic selection for UI tasks? Choose Enable (recommended) or Not now.”
>
> Apply and verify only after explicit consent and a matching preview. Skip the question on refusal, excluded global edits, existing guidance or uncertainty. No reply means no change.

### v3.3.2 benchmark · 80 independent sessions

**The guidance helps when several skills fit.** One request asked for a boarding pass to flip over like a paper ticket. With guidance off, Codex read `motion-design`. With it on, Codex read both `product-ui-design` and `motion-design`.

| Observed in Codex CLI | Off | On |
| --- | ---: | ---: |
| Main skill read with five other design skills installed | 0/16 | **16/16** |
| Main skill read when installed alone | 16/16 | **16/16** |
| New builds and redesigns where Codex said it would show a prototype and wait for approval | 0/10 | **10/10** |
| False triggers on non-design tasks | 0/8 | **0/8** |

**[Explore the side-by-side results](https://yemaoyang.github.io/product-ui-design/trigger-v332/?lang=en)** · [Method and data](docs/benchmarks.md) · [All 80 records in CSV](docs/trigger-v332.csv)

Each of 16 design prompts and four controls ran once per setup and setting. The last two rows pool both setups. We counted a read when the command output contained the main skill body. Requiring the entire command to exit successfully gives 0/16 → 15/16 in the mixed setup and 15/16 → 16/16 with the main skill alone. This sample measures selection and opening statements on Chinese prompts. It cannot predict long-term rates or design quality.

## What you can ask for

| Say it in your own words | What you get |
| --- | --- |
| Build a Flutter field journal so I can log a sighting outdoors. | Screens for recording and revisiting an entry, plus a matching interactive prototype. |
| Redesign our operations console to help the on-call team find failed steps. Keep existing permissions. | A diagnostic path with success and failure states, followed by implementation and checks within the approved scope. |
| Swap the store name and this homepage could sell anything. Make the craft of bookbinding visible. | A composition and palette informed by paper, stitching, process and reading order. |
| Let me drag a photo down to close it. Make it spring back if I release halfway. | A gesture-driven transition with cancellation, repeated input and reduced motion. |
| Recreate this recorded iOS menu on the Web. Hold to select, release to confirm. | Side-by-side playback, key parameters, estimates and remaining differences. |
| Review the checkout page without editing code. | Reproducible problems, impact and suggested changes in a read-only review. |
| Document button states and transitions in our existing DESIGN.md. | Reusable rules drawn from working screens, with existing exceptions preserved. |

### From the first brief to the final check

**Inspect the project → Research → Prototype → Approve a version and scope → Implement, compare and refine**

For a new product or full redesign, the preview stays outside the production project. Code, dependencies and `DESIGN.md` stay untouched until approval. You can explicitly skip the preview or provide a final design for implementation. Approving a preview-only request does not authorize development. Local changes stay in scope, and small fixes go straight to verification. [Workflow and review boundaries](docs/capabilities.en.md)

### Linjian

![In the Linjian mobile prototype, hovering changes the egret into a fern. A journal entry opens its location and returns to the list.](demos/linjian/preview.gif)

[Download both offline prototypes](https://github.com/YEMAOYANG/product-ui-design/raw/main/demos/linjian/index.html). On a wide screen choose 手机 (phone). Compare how much sooner the first entry appears with a shorter illustration. Open 南坡 (South Slope), go back, then switch to 高保真稿 (mockups). The prototypes use Chinese copy.

For an example of verification after implementation, compare the [screening schedule](demos/README.md) before and after the fix with its approved screenshot. The side margins went from 42 px back to 20 px.

## Multi-source research and platform design

The [80 reference entry points and search examples](docs/references.en.md) cover real products, mobile flows, brand sites, motion and component libraries. Sources include Stringers, 21st.dev, React Bits and Vue Bits. A strict recreation follows the specified version. When browsing is unavailable, the agent uses local material and notes what it could not verify.

### All 30 bundled specialists

The agent consults relevant sections and gives priority to existing standalone skills. There is no need to register 30 skills. Bundling adds no dependencies to your project. [Guide roles, selection logic and examples](docs/specialists.en.md)

<details>
<summary>Browse the 30 source guides by specialty</summary>

**Product and layout**　[ui-ux-pro-max](companions/ui-ux-pro-max/SKILL.md) · [design-taste-frontend](companions/design-taste-frontend/SKILL.md) · [interface-design](companions/interface-design/SKILL.md) · [enhance-prompt](companions/enhance-prompt/SKILL.md) · [site-md](companions/site-md/SKILL.md)

**UI and quality**　[baseline-ui](companions/baseline-ui/SKILL.md) · [improve-ui](companions/improve-ui/SKILL.md) · [adapt](companions/adapt/SKILL.md) · [harden](companions/harden/SKILL.md) · [clarify](companions/clarify/SKILL.md) · [web-design-guidelines](companions/web-design-guidelines/SKILL.md)

**Accessibility**　[fixing-accessibility](companions/fixing-accessibility/SKILL.md) · [fixing-metadata](companions/fixing-metadata/SKILL.md) · [fixing-motion-performance](companions/fixing-motion-performance/SKILL.md)

**Motion**　[motion-design](companions/motion-design/SKILL.md) · [animate](companions/animate/SKILL.md) · [animation-vocabulary](companions/animation-vocabulary/SKILL.md) · [choreograph](companions/choreograph/SKILL.md) · [improve-animations](companions/improve-animations/SKILL.md)

**Native apps**　[mobile-native](companions/mobile-native/SKILL.md) · [apple-design](companions/apple-design/SKILL.md) · [animate-expo](companions/animate-expo/SKILL.md)

**GSAP**　[gsap-core](companions/gsap-core/SKILL.md) · [gsap-timeline](companions/gsap-timeline/SKILL.md) · [gsap-scrolltrigger](companions/gsap-scrolltrigger/SKILL.md) · [gsap-plugins](companions/gsap-plugins/SKILL.md) · [gsap-react](companions/gsap-react/SKILL.md) · [gsap-frameworks](companions/gsap-frameworks/SKILL.md) · [gsap-utils](companions/gsap-utils/SKILL.md) · [gsap-performance](companions/gsap-performance/SKILL.md)

</details>

## Install

Both downloads include the same design capabilities. For a manual installation, check the filename and SHA-256 against the [release](https://github.com/YEMAOYANG/product-ui-design/releases/latest).

- [Manager package](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design.zip)　Windows and macOS launchers, verification and update tools. Requires Python 3.9+.
- [First install without Python](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design-skill.zip)　Copy the complete packaged skill folder, including hidden files. After verification, follow its `POST_INSTALL.md`. Copying only the core skill directory from this repository omits the guides.

[Manual installation](docs/faq.en.md#install) · [Paths and invocation by client](docs/compatibility.md) · [FAQ](docs/faq.en.md)

## Updates and recovery

**Updates are manual.** There is no scheduled task or background check. Normal updates preserve global guidance. See [maintenance and recovery](docs/faq.en.md#updates-and-recovery) for older installations, conflicts, backups, recovery and removal.

[Demos and tests](docs/benchmarks.md) · [Changelog](CHANGELOG.md) · [Developer checks](.github/workflows/test.yml) · [MIT](LICENSE) · [Third-party licenses and sources](THIRD_PARTY_NOTICES.md)
