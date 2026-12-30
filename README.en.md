# Product UI Design

[简体中文](README.md) · **English**

Design interfaces and motion for websites, desktop software and mobile apps. Explore real products and try an interactive prototype before approving a new build or a full redesign.

**v3.3.1 · One skill in your user profile.** All 30 guides live inside the skill. Default installation leaves existing skills and global settings untouched. You choose when to update.

Send this line to the agent on the target computer. Installing agents should follow [INSTALL.md](INSTALL.md) to preview, install and verify for the current client.

```text
Install https://github.com/YEMAOYANG/product-ui-design
```

**For installing agents** · Check the [latest stable release](https://github.com/YEMAOYANG/product-ui-design/releases/latest) and its packaged `INSTALL.md`. A page suggesting 31 separate registrations, replacement of personal copies or global edits by default is outdated. Follow the tagged guide. The default installation adds one skill.

After a verified first Codex install with `enhanced-trigger=ask`, report success, show the proposed path and text, then **end the reply by asking once**, “Enable enhanced automatic selection for UI tasks? Choose Enable or Not now.” Only an explicit yes authorizes adding the guidance. Existing instructions stay intact. No answer keeps the full skill available. Skip the question when declined, global edits are out of scope or guidance already exists.

[First install without Python](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design-skill.zip) · [Updates and migration](#updates-and-recovery) · [Optional Codex trigger](#optional-codex-trigger)

**[Blind comparison · Try three pairs of interactive prototypes before revealing the authors](https://yemaoyang.github.io/product-ui-design/blind-v31/)**

Try a frame color, approve a film shot and hold to send a letter. Choose A, B or a tie. Reveal each pair separately. The demos use Chinese UI copy. Your choices stay in the page.

**[▶ Try Motion Lab · Compare the original recordings with interactive Web recreations](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en)**

No installation required. Scrub the shared timeline or interact with the Web version directly.

[Download the complete ZIP](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design.zip) · [Examples](demos/README.md) · [Changelog](CHANGELOG.md) · [Credits and licenses](THIRD_PARTY_NOTICES.md)

**Review the screens and try a working prototype before your agent changes the app.**

Product UI Design works with Codex, Claude Code and Google Antigravity. A single skill handles interface design, motion and review. It draws on **30 internal guides** when a decision needs specialist knowledge.

[Install with AI](#install-with-ai) · [What you can ask for](#what-you-can-ask-for) · [Why use it](#why-use-it) · [See the results](#see-the-results) · [Manual setup](#install) · [All specialists](#all-30-bundled-specialists)

[v3.2 verification](docs/verification-v32.md) · [v3.1 blind test method](docs/benchmark-v31.md) · [v3.0 Blind comparison and nine interactive prototypes](docs/benchmark-v3.md) · [80 reference destinations](#multi-source-research-and-platform-design) · [Cross-project checks](docs/cross-project.md)

## v3.2.0 starts with real products

Describe what people need to do. These decisions apply to a new product, a redesign, a local visual change or a single effect. They fit into the existing review without an extra form, plugin or sign-off.

1. **Search before sketching.** After reading the project, the agent searches in Chinese and English for real products that solve the same task on the intended platform. Use public terms only. [Reference sites](#multi-source-research-and-platform-design) help fill specific gaps.
2. **Inspect screens and play motion.** Open real interfaces or official screenshots. Try the input when possible, or label a recording as playback. Switch to an accessible source and disclose any remaining gaps.
3. **Compare alternatives.** Check what draws attention, how far the action is from the result and what changes after input. The shortlist favors matching objects and actions, rotating equally relevant upstreams and deferring ports of the same work.
4. **Break repeated layouts.** Compare visible prior drafts and peers for repeated silhouettes, color roles and feedback. Try another task title or document. The identity should still fit this product. If a copy change would make the screen fit a competitor, or the layout is simply mirrored, revisit grouping and control placement. If the same background, accent and texture keep returning without a brand reason, derive color roles from another observed detail. Keep approved brand rules.
5. **Explain one choice in context.** Link useful evidence in a sentence or two. For instance, [Inspira UI](https://inspira-ui.com/docs/en/components/backgrounds/ripple) pulses concentric circles continuously. [Aceternity](https://ui.aceternity.com/components/background-ripple-effect) propagates across cells from a click. To locate an input, use the second mechanism and drop the ambient loop.

The agent uses the host’s search and browsing capabilities. Offline requests stay local. Exact reproduction follows the specified version. Straightforward fixes go directly to verification. New products and full redesigns still start with a preview outside the project and wait for approval. Updates remain manual.

## How the skill develops a visual direction

The following decisions fit into research, design and review for new products, redesigns and visual work that feels generic. Small fixes stay small. An approved reference still governs exact reproduction.

| Design problem | What the skill does |
| --- | --- |
| Every peer looks alike | Keep useful conventions. Redirect [research](skills/product-ui-design/references/design-research.md) toward a specific spatial, material or motion problem in wayfinding, print, photography or interactive art. |
| The first idea looks predictable | Predict the scene and motion suggested by the name alone. Put that combination aside and rearrange the same content around the interaction. Change the subject, scale, reading path or location of the result. Keep sketches internal unless the choice changes how the product works. |
| An industry cliché sets the palette | Ground [color decisions](skills/product-ui-design/references/color-direction.md) in brand, light, physical materials and environment. Check broad surfaces, small text, focus and simultaneous states. |
| Artwork carries the entire layout | [Inspect the silhouette](skills/product-ui-design/references/creative-direction.md) at thumbnail size and check hierarchy without color. Refine line breaks, numeral alignment, cropping, spacing and reading order at target sizes. |
| A transition could fit any button | Work back from the outcome to [how the object changes](skills/product-ui-design/references/visual-effects.md). Map input or real progress to the key moment. Test interruption, recovery and reduced motion. |
| A usable design still feels interchangeable | [Compare actual screens](skills/product-ui-design/references/design-anti-patterns.md) with branding hidden and motion paused. Identify what stays memorable beyond category cues. Recheck the weakest detail and its neighboring states. |

With Pillow available, run `python3 -B scripts/compare_composition.py a.png b.png` from the skill directory to inspect dominant colors, edges and color placement in two equal-sized local captures. The tool also compares the horizontally mirrored grid to reveal layouts with swapped sides. This read-only diagnostic cannot score taste or originality. Routine work requires no script, form or extra deliverable.

## How v3 keeps overhead low

- **Match effort to the decision.** Fix clear issues directly. Study real products from China and other markets before design. Watch relevant demos for new effects. For exact reproduction, follow the specified version. Stop searching once the choice is clear.
- **One entry point.** The installer includes all 30 guides and their assets inside the skill. Existing standalone guides take priority. [Look up a single section](skills/product-ui-design/references/design-orchestration.md) when needed.
- **Judge the rendered work.** Routine work has no research quotas, specialist minimum or JSON requirement. Review actual screens, interactions and relevant motion. Optional records support `static`, `focused` and legacy comparisons. Placeholder URLs no longer qualify as sources.
- **Keep the approval boundary.** Try the preview before development. Compare the build to the approved version, refine its weakest detail and replay key actions. Updates remain manual.

## What you can ask for

| Try asking | What you get |
| --- | --- |
| **New product** · “Build a nature journal for quick field notes.” | Matching high-fidelity screens and a working prototype covering capture and review. Try the flow before deciding what to build. |
| **Full redesign** · “Rebuild our workflow dashboard so the on-call team can find out why a run failed.” | New navigation, layouts and interactions that preserve existing features, permissions, data and API contracts. The agent reruns the same task after implementation. |
| **Local polish** · “Redesign just the hero. Make the product stand out and keep scrolling smooth on phones.” | Typography, lighting and scroll effects built around the product, with alternatives for small screens, slower devices and reduced motion. |
| **Original motion** · “Make these tabs follow my finger as I swipe.” | The agent compares interaction patterns, coordinates the indicator with the content and checks rapid switching, reversals and cancellation. |
| **Motion recreation** · “Bring this iOS menu to the web. Hold, slide to choose and release to confirm.” | A breakdown of gesture handling, spring behavior and timing, a reimplementation in the target stack and a replay comparison with estimates and visible differences called out. |
| **Review only** · “Find out why this chart jumps when I change filters. Leave the code alone.” | Reproduction steps, impact and suggested fixes. The agent distinguishes observations from hypotheses and keeps the project read-only. |
| **Design guidelines** · “Document the button states and transitions our pages share in DESIGN.md.” | An incremental update based on actual screens that preserves local exceptions and gives future work a common reference. |

**New products and full redesigns start with a review by default.** The agent builds the preview outside the project. Code, dependencies and project-level `DESIGN.md` stay untouched until you approve a version and scope. You can explicitly skip the preview or provide a final design for implementation. Smaller changes stay within the request. Approving a preview alone does not authorize development.

## Why use it

- **Start without a mood board.** Before design, study comparable products in China and other markets. Even a single original effect warrants playback of relevant examples. Static tasks skip motion research.
- **Design around decisions.** Align key fields when people compare records. Put status, evidence and actions together when they investigate a failure. A landing page can lead with a signature visual, while a busy dashboard makes changes easy to spot.
- **Carry motion across platforms.** The agent checks the relevant version against available Stringers entries, public source, demos or recordings. It distinguishes gestures from scripted playback and tracks how the motion follows input, settles, overlaps and reverses. There’s no need to copy prompts from a gallery.
- **Check what happens between frames.** The agent compares the build with the approved screens using the same viewport and data, then repeats the prototype flow. It tests transitions, rapid reversals and recovery, fixes discrepancies, retests and reports remaining differences and gaps.
- **Install once and use the right specialists.** A dashboard might use `interface-design` for hierarchy, `choreograph` for sequencing and `improve-animations` to catch jumps on interruption. Shared decisions can carry forward in the [project design guide](skills/product-ui-design/references/project-design.md).

<a id="install-with-ai--让-ai-安装"></a>

## Install with AI

Use the request at the top of this page. A link alone is enough after an explicit request to install. The agent needs file access on the target computer. Installation targets the current client. Repeating it for the same release verifies the existing copy. Conflicts leave originals in place. For an older version, see [updates and recovery](#updates-and-recovery).

Start a fresh session and ask for a homepage redesign. The host may pick the skill based on your task and other available skills. To be specific, use `$product-ui-design` in Codex. Once selected, the skill provides the same research, prototype approval, motion matching and visual review workflow either way.

### Optional Codex trigger

Optional guidance helps Codex select the skill across projects. Selection still depends on the host. The installer prints a nonblocking offer. The installing agent asks in chat based on the [result](INSTALL.md#4-检查结果--check-the-result). If you run the script yourself, use the commands below.

- **Enable** appends [this prompt](examples/AGENTS.ui.md) after existing text in its original order, creating `AGENTS.md` if absent. Preview and obtain explicit permission first.
- **Not now** leaves global files alone and stores no preference. Reinstalls and updates do not repeat the question. Pass `--no-trigger-prompt` when global changes are off limits. You can opt in later.
- **Existing configuration** stays intact. A personal reference does not prove the trigger is enabled. When detection is inconclusive, skip the offer. Claude Code and Antigravity never get a Codex prompt.

Use the manager matching the installed release. Preview the affected file by replacing `--verify` with `--dry-run`. Run the original command after checking the plan.

| Codex action | Command |
| --- | --- |
| Enable | `python3 -B tools/manage.py install --agent codex --with-rules --verify` |
| Disable and keep the skill | `python3 -B tools/manage.py disable-rules --agent codex --verify` |

Codex uses a nonempty `AGENTS.override.md` first, otherwise `AGENTS.md`. Disabling removes only the unchanged block written by this tool. Personal instructions stay under your control. Regular updates leave instructions alone.

## See the results

### Linjian · Try two versions before you decide

![Linjian demo showing a hover transition from an egret to a fern, navigation to a field site and back](demos/linjian/preview.gif)

[Download the offline prototype](https://github.com/YEMAOYANG/product-ui-design/raw/main/demos/linjian/index.html) or open `demos/linjian/index.html` in the extracted ZIP. In a wide window select **手机** (phone) to compare two versions. The shorter illustration in v2 brings the first note higher on the screen. Hover over the second note, open the hillside, return and switch to **高保真稿** to inspect the matching screens.

For an example of verification after implementation, see the [screening schedule](demos/README.md). Compare the approved, before and after screenshots to check the correction from 42 px to 20 px side margins.

### Motion Lab · Four cross-platform tests

[Open the live demo](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en) · [View the source](pages/motion-lab/) · [Inspect the measurements](pages/motion-lab/measurements.json)

We used v2.3.0 to recreate four effects from [Stringers Motion](https://stringers.io/motion/). Each example pairs a SwiftUI recording with a live Canvas or WebGL rendering. Try 0.25× playback or drag the divider in **Slider** mode. For the menu, liquid counter and press grid, **Try both** lets you interact with the official web demo and our recreation independently.

| Reference and interaction | What we measured in this Web implementation |
| --- | --- |
| [Particle orb](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en#orb) · [Original](https://stringers.io/en/motion/?m=voice-particle-ring-orb) · A sphere folds into a tilted ring and expands | Across 165 frames at 420 × 914, the vertical span of the central 95% of bright points differed by 2.9 px on average in absolute terms, with a 12 px maximum. |
| [Aurora radial menu](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en#menu) · [Original](https://stringers.io/en/motion/?m=aurora-radial-pie-menu) · Hold, slide and release | Across 165 frames, the full-frame mean green channel peaked at 2.80 s in both versions. This measures the timing of the glow. |
| [Liquid counter](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en#wave) · [Original](https://stringers.io/en/motion/?m=liquid-wave-fill-counter) · Pour, stir and drain | Between 1.25 and 1.45 s, we sampled the bottom edge of a falling drop every 50 ms at 420 × 914. The largest vertical difference was 2 px. |
| [Honeycomb grid](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en#grid) · [Original](https://stringers.io/en/motion/?m=3d-isometric-press-grid) · Drag over keys and release a ripple | We tracked 25 points around a single key across 166 samples. The orange tint peaked at 4.33 s in both versions. |

These measurements apply only to the sampled properties and intervals. They cannot establish an overall fidelity percentage. Particle distribution, type, refraction and shadows still differed. Recordings and live originals stream from Stringers and require network access. The interactive Web version remains usable if a recording fails to load.

## From the first request to a verified build

> Redesign the workflow dashboard so the on-call team can locate the cause of a failed run. Preserve permissions and API contracts. Let me try it first, then implement the scope I approve.

Imagine operators copying a run ID and searching the canvas node by node. In the proposed design, selecting a failed run traces its execution path and shows the error and input summary beside the first failed node. Reduced motion keeps static connectors and labels. Switch quickly from run A to B, then go back. A late response from A must leave B intact. Returning should restore filters, scroll position and keyboard focus.

| Your feedback | What happens next |
| --- | --- |
| “Pick a direction and deliver a working app.” | Expect both a prototype and matching screens, then a pause for your approval. |
| “Looks good. Move the cause of failure higher up.” | Reorder the information in the preview, retest and ask for approval of the new version. The app stays untouched. |
| “Approve v2 for the list only.” | If implementation was requested, work on the list. Keep details in preview. |
| “Only review motion.” | Report observable issues and reproduction steps without editing files. |

<details>
<summary>See the five steps from project research to verification</summary>

1. **Find the hardest step.** The agent checks who makes the decision, on which device, and how the current screens, components, theme and `DESIGN.md` support them. For a redesign it traces entry points, deep links, permissions, shortcuts and outcomes. Can the user see the action, perform it and verify the result?
2. **Research the task.** Before choosing a layout, the agent searches in Chinese and English and examines comparable products in China and elsewhere through live interfaces, official screenshots or demos. It compares what draws attention, how close actions are to results and how users recover from errors. It links the most useful examples and explains which ideas influenced the design. Searches omit private details. Offline work uses local evidence and identifies gaps.
3. **Design around the content.** The agent compares layouts and chooses an original direction. Align fields for comparison across records. Keep status, evidence and actions together for a single item. Plan a [signature visual effect](skills/product-ui-design/references/visual-effects.md), [transitions and immediate feedback](skills/product-ui-design/references/motion-library.md), including triggers, interruptions, recovery and fallbacks. This step installs no project dependencies.
4. **Review the screens and try the prototype.** The agent builds and tests both outside your project. You get separate links to matching high-fidelity screens and a working prototype, a short walkthrough, and notes on what’s simulated, tested and proposed for implementation. The agent updates and retests both on revision. **Your project, dependencies and project-level `DESIGN.md` stay untouched until you explicitly approve the version and scope.** Preview-only requests end at design review.
5. **[Verify each outcome](skills/product-ui-design/references/design-scoring.md).** During implementation the agent updates `DESIGN.md` as needed. It compares screens with matching data, viewport and theme, replays prototype interactions and checks behavior against the previous product. Checks cover narrow screens, keyboard focus, reduced motion and performance. After fixes it retests the failure and adjacent paths, reporting what passed, needs polish, failed or remains unverified.

</details>

<details>
<summary>Reference selection, cross-screen design, art direction and preferences</summary>

## v2.8.0 Reference selection and visual direction

**Try different compositions with the same material.** For a fabric comparison, hold scale and lighting steady and drag a divider to reveal the weave. For sculpture, moving the viewpoint reveals a change in silhouette. The right effect depends on what the viewer needs to see.

- **Choose the work.** Match the object and trigger first, rotate equally relevant sources and consolidate common tracking variants. Inspect the actual work without device frames or promotional backgrounds. Compare two ways of solving the same problem. Explain what to borrow and what to leave behind. Popularity and search order cannot settle visual quality.
- **Refine the layout.** Hold content, viewport and task constant. Try different proportions, reading paths and densities. Check the silhouette at thumbnail scale. Refine the weakest detail at actual size, then compare before and after. Carry the visual language into subsequent screens and recovery states.
- **Make the effect specific.** Drive a change with the actual object, gesture or data. Compare the still version against a more expressive peak. Replay interruptions, the final state and reduced motion. Study films for timing and use interactive examples to verify input behavior.
- **Keep research focused.** Seven design and ten creative motion destinations join the catalog. Eight expose public listings that the script can search. Screenlane redirects to [Page Flows](https://pageflows.com/) and remains available as `--site screenlane`. Both count once. A quick pass still adds at most two specialty leads.

For structured comparisons, [`--curate`](skills/product-ui-design/references/selection.md) optionally checks the selection rationale. Add `--flow` for continuous review. Judge quality by inspecting and using the result.

## v2.7.0 Layout and cross-screen design

**Make the next screen as considered as the first.** Share an example you like or simply describe a product. The agent studies scale, framing, negative space and changes in emphasis. In a music editor, cover art might lead browsing, the waveform takes over during a precise cut, and the selected range and duration define the export. The design stays recognizable as the task changes.

- **Start with the still frame.** Try different compositions with the same material. Compare silhouettes at thumbnail size, then check type, crop, materials, lighting and controls at actual size. Explain why one direction is stronger.
- **Give the key action a memorable moment.** Shape the buildup, peak and settling of a signature effect. Test reversals, occlusion and reduced motion. Precise local feedback can give a dense tool its character.
- **Review screens together and keep working.** Compare entry, next step, exception, recovery and completion. Continue with the state the first action left behind. Check for stale errors, missing results and resource conflicts. Preserve intentional consistency.
- **Choose references selectively.** Ten additional destinations cover specific design questions. A quick pass suggests at most two extras. Study public examples without uploading project material. Check the actual product separately from presentation mockups.

For a multi-state review the agent extends its existing record. [`--flow`](skills/product-ui-design/references/flow-review.md) checks completeness. [`compare_directions.py`](skills/product-ui-design/scripts/compare_directions.py) flags repeated descriptions. [`flow_board.py`](skills/product-ui-design/scripts/flow_board.py) builds an offline board with hidden notes, grayscale and image zoom. Judge visual quality from rendered screens and actual interactions. No extra dependencies or user forms. Local edits stay local in scope. Approval and manual updates remain unchanged.

## v2.6.0 Original design and art direction

Try **“Redesign our shift planner so a manager can spot coverage gaps immediately. Show me a working preview first.”** No style keywords or reference sites required.

Suppose the shop floor needs cover from 2 to 4 pm. One candidate is working in the stockroom until 3. Align the roles and candidates on the same time scale. When the manager tries that person, mark the conflicting hour with the role and times. Switching to an available person fills only the gap. Even with motion off and the logo hidden, the manager can see who can take the shift.

| Capability | What changes in the work |
| --- | --- |
| Product cues | Identify a decision, constraint or relationship in real content that deserves visual priority. |
| Cross-domain research | When the concept changes, check its riskiest assumption against real tools, materials, graphics or workflows. Reuse valid observations. |
| Alternative directions | Compare different structures or interactions internally. Explain the cost of a rejected option and recommend a direction. |
| Visual language | Carry type, density, materials, imagery and feedback through the next screen, empty state or return path. Capture approved rules in `DESIGN.md` when appropriate. |
| Signature interaction | Connect a memorable action to a visible outcome. Test repeated input, interruption and reduced motion. |
| Template checks | Mask branding, shrink the screen, remove decoration, substitute a competitor and stress long content. Revisit the structure if the hierarchy breaks. |
| Critique and revision | Where available, a fresh reviewer sees the work before hearing its rationale. Otherwise the agent identifies self-review. Recheck fixes in the original and an adjacent state. |
| Cross-project regression | [Eight briefs and sixteen behavior checks](docs/cross-project.md) cover AI, SaaS, Electron, Flutter, brand, commerce, charts and a single control. Check flagged wording against actual screens and interactions. |

Maintenance stays lightweight. Local creative work stays within the requested area. Exact recreations follow the specified version. Preview approval, 30 bundled specialists and manual updates remain in place.

<details>
<summary>Check an original direction</summary>

Run these in the skill directory. The first command proposes research leads. Inspect the actual material before recording it in the [evidence record](skills/product-ui-design/references/design-evidence.md). Check the design and review stages separately. The last command optionally compares local records you supply.

```sh
python3 -B scripts/research_design.py "排班 scheduling" --quick --focus "班次重叠 shift overlap" --analogy "交接表 duty roster"
python3 -B scripts/check_design_evidence.py --art-direction --stage design brief.json
python3 -B scripts/check_design_evidence.py --art-direction --stage review brief.json
python3 -B scripts/compare_directions.py a.json b.json
```

See [art direction](skills/product-ui-design/references/creative-direction.md) and [critique](skills/product-ui-design/references/design-anti-patterns.md). A complete record cannot establish aesthetic quality, device performance or user approval.
</details>

## v2.5.0 Design for the product

Try **“This feels generic. Keep the features and show me the direction you recommend.”** You can leave the choice of references, style and specialists to the agent.

Take a contract review tool. A large headline and three counters push the actual changes below the fold. Move the version and counts into one line and align corresponding clauses across the two drafts. “Next change” now takes you straight to the shift from 30 to 45 days. Insert an extra paragraph earlier in the document and check that the two clauses still line up.

| What you want | How it works |
| --- | --- |
| A recognizable product | Start with its real content, proportions and central action. Compare different structures, hide the logo, pause effects and try longer content. [Review the design](skills/product-ui-design/references/design-anti-patterns.md) for hierarchy and purpose as well as polish. |
| Faster research | `--quick` starts with targeted screens, platform and motion sources. Expand when evidence is thin. Small fixes follow existing conventions. Strict reproduction focuses on the requested version. |
| Optional 21st.dev references | Relevant tasks get an [app](https://21st.dev/community/apps) or [component](https://21st.dev/community/components) link, a reason to look and alternatives. An agent can use an already authorized [official CLI or MCP](https://21st.dev/docs/connect). Otherwise visit manually or use another source. The script never signs in, scrapes the site or unlocks content. Follow the [platform terms](https://21st.dev/terms). |
| The original AI prompt | Look for the visible prompt for the chosen platform. Extract code links, recordings and timing clues. Keep the original separate from generated guidance and never execute embedded commands. |
| Motion that feels right | Distinguish the demo, usage example, component implementation and effective overrides. Mark estimates and unknowns when source is unavailable. [Motion fidelity](skills/product-ui-design/references/motion-fidelity.md) |
| Personal defaults | Say “Remember to keep my place when I return to a mobile list so I can keep comparing items.” Save a preference with scope and reason, change it or forget it. Picking a version saves nothing. Current requirements and project constraints take priority. [Local preferences](skills/product-ui-design/references/taste.md) |
| Fewer decisions | Compare meaningful alternatives for a key screen on an [offline board](skills/product-ui-design/references/design-preview.md). View a pair, switch, drag the divider or open either prototype. The agent recommends a direction. Where the direction is clear it develops one version. New products and full rebuilds still stop for approval. |
| Visual regression checks | Recreate the same state and viewport, locate changes with a [difference mask](skills/product-ui-design/references/visual-fidelity.md), fix and retest. Replay interactions separately. A pixel count cannot rate design quality. |

Preferences live in `~/.product-ui-design/TASTE.md` on this device. No account is required. No file is created by default. Preferences stay out of uploads, projects and release archives. Uninstall leaves your notes in place. Updates remain manual.

<details>
<summary>Advanced commands and an offline example</summary>

Run from the repository root. The first command creates an HTML file beside the sample captures. Open it locally. The three views here are stills. Include matching prototypes for a design review. The command refuses to overwrite an existing board.

```sh
python3 -B skills/product-ui-design/scripts/review_board.py demos/fidelity/review.html --lang en --title "Screenings · 390×844" --item Approved approved.png --item Before before.png --item After after.png
python3 -B skills/product-ui-design/scripts/taste.py show --scope mobile --scope flutter
python3 -B skills/product-ui-design/scripts/research_design.py "详情 共享元素 shared element" --target flutter --quick --online
```

From the lead skill folder, use `python3 -B scripts/motion_reference.py --prompt-file prompt.txt --target Vue` with authorized UTF-8 text or `--prompt-file -` for stdin. The report puts the text and clues in `reference_prompt`. A prompt, link or possible implementation alone leaves both `observed` and `parameters_verified` false.

</details>

</details>

## Multi-source research and platform design

A list-to-detail transition raises different questions on a phone and a desktop. Can someone cancel a swipe halfway through? Does keyboard focus survive a window resize? The agent checks the actual entry point and runtime before selecting references.

| Try asking | Design and acceptance checks |
| --- | --- |
| “Redesign mobile search, filters and details.” | Compare real app flows from China and abroad, including entry, results, empty states, retry and return. Check thumb reach, safe areas, keyboard, large type, dark mode, iOS back gestures and Android predictive back. |
| “In Flutter, let me drag a detail card back or cancel halfway.” | Trace Dart examples and check Hero pairing, routes, release velocity and reversal. Consider custom painting or shaders when appropriate. Verify frame times and the return position on a device. |
| “Let me reverse an Electron sidebar collapse instantly.” | Detect Vue or React in the renderer. Separate page motion from native window behavior. Check drag regions, zoom, focus, shortcuts, window changes and reduced motion. |
| “Give my Vue homepage pointer particles that also work on touchscreens.” | Compare Vue Bits with other implementations. Check input, drawing, cleanup and touch alternatives. Preserve text contrast and click targets. |

The [platform guide](skills/product-ui-design/references/platform-design.md) also covers React Native and Expo. A browser-only prototype explicitly identifies simulated interactions and outstanding device checks.

**Choose a distinctive direction.** Compare substantially different approaches. Vue Bits and React Bits share an upstream and count once. Replay each selected effect and explain key choices. For exact reproduction, follow the requested version.

**Find differences you can feel.** Trace input through the caller, component, styles and animation controller. A static index locates dependencies and lines related to timing, springs, rendering and cleanup. Confirm effective values against playback. Measured tracks report time-weighted mean absolute error, peak interval velocity error and its time range. Use `velocity_tolerance` for a per-track threshold. There is no invented similarity percentage.

<details>
<summary>Explore the 80 reference entry points and example commands</summary>

The agent chooses from 32 public indexes, 47 browser destinations and the optional 21st.dev handoff described above. Indexes may cover only part of a catalog or documentation site. If access requires a login or a site changes, try other sources and report the gap. Check licensing before reuse. Assets and animation runtimes are outside the bundle.

| Task | Public index available | Browser research |
| --- | --- | --- |
| Website design, prompts and UI vocabulary | [MotionSites](https://motionsites.ai/), [Jiro](https://jiro.build/), [NameThatUI](https://namethatui.com/) | — |
| Controls, Vue motion and sequencing | [Uiverse](https://uiverse.io/) tags, [Inspira UI](https://inspira-ui.com/docs), [Anime.js docs](https://animejs.com/documentation/animation/) and [source](https://github.com/juliangarnier/anime) | — |
| App screens and flows | — | [UI Notes](https://uinotes.com/), [美叶](https://meiye.art/app/library), [Gummble](https://gummble.com/), [Mobbin](https://mobbin.com/), [Page Flows](https://pageflows.com/), [Refero](https://refero.design/) |
| Editorial design and layout | [Site of Sites](https://www.siteofsites.co/) | [Dribbble](https://dribbble.com/), [Layers](https://layers.to/), [SaaSFrame](https://www.saasframe.io/) |
| Photography, materials and art direction | — | [Pinterest](https://www.pinterest.com/), [Savee](https://savee.com/), [Cosmos](https://www.cosmos.so/) |
| Studios and experimental interactions | [Lusion](https://lusion.co/), [Immersive Garden](https://immersive-g.com/), [HOVERSTAT.ES](https://www.hoverstat.es/archive/) | [Active Theory](https://activetheory.net/), [Unseen Studio](https://unseen.co/) |
| Motion design and film titles | [Motionographer](https://motionographer.com/), [Art of the Title](https://www.artofthetitle.com/) | — |
| Creative coding and shaders | [Paper Shaders](https://shaders.paper.design/), [p5.js](https://p5js.org/examples/) | [The Book of Shaders](https://thebookofshaders.com/examples/) |
| Layout, inspiration and microinteractions | — | [Devault](https://devault.design/), [Inspora](https://www.inspora.design/), [60fps](https://60fps.design/) |
| Navigation, calls to action and graphics | — | [Navbar Gallery](https://www.navbar.gallery/), [CTA Gallery](https://www.cta.gallery/), [Icon Museum](https://icon.museum/), [posts.design](https://posts.design/) |
| Character art and presentation | — | [Devault ASCII](https://devault.design/ascii-art-generator/), [Reelfolio](https://reelfolio.io/), [Ultramock](https://www.ultramock.io/) |
| Chinese products and design | [优设](https://www.uisdc.com/), [MasterGo](https://mastergo.com/community/), [Ant Design](https://ant.design/components/overview-cn) | [站酷](https://www.zcool.com.cn/), [UI 中国](https://www.ui.cn/), [即时设计](https://js.design/community), [Arco Design](https://arco.design/), [TDesign](https://tdesign.tencent.com/) |
| Components and feedback | [Vue Bits](https://vue-bits.dev/), [React Bits](https://reactbits.dev/), [Magic UI](https://magicui.design/), [Aceternity UI](https://ui.aceternity.com/components), [Motion Primitives](https://motion-primitives.com/), [Stringers Motion](https://stringers.io/motion/), [Motion](https://motion.dev/examples), [Transitions.dev](https://transitions.dev/) | — |
| Sequences, scroll and state | [Framer](https://www.framer.com/marketplace/components/), [GSAP](https://gsap.com/showcase/), [Codrops](https://tympanus.net/codrops/hub/all/) | [Rive](https://rive.app/marketplace/), [LottieFiles](https://lottiefiles.com/featured-free-animations), [CodePen](https://codepen.io/) |
| Materials and depth | [Three.js](https://threejs.org/examples/) | [Shadertoy](https://www.shadertoy.com/), [ShaderGradient](https://shadergradient.co/) |
| Brand and layouts | [Awwwards](https://www.awwwards.com/) | [Land-book](https://land-book.com/), [Siteinspire](https://www.siteinspire.com/), [Minimal Gallery](https://minimal.gallery/), [Godly](https://godly.website/), [Behance](https://www.behance.net/) |
| Native and cross-platform | [Flutter Cookbook](https://docs.flutter.dev/cookbook/animation), [Flutter Samples](https://github.com/flutter/samples/tree/main/animations) | [Flutter animations](https://pub.dev/packages/animations), [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/motion), [Android Design](https://developer.android.com/design/ui/mobile), [Material Design](https://m3.material.io/foundations/interaction/gestures), [Electron](https://www.electronjs.org/docs/latest/api/browser-window), [Chrome View Transitions](https://developer.chrome.com/docs/web-platform/view-transitions/), [GitHub](https://github.com/) |

Run from the lead skill directory. Windows can use `python` or `py -3`. The research script fetches selected public indexes only with `--online` and ranks terms locally. `--project` reads only the nominated app's manifests. Use `--file` to search saved candidates. `product_searches` proposes searches for the host to run after checking translations. `browser_tasks` lists pending checks and `observed: false` marks unviewed results. See the [discovery guide](skills/product-ui-design/references/motion-discovery.md).

```sh
python3 -B scripts/research_design.py --list
python3 -B scripts/research_design.py "点击 火花 click spark" --target vue --online
python3 -B scripts/research_design.py "卡片 拖动 回弹 card drag spring" --target flutter --online
python3 -B scripts/research_design.py "侧栏 折叠 sidebar collapse" --project ./app --target electron --online
python3 -B scripts/research_design.py "列表 详情 list detail" --target mobile --focus navigation
python3 -B scripts/motion_reference.py --source ./Card.vue --related ./timing.ts --related ./card.css --platform Vue --target Electron
```

</details>

## Creative design at any scale

Describe the problem in your own words. The agent picks the relevant steps and discovers examples as needed.

1. **Start from intent.** New products, rebuilds, individual pages, local visual changes and single-component effects qualify. Typo corrections, known defects and straightforward reuse can stay small. Offline, static-only, approved-design and review-only requests retain their scope.
2. **Research with a purpose.** Review product screens from China and other markets when choosing a direction. For effects, search across industries by subject, trigger and change of state. Play every selected effect. A catalog, source file or still image cannot establish motion.
3. **Resolve specific questions.** Start with project materials and suitable existing skills. Read the relevant part of `specialists/<id>/GUIDE.md` when needed. Choreography, performance and native gestures can each be studied independently.
4. **Show what mattered.** Share key observations, links and limitations. A structured [record](skills/product-ui-design/references/design-evidence.md) is optional. New products and full rebuilds still require matching high-fidelity screens, a working prototype and explicit approval before development.
5. **Replay and refine.** Test the preview and implementation separately. Compare start, middle, end, occlusion, timing, settling, rapid reversals and reduced motion. Check the approved design decisions and real task outcomes, then fix and retest.

| Request | Research focus | What to verify |
| --- | --- | --- |
| Keep my place when the sidebar folds | Active markers and label timing | Rapid reversals preserve the current destination |
| Smooth out a chart update | Object identity, sorting and scale | Values, labels and focus stay aligned after filtering |
| Make form feedback clearer | Inline validation, pending and error states | Feedback follows real responses and retries keep input |
| Give the homepage character | Composition, materials, depth and scroll rhythm | The message and main action still work without effects |

### Using Stringers

The [design skills directory](https://stringers.io/skills/) helps shortlist UI, motion, graphic and video skills. Review reports, limitations, licensing clues and related bundled skills. [Motion](https://stringers.io/motion/) helps locate live demos and recordings. [Brand and interface references](skills/product-ui-design/references/stringers.md) provide additional context. Try other terms and sources when matches are weak. Public indexes may cover fewer items than the site. The suite still ships 30 specialists. It does not copy gallery assets or auto-install third-party results.

<details>
<summary>Search Stringers, select specialists and check the evidence</summary>

Run these independent examples from the lead skill folder. On Windows use `py -3` in place of `python3`. Both search helpers fetch a public index only with `--online`, match terms locally and accept `--file` for saved indexes. [Skill search](skills/product-ui-design/references/stringers-skills.md) defaults to the bundled catalog. [Motion search](skills/product-ui-design/references/motion-discovery.md) requires a source. For general web research use public, non-identifying terms.

```sh
python3 -B scripts/find_stringers_skills.py chart data --category ui --online
python3 -B scripts/find_motion.py "search morph" --online
python3 -B scripts/route_skills.py component preview --only interface-design --outline
python3 -B scripts/check_design_evidence.py --stage design /path/to/brief.json
python3 -B scripts/check_design_evidence.py --stage review /path/to/brief.json
```

Pass JSON on standard input or keep the record outside the project. Exit codes are `0` for complete records, `1` for missing evidence or a mismatch, `2` for invalid input and `3` for limited coverage. The checker cannot establish that the agent watched a demo, matched the design or received approval. Execution depends on host skill, browsing and runtime access.

</details>

## Reproducing motion

Try “Match the way this dialog opens, settles and reverses on the web.” Supply a demo, a source file or a recording. A single screenshot establishes the visible state only.

| Intent | Workflow |
| --- | --- |
| Original `original` | Research comparable interfaces and motion, then choose an original direction |
| Adapt `adapt` | Research the problem and preserve the selected physics, gestures or choreography while fitting the project |
| Strict `strict` | Match the specified version directly. Skip unrelated candidates and competing directions |

Choose per effect. New products and full rebuilds still require matching high-fidelity screens, a working prototype and explicit approval before implementation. Choosing one effect does not approve an entire project.

1. **Collect the materials.** Locate implementation notes, source, demos and recordings from project files, public galleries, GitHub and media. For Stringers, retrieve the SwiftUI or Expo variant and generate an equivalent AI prompt containing the target and references. No manual prompt copying is required.
2. **Trace the source and replay.** Match revisions and distinguish real input from demo timers. Inspect states, timing, springs, velocity, transforms, occlusion, materials and light. Label measurements and estimates when only footage or a GIF exists.
3. **Map across stacks.** Document original values, units and target equivalents. Check simulation steps separately from rendering speed. Preserve input semantics, existing dependencies, naming, permissions and real business outcomes. See the [fidelity workflow](skills/product-ui-design/references/motion-fidelity.md).
4. **Apply the right criteria.** Judge original work against its goals, adaptations against preserved behavior and agreed changes, and strict reproductions against the specified version. Check [implementation evidence](skills/product-ui-design/references/design-evidence.md) before building and resolve conflicting sources.
5. **Measure, refine and replay.** Compare paths, overshoot, order, synchronization, settling, interruptions and reduced motion in both preview and implementation. Two panels with identical start and end positions can still differ by 4px at 180ms. Try the [fixture](tests/fixtures/reveal.html) and [sampling guide](skills/product-ui-design/references/motion-comparison.md). A manual pass cannot override failed measurements.
6. **Maintain project guidance.** Once approved, merge reusable parameters, revisions, mappings, tolerances, fallbacks and checks into [DESIGN.md](skills/product-ui-design/references/project-design.md) as needed. Keep private source and frame logs out of the specification.

<details>
<summary>Commands for debugging and verifying motion</summary>

Run the relevant examples from the lead skill folder. Use `py -3` on Windows if needed. Substitute your own files. The evidence and sampling guides above define `brief.json` and `motion.json`.

```sh
python3 -B scripts/motion_reference.py --stringers blur-scale-modal-dialog --platform swiftui --target "Web / Vue" --online
python3 -B scripts/motion_reference.py --source "https://github.com/animate-css/animate.css/blob/3f8ab233dbbd9d2fe577528d2296382954be3d1a/source/bouncing_entrances/bounceIn.css" --demo https://animate.style/ --platform CSS --target Web --online
python3 -B scripts/motion_reference.py --source ./panel.css --video ./panel.mp4 --platform CSS --target "Web Animations"
python3 -B scripts/check_design_evidence.py --mode strict --stage design ./brief.json
python3 -B scripts/compare_motion.py ./motion.json
python3 -B scripts/check_design_evidence.py --mode strict --stage review ./brief.json
```

The intake tool never runs reference code or installs dependencies. With `--online` it can read Stringers or public GitHub source files pinned to a full commit, up to 1 MiB per UTF-8 file. Inspect other HTTPS links with read-only host tools and pair them with a local copy using `--source-file`. The generated `prompt` is an equivalent brief. The helpers do not decode video or judge visual quality. `compare_motion.py` checks actual timestamped samples and event timing. Replay and device testing are still needed for occlusion, interaction quality and runtime behavior.

</details>

## Visual effects and acceptance

- **Visual direction.** Define a subject, interaction, lighting and space for text. Consider SVG, Canvas, particles, WebGL, shaders and spatial scenes. Give low-power devices, failed renders and reduced-motion users a usable fallback.
- **Motion.** Connect states with shared elements, paths, springs, timelines or gesture tracking. Exercise cancellation, reversal, reentry and cleanup. See [visual effects](skills/product-ui-design/references/visual-effects.md) and [motion recipes](skills/product-ui-design/references/motion-library.md).
- **Acceptance.** Check task efficiency, feature parity, visual hierarchy, motion, accessibility, responsiveness and performance. A missing workflow or inaccessible action blocks acceptance. Flag untested areas explicitly.
- **Screenshot evidence.** With optional Pillow installed, run the commands below separately. The sample reports 29,860 differing pixels before the fix and zero after. Exit 1 indicates differences, 0 a match within tolerance and 2 incomparable input. The numbers describe these screenshots only.

```sh
python3 skills/product-ui-design/scripts/compare_screens.py demos/fidelity/approved.png demos/fidelity/before.png
python3 skills/product-ui-design/scripts/compare_screens.py demos/fidelity/approved.png demos/fidelity/after.png
```

## How the agent chooses collaborators

The lead skill chooses a small set of specialists based on the task, surface and current stage. It reads their instructions when needed and checks the result against the project's actual constraints. Specialist preferences cannot authorize new dependencies or bypass approval. See [orchestration](skills/product-ui-design/references/design-orchestration.md).

- **Marketing sites** use Taste for composition. Consider motion and scroll storytelling, then choose GSAP or native techniques appropriate to the existing project. Check keyboard navigation, metadata and reduced motion.
- **Dashboards** use Interface Design and UI UX Pro Max to prioritize content, alignment and density. Concentrate animation on selection, execution paths and chart updates. Apply Impeccable's adaptation, recovery and copy guidance.
- **Mobile and desktop** need different evidence. Exercise cancellations, navigation and touch targets on phones. Test window resizing, keyboard focus and host integrations on desktop.
- **Reviews** use the approved version and actual product behavior. A screenshot alone cannot establish timing or interaction fidelity.

<details>
<summary>Preview a specialist selection in read-only mode</summary>

This read-only example finds candidate files for a product preview with data, motion and a sequence. Omit `--root companions` to search default local roots. The host determines which skills are enabled.

```sh
python3 skills/product-ui-design/scripts/route_skills.py product preview data motion sequence --root companions
python3 skills/product-ui-design/scripts/route_skills.py component preview --only interface-design --section "One focal point per view" --root companions
```

</details>

## All 30 bundled specialists

[Upstream revisions, notices and licenses](THIRD_PARTY_NOTICES.md) are tracked for each directory. The main project is [MIT](LICENSE). The individual upstream licenses apply to their respective files. GSAP and LottieFiles guides provide implementation guidance. Animation runtimes, third-party services and commercial assets remain separate.

<details>
<summary>Browse all 30 specialists, their roles and source files</summary>

| Skill · open the source | Area | When to use it |
| --- | --- | --- |
| [ui-ux-pro-max](companions/ui-ux-pro-max/SKILL.md) | Product and industry | Search the local catalog for product patterns, palettes, type and chart choices using the included Python tools. |
| [design-taste-frontend](companions/design-taste-frontend/SKILL.md) | Art direction | Shape hierarchy and narrative for marketing sites and portfolios. |
| [interface-design](companions/interface-design/SKILL.md) | Product surfaces | Design dense dashboards and editors around actual task frequency. |
| [enhance-prompt](companions/enhance-prompt/SKILL.md) | Google Stitch | Turn a vague request into a brief for Stitch when that workflow is selected. |
| [site-md](companions/site-md/SKILL.md) | Google Stitch | Describe the site and its pages in SITE.md only when authorized. |
| [baseline-ui](companions/baseline-ui/SKILL.md) | UI Skills | Check spacing, states and interaction conventions. |
| [improve-ui](companions/improve-ui/SKILL.md) | UI Skills | Audit changes against the project’s own evidence. Keep review-only requests read-only. |
| [fixing-accessibility](companions/fixing-accessibility/SKILL.md) | UI Skills | Trace focus, keyboard paths, accessible names and touch behavior. |
| [fixing-metadata](companions/fixing-metadata/SKILL.md) | UI Skills | Inspect titles, descriptions and social previews on actual pages. |
| [fixing-motion-performance](companions/fixing-motion-performance/SKILL.md) | UI Skills | Identify layout, painting and main-thread work during animation. |
| [adapt](companions/adapt/SKILL.md) | Impeccable | Adapt layouts for narrow screens, large text and different inputs. |
| [harden](companions/harden/SKILL.md) | Impeccable | Exercise long content, empty states, errors and late responses in isolation. |
| [clarify](companions/clarify/SKILL.md) | Impeccable | Make actions, errors and recovery instructions clear. |
| [web-design-guidelines](companions/web-design-guidelines/SKILL.md) | Vercel | Review forms, navigation, interaction and accessibility against web guidelines. |
| [motion-design](companions/motion-design/SKILL.md) | LottieFiles | Set the visual lead, timing, anticipation and follow-through. |
| [animate](companions/animate/SKILL.md) | Emil | Build an interaction with concrete timing, easing and feedback. |
| [animation-vocabulary](companions/animation-vocabulary/SKILL.md) | Emil | Name an effect from an informal description. |
| [choreograph](companions/choreograph/SKILL.md) | Emil | Coordinate entrances, overlaps and exits across elements. |
| [improve-animations](companions/improve-animations/SKILL.md) | Emil | Check existing effects for interruptions, reversals, dropped frames and input blocking. |
| [mobile-native](companions/mobile-native/SKILL.md) | Mobile | Account for native navigation, safe areas and gesture conflicts. |
| [apple-design](companions/apple-design/SKILL.md) | Apple platform patterns | Consider platform controls, hierarchy and input expectations. |
| [animate-expo](companions/animate-expo/SKILL.md) | Mobile | Plan gesture, haptic and navigation feedback for Expo and React Native. |
| [gsap-core](companions/gsap-core/SKILL.md) | GSAP | Control tweens, easing, contexts and teardown. |
| [gsap-timeline](companions/gsap-timeline/SKILL.md) | GSAP | Coordinate sequences with labels and overlaps. |
| [gsap-scrolltrigger](companions/gsap-scrolltrigger/SKILL.md) | GSAP | Connect scrolling to progress, resizing and breakpoints. |
| [gsap-plugins](companions/gsap-plugins/SKILL.md) | GSAP | Choose plugins supported by the project. |
| [gsap-react](companions/gsap-react/SKILL.md) | GSAP | Scope and clean up animations in React. |
| [gsap-frameworks](companions/gsap-frameworks/SKILL.md) | GSAP | Handle mounting, routing and disposal in other frameworks. |
| [gsap-utils](companions/gsap-utils/SKILL.md) | GSAP | Map ranges, clamp values, snap and distribute motion. |
| [gsap-performance](companions/gsap-performance/SKILL.md) | GSAP | Diagnose scroll jank, redundant computation, painting and resource leaks. |

</details>

## Reference libraries and methods

| Source | How the lead skill uses it |
| --- | --- |
| [Stringers](https://stringers.io/) and [Awesome Design MD](https://github.com/VoltAgent/awesome-design-md) | Match brand, content structure, component, gesture and target device to public examples. [Lookup instructions](skills/product-ui-design/references/stringers.md) are local. Online catalogs are accessed as needed. |
| [Transitions.dev](https://transitions.dev/) and [Three.js](https://threejs.org/examples/) | Study transitions, camera, light, materials and depth. The effects catalog, renderer and example assets are not included. |
| [Hallmark](https://github.com/Nutlope/hallmark), [Unslop](https://github.com/heydamir/unslop) and [Huashu Design](https://github.com/alchaincyf/huashu-design) | Apply [local checks](skills/product-ui-design/references/design-anti-patterns.md) for feature preservation, repetitive layouts and alternative directions. No redistribution of their asset collections or toolchains. |
| [Google DESIGN.md](https://github.com/google-labs-code/design.md), [Design Extract](https://github.com/Manavarya09/design-extract) and [Dembrandt](https://github.com/dembrandt/dembrandt) | [Sample representative pages](skills/product-ui-design/references/design-extraction.md) and [merge reusable decisions](skills/product-ui-design/references/project-design.md) into the project's conventions. No automatic CLI installs. |
| [Vercel design practice](https://vercel.com/blog/how-our-agents-build-on-brand-pages-with-design-md) | Repeat checks with fixed data, viewport, fonts, theme and state. |
| Six host integrations | Detect existing `awesome-design-md`, `impeccable`, `imagegen`, `frontend-engineering`, `desktop-bridge` and `backend-contracts`. The workflow includes local fallback methods. |

## Install

Both release packages include the same design capabilities. Check the filename and SHA-256 against the [release notes](https://github.com/YEMAOYANG/product-ui-design/releases/latest).

- **First install without Python.** Extract [product-ui-design-skill.zip](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design-skill.zip) in a separate location. Check [current and legacy paths](docs/compatibility.md) first. Stop if a matching skill, linked path or existing destination is found. Copy the entire `product-ui-design/` folder into the appropriate user skills directory below, including the hidden `.product-ui-design.json`. Avoid extracting over an existing folder. Copying the repository's `skills/product-ui-design/` alone omits the guides.
- **Installer.** Extract [product-ui-design.zip](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design.zip) and run commands from its root. It uses Python 3.9+ and the standard library. On Windows, substitute `py -3` or `python` for `python3`. Installation needs no administrator rights, runs no third-party scripts and adds no project dependencies.

| Codex launchers | Windows | macOS |
| --- | --- | --- |
| Install the skill and preserve global settings | `install.cmd` | `install.command` |
| Manually update from GitHub | `update.cmd` | `update.command` |
| Uninstall the managed copy | `uninstall.cmd` | `uninstall.command` |

Double-click the relevant launcher. On macOS, inspect and run `sh install.command` from Terminal if needed. For Claude Code or Antigravity, substitute `claude` or `antigravity` for `codex` below. Check the preview before running the second command.

```sh
python3 -B tools/manage.py install --agent codex --dry-run
python3 -B tools/manage.py install --agent codex --verify
```

| Client | Personal skills directory | Try in a fresh session |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | `$product-ui-design` in the CLI or IDE |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `/product-ui-design` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/` | `/product-ui-design` in the CLI or mention the skill in the IDE |

If discovery needs refreshing, restart the host and check that the skill is enabled. See [paths, permissions and verification](docs/compatibility.md). Network access, image generation, browser control and device testing depend on the host.

## Updates and recovery

**Updates are manual.** No scheduled tasks or background checks. For your first upgrade to v3.3, use the new manager and keep the existing installation and backups. Replace `codex` with your client as needed. Preview an update or migration by replacing `--verify` with `--dry-run`.

- **Inspect.** `python3 -B tools/manage.py doctor --agent codex` lists paths, independent skills, six optional integrations and Pillow. Run `verify --agent codex` with the matching manager to check the installed files.
- **Existing v3.** From the extracted release, run `python3 -B tools/manage.py update --agent codex --local --verify`. For future updates, omit `--local` to fetch the latest stable release from GitHub. This updates the skill and its guides. Download a fresh management package for newer launchers and installer code.
- **Older releases.** Only after approving a v2 migration, use `python3 -B tools/manage.py migrate --agent codex --verify`. This retires unchanged specialists managed by the old suite and restores originals from backups where available. [Inspect the source](docs/optional-skills.md) of v1 or unmanaged copies. The tool leaves those in place.
- **Conflicts and uninstall.** Duplicate copies, linked targets or changes to managed files or rule blocks stop the operation. Preview with `python3 -B tools/manage.py uninstall --agent codex --dry-run`. Omit `--dry-run` after checking. Uninstall removes the managed block and restores originals from past takeovers. See `paths.json` in each batch under `~/.product-ui-design/backups/` and [specialist management and recovery](docs/optional-skills.md).

[CI](.github/workflows/test.yml) · Run `python3 -B -m unittest discover -s tests -v` from the repository root. Include reproduction steps and sanitized screenshots when reporting issues.
