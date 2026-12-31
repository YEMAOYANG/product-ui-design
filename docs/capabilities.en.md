# Design and verification guide

[简体中文](capabilities.md) · **English** · [Project home](../README.en.md) · [Reference library](references.en.md) · [30 specialist guides](specialists.en.md)

[Workflow](#from-the-first-request-to-a-verified-build) · [Scope](#creative-design-at-any-scale) · [Original design](#how-the-skill-develops-a-visual-direction) · [Platforms](#multi-source-research-and-platform-design) · [Motion](#reproducing-motion) · [Motion Lab](#motion-lab) · [Verification](#visual-effects-and-acceptance)

## From the first request to a verified build

> Redesign the workflow dashboard so the on-call team can locate the cause of a failed run. Preserve permissions and API contracts. Let me try it first, then implement the scope I approve.

Imagine operators copying a run ID and searching the canvas node by node. In the proposed design, selecting a failed run traces its execution path and shows the error and input summary beside the first failed node. Reduced motion keeps static connectors and labels. Switch quickly from run A to B, then go back. A late response from A must leave B intact. Returning should restore filters, scroll position and keyboard focus.

| Your feedback | What happens next |
| --- | --- |
| “Pick a direction and deliver a working app.” | Expect both a prototype and matching screens, then a pause for your approval. |
| “Looks good. Move the cause of failure higher up.” | Reorder the information in the preview, retest and ask for approval of the new version. The app stays untouched. |
| “Approve v2 for the list only.” | If implementation was requested, work on the list. Keep details in preview. |
| “Only review motion.” | Report observable issues and reproduction steps without editing files. |

### Five steps from research to verification

1. **Find the hardest step.** The agent checks who makes the decision, on which device, and how the current screens, components, theme and `DESIGN.md` support them. For a redesign it traces entry points, deep links, permissions, shortcuts and outcomes. Can the user see the action, perform it and verify the result?
2. **Research the task.** Before choosing a layout, the agent searches in Chinese and English and examines comparable products in China and elsewhere through live interfaces, official screenshots or demos. It compares what draws attention, how close actions are to results and how users recover from errors. It links the most useful examples and explains which ideas influenced the design. Searches omit private details. Offline work uses local evidence and identifies gaps.
3. **Design around the content.** The agent compares layouts and chooses an original direction. Align fields for comparison across records. Keep status, evidence and actions together for a single item. Plan a [signature visual effect](../skills/product-ui-design/references/visual-effects.md), [transitions and immediate feedback](../skills/product-ui-design/references/motion-library.md), including triggers, interruptions, recovery and fallbacks. This step installs no project dependencies.
4. **Review the screens and try the prototype.** The agent builds and tests both outside your project. You get separate links to matching high-fidelity screens and a working prototype, a short walkthrough, and notes on what’s simulated, tested and proposed for implementation. The agent updates and retests both on revision. **Your project, dependencies and project-level `DESIGN.md` stay untouched until you explicitly approve the version and scope.** Preview-only requests end at design review.
5. **[Verify each outcome](../skills/product-ui-design/references/design-scoring.md).** During implementation the agent updates `DESIGN.md` as needed. It compares screens with matching data, viewport and theme, replays prototype interactions and checks behavior against the previous product. Checks cover narrow screens, keyboard focus, reduced motion and performance. After fixes it retests the failure and adjacent paths, reporting what passed, needs polish, failed or remains unverified.

## Creative design at any scale

Describe the problem in your own words. The agent picks the relevant steps and discovers examples as needed.

1. **Start from intent.** New products, rebuilds, individual pages, local visual changes and single-component effects qualify. Typo corrections, known defects and straightforward reuse can stay small. Offline, static-only, approved-design and review-only requests retain their scope.
2. **Research with a purpose.** Review product screens from China and other markets when choosing a direction. For effects, search across industries by subject, trigger and change of state. Play every selected effect. A catalog, source file or still image cannot establish motion.
3. **Resolve specific questions.** Start with project materials and suitable existing skills. Read the relevant part of a [specialist guide](specialists.en.md) at `specialists/<id>/GUIDE.md` when needed. Choreography, performance and native gestures can each be studied independently.
4. **Show what mattered.** Share key observations, links and limitations. A structured [record](../skills/product-ui-design/references/design-evidence.md) is optional. New products and full rebuilds still require matching high-fidelity screens, a working prototype and explicit approval before development.
5. **Replay and refine.** Test the preview and implementation separately. Compare start, middle, end, occlusion, timing, settling, rapid reversals and reduced motion. Check the approved design decisions and real task outcomes, then fix and retest.

| Request | Research focus | What to verify |
| --- | --- | --- |
| Keep my place when the sidebar folds | Active markers and label timing | Rapid reversals preserve the current destination |
| Smooth out a chart update | Object identity, sorting and scale | Values, labels and focus stay aligned after filtering |
| Make form feedback clearer | Inline validation, pending and error states | Feedback follows real responses and retries keep input |
| Give the homepage character | Composition, materials, depth and scroll rhythm | The message and main action still work without effects |

### How to keep overhead low

- **Match effort to the decision.** Fix clear issues directly. Study real products from China and other markets before design. Watch relevant demos for new effects. For exact reproduction, follow the specified version. Stop searching once the choice is clear.
- **One entry point.** The installer includes all 30 guides and their assets inside the skill. Existing standalone guides take priority. [Look up a single section](../skills/product-ui-design/references/design-orchestration.md) when needed.
- **Judge the rendered work.** Routine work has no research quotas, specialist minimum or JSON requirement. Review actual screens, interactions and relevant motion. Optional records support `static`, `focused` and legacy comparisons. Placeholder URLs no longer qualify as sources.
- **Keep the approval boundary.** Try the preview before development. Compare the build to the approved version, refine its weakest detail and replay key actions. Updates remain manual.

## How the skill develops a visual direction

The following decisions fit into research, design and review for new products, redesigns and visual work that feels generic. Small fixes stay small. An approved reference still governs exact reproduction.

| Design problem | What the skill does |
| --- | --- |
| Every peer looks alike | Keep useful conventions. Redirect [research](../skills/product-ui-design/references/design-research.md) toward a specific spatial, material or motion problem in wayfinding, print, photography or interactive art. |
| The first idea looks predictable | Predict the scene and motion suggested by the name alone. Put that combination aside and rearrange the same content around the interaction. Change the subject, scale, reading path or location of the result. Keep sketches internal unless the choice changes how the product works. |
| An industry cliché sets the palette | Ground [color decisions](../skills/product-ui-design/references/color-direction.md) in brand, light, physical materials and environment. Check broad surfaces, small text, focus and simultaneous states. |
| Artwork carries the entire layout | [Inspect the silhouette](../skills/product-ui-design/references/creative-direction.md) at thumbnail size and check hierarchy without color. Refine line breaks, numeral alignment, cropping, spacing and reading order at target sizes. |
| A transition could fit any button | Work back from the outcome to [how the object changes](../skills/product-ui-design/references/visual-effects.md). Map input or real progress to the key moment. Test interruption, recovery and reduced motion. |
| A usable design still feels interchangeable | [Compare actual screens](../skills/product-ui-design/references/design-anti-patterns.md) with branding hidden and motion paused. Identify what stays memorable beyond category cues. Recheck the weakest detail and its neighboring states. |

With Pillow available, run `python3 -B scripts/compare_composition.py a.png b.png` from the [skill directory](../skills/product-ui-design/) to inspect dominant colors, edges and color placement in two equal-sized local captures. The tool also compares the horizontally mirrored grid to reveal layouts with swapped sides. This read-only diagnostic cannot score taste or originality. Routine work requires no script, form or extra deliverable.

### Original design and art direction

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
| Cross-project regression | [Eight briefs and sixteen behavior checks](cross-project.md) cover AI, SaaS, Electron, Flutter, brand, commerce, charts and a single control. Check flagged wording against actual screens and interactions. |

Maintenance stays lightweight. Local creative work stays within the requested area. Exact recreations follow the specified version. Preview approval, 30 bundled specialists and manual updates remain in place.

#### Check an original direction

Run these in the skill directory. The first command proposes research leads. Inspect the actual material before recording it in the [evidence record](../skills/product-ui-design/references/design-evidence.md). Check the design and review stages separately. The last command optionally compares local records you supply.

```sh
python3 -B scripts/research_design.py "排班 scheduling" --quick --focus "班次重叠 shift overlap" --analogy "交接表 duty roster"
python3 -B scripts/check_design_evidence.py --art-direction --stage design brief.json
python3 -B scripts/check_design_evidence.py --art-direction --stage review brief.json
python3 -B scripts/compare_directions.py a.json b.json
```

See [art direction](../skills/product-ui-design/references/creative-direction.md) and [critique](../skills/product-ui-design/references/design-anti-patterns.md). A complete record cannot establish aesthetic quality, device performance or user approval.

### Layout and cross-screen design

**Make the next screen as considered as the first.** Share an example you like or simply describe a product. The agent studies scale, framing, negative space and changes in emphasis. In a music editor, cover art might lead browsing, the waveform takes over during a precise cut, and the selected range and duration define the export. The design stays recognizable as the task changes.

- **Start with the still frame.** Try different compositions with the same material. Compare silhouettes at thumbnail size, then check type, crop, materials, lighting and controls at actual size. Explain why one direction is stronger.
- **Give the key action a memorable moment.** Shape the buildup, peak and settling of a signature effect. Test reversals, occlusion and reduced motion. Precise local feedback can give a dense tool its character.
- **Review screens together and keep working.** Compare entry, next step, exception, recovery and completion. Continue with the state the first action left behind. Check for stale errors, missing results and resource conflicts. Preserve intentional consistency.
- **Choose references selectively.** A quick pass suggests at most two extra [specialty sources](references.en.md). Study public examples without uploading project material. Check the actual product separately from presentation mockups.

For a multi-state review the agent extends its existing record. [`--flow`](../skills/product-ui-design/references/flow-review.md) checks completeness. [`compare_directions.py`](../skills/product-ui-design/scripts/compare_directions.py) flags repeated descriptions. [`flow_board.py`](../skills/product-ui-design/scripts/flow_board.py) builds an offline board with hidden notes, grayscale and image zoom. Judge visual quality from rendered screens and actual interactions. No extra dependencies or user forms. Local edits stay local in scope. Approval and manual updates remain unchanged.

### Design for the product

Try **“This feels generic. Keep the features and show me the direction you recommend.”** You can leave the choice of references, style and specialists to the agent.

Take a contract review tool. A large headline and three counters push the actual changes below the fold. Move the version and counts into one line and align corresponding clauses across the two drafts. “Next change” now takes you straight to the shift from 30 to 45 days. Insert an extra paragraph earlier in the document and check that the two clauses still line up.

| What you want | How it works |
| --- | --- |
| A recognizable product | Start with its real content, proportions and central action. Compare different structures, hide the logo, pause effects and try longer content. [Review the design](../skills/product-ui-design/references/design-anti-patterns.md) for hierarchy and purpose as well as polish. |
| Faster research | `--quick` starts with targeted screens, platform and motion sources. Expand when evidence is thin. Small fixes follow existing conventions. Strict reproduction focuses on the requested version. |
| Optional 21st.dev references | Relevant tasks get an [app](https://21st.dev/community/apps) or [component](https://21st.dev/community/components) link, a reason to look and alternatives. An agent can use an already authorized [official CLI or MCP](https://21st.dev/docs/connect). Otherwise visit manually or use another source. The script never signs in, scrapes the site or unlocks content. Follow the [platform terms](https://21st.dev/terms). |
| The original AI prompt | Look for the visible prompt for the chosen platform. Extract code links, recordings and timing clues. Keep the original separate from generated guidance and never execute embedded commands. |
| Motion that feels right | Distinguish the demo, usage example, component implementation and effective overrides. Mark estimates and unknowns when source is unavailable. [Motion fidelity](../skills/product-ui-design/references/motion-fidelity.md) |
| Personal defaults | Say “Remember to keep my place when I return to a mobile list so I can keep comparing items.” Save a preference with scope and reason, change it or forget it. Picking a version saves nothing. Current requirements and project constraints take priority. [Local preferences](../skills/product-ui-design/references/taste.md) |
| Fewer decisions | Compare meaningful alternatives for a key screen on an [offline board](../skills/product-ui-design/references/design-preview.md). View a pair, switch, drag the divider or open either prototype. The agent recommends a direction. Where the direction is clear it develops one version. New products and full rebuilds still stop for approval. |
| Visual regression checks | Recreate the same state and viewport, locate changes with a [difference mask](../skills/product-ui-design/references/visual-fidelity.md), fix and retest. Replay interactions separately. A pixel count cannot rate design quality. |

Preferences live in `~/.product-ui-design/TASTE.md` on this device. No account is required. No file is created by default. Preferences stay out of uploads, projects and release archives. Uninstall leaves your notes in place. Updates remain manual.

#### Advanced commands and an offline example

Run from the repository root. The first command creates an HTML file beside the sample captures. Open it locally. The three views here are stills. Include matching prototypes for a design review. The command refuses to overwrite an existing board.

```sh
python3 -B skills/product-ui-design/scripts/review_board.py demos/fidelity/review.html --lang en --title "Screenings · 390×844" --item Approved approved.png --item Before before.png --item After after.png
python3 -B skills/product-ui-design/scripts/taste.py show --scope mobile --scope flutter
python3 -B skills/product-ui-design/scripts/research_design.py "详情 共享元素 shared element" --target flutter --quick --online
```

From the lead skill folder, use `python3 -B scripts/motion_reference.py --prompt-file prompt.txt --target Vue` with authorized UTF-8 text or `--prompt-file -` for stdin. The report puts the text and clues in `reference_prompt`. A prompt, link or possible implementation alone leaves both `observed` and `parameters_verified` false.

## Multi-source research and platform design

A list-to-detail transition raises different questions on a phone and a desktop. Can someone cancel a swipe halfway through? Does keyboard focus survive a window resize? The agent checks the actual entry point and runtime before selecting references.

| Try asking | Design and acceptance checks |
| --- | --- |
| “Redesign mobile search, filters and details.” | Compare real app flows from China and abroad, including entry, results, empty states, retry and return. Check thumb reach, safe areas, keyboard, large type, dark mode, iOS back gestures and Android predictive back. |
| “In Flutter, let me drag a detail card back or cancel halfway.” | Trace Dart examples and check Hero pairing, routes, release velocity and reversal. Consider custom painting or shaders when appropriate. Verify frame times and the return position on a device. |
| “Let me reverse an Electron sidebar collapse instantly.” | Detect Vue or React in the renderer. Separate page motion from native window behavior. Check drag regions, zoom, focus, shortcuts, window changes and reduced motion. |
| “Give my Vue homepage pointer particles that also work on touchscreens.” | Compare Vue Bits with other implementations. Check input, drawing, cleanup and touch alternatives. Preserve text contrast and click targets. |

The [platform guide](../skills/product-ui-design/references/platform-design.md) also covers React Native and Expo. A browser-only prototype explicitly identifies simulated interactions and outstanding device checks.

**Choose a distinctive direction.** Compare substantially different approaches. Vue Bits and React Bits share an upstream and count once. Replay each selected effect and explain key choices. For exact reproduction, follow the requested version.

**Find differences you can feel.** Trace input through the caller, component, styles and animation controller. A static index locates dependencies and lines related to timing, springs, rendering and cleanup. Confirm effective values against playback. Measured tracks report time-weighted mean absolute error, peak interval velocity error and its time range. Use `velocity_tolerance` for a per-track threshold. There is no invented similarity percentage.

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
3. **Map across stacks.** Document original values, units and target equivalents. Check simulation steps separately from rendering speed. Preserve input semantics, existing dependencies, naming, permissions and real business outcomes. See the [fidelity workflow](../skills/product-ui-design/references/motion-fidelity.md).
4. **Apply the right criteria.** Judge original work against its goals, adaptations against preserved behavior and agreed changes, and strict reproductions against the specified version. Check [implementation evidence](../skills/product-ui-design/references/design-evidence.md) before building and resolve conflicting sources.
5. **Measure, refine and replay.** Compare paths, overshoot, order, synchronization, settling, interruptions and reduced motion in both preview and implementation. Two panels with identical start and end positions can still differ by 4px at 180ms. Try the [fixture](../tests/fixtures/reveal.html) and [sampling guide](../skills/product-ui-design/references/motion-comparison.md). A manual pass cannot override failed measurements.
6. **Maintain project guidance.** Once approved, merge reusable parameters, revisions, mappings, tolerances, fallbacks and checks into [DESIGN.md](../skills/product-ui-design/references/project-design.md) as needed. Keep private source and frame logs out of the specification.

### Commands for debugging and verifying motion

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

## Motion Lab

[Open the live demo](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en) · [View the source](../pages/motion-lab/) · [Inspect the measurements](../pages/motion-lab/measurements.json)

We used v2.3.0 to recreate four effects from [Stringers Motion](https://stringers.io/motion/). Each example pairs a SwiftUI recording with a live Canvas or WebGL rendering. Try 0.25× playback or drag the divider in **Slider** mode. For the menu, liquid counter and press grid, **Try both** lets you interact with the official web demo and our recreation independently.

| Reference and interaction | What we measured in this Web implementation |
| --- | --- |
| [Particle orb](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en#orb) · [Original](https://stringers.io/en/motion/?m=voice-particle-ring-orb) · A sphere folds into a tilted ring and expands | Across 165 frames at 420 × 914, the vertical span of the central 95% of bright points differed by 2.9 px on average in absolute terms, with a 12 px maximum. |
| [Aurora radial menu](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en#menu) · [Original](https://stringers.io/en/motion/?m=aurora-radial-pie-menu) · Hold, slide and release | Across 165 frames, the full-frame mean green channel peaked at 2.80 s in both versions. This measures the timing of the glow. |
| [Liquid counter](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en#wave) · [Original](https://stringers.io/en/motion/?m=liquid-wave-fill-counter) · Pour, stir and drain | Between 1.25 and 1.45 s, we sampled the bottom edge of a falling drop every 50 ms at 420 × 914. The largest vertical difference was 2 px. |
| [Honeycomb grid](https://yemaoyang.github.io/product-ui-design/motion-lab/?lang=en#grid) · [Original](https://stringers.io/en/motion/?m=3d-isometric-press-grid) · Drag over keys and release a ripple | We tracked 25 points around a single key across 166 samples. The orange tint peaked at 4.33 s in both versions. |

These measurements apply only to the sampled properties and intervals. They cannot establish an overall fidelity percentage. Particle distribution, type, refraction and shadows still differed. Recordings and live originals stream from Stringers and require network access. The interactive Web version remains usable if a recording fails to load.

## Visual effects and acceptance

- **Visual direction.** Define a subject, interaction, lighting and space for text. Consider SVG, Canvas, particles, WebGL, shaders and spatial scenes. Give low-power devices, failed renders and reduced-motion users a usable fallback.
- **Motion.** Connect states with shared elements, paths, springs, timelines or gesture tracking. Exercise cancellation, reversal, reentry and cleanup. See [visual effects](../skills/product-ui-design/references/visual-effects.md) and [motion recipes](../skills/product-ui-design/references/motion-library.md).
- **Acceptance.** Check task efficiency, feature parity, visual hierarchy, motion, accessibility, responsiveness and performance. A missing workflow or inaccessible action blocks acceptance. Flag untested areas explicitly.
- **Screenshot evidence.** With optional Pillow installed, run the commands below separately from the repository root. The sample reports 29,860 differing pixels before the fix and zero after. Exit 1 indicates differences, 0 a match within tolerance and 2 incomparable input. The numbers describe these screenshots only.

```sh
python3 skills/product-ui-design/scripts/compare_screens.py demos/fidelity/approved.png demos/fidelity/before.png
python3 skills/product-ui-design/scripts/compare_screens.py demos/fidelity/approved.png demos/fidelity/after.png
```

### Development checks and issue reports

[CI](../.github/workflows/test.yml) · Run `python3 -B -m unittest discover -s tests -v` from the repository root. Include reproduction steps, viewport dimensions and sanitized screenshots when reporting issues.
