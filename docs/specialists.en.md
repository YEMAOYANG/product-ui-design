# 30 bundled specialist guides

[简体中文](specialists.md) · **English** · [Project home](../README.en.md) · [Design and verification](capabilities.en.md) · [Reference library](references.en.md)

The default install registers one lead skill. Each table links to the source in `companions/<id>/SKILL.md`. The installed guide lives in `specialists/<id>/GUIDE.md` under the lead skill. Existing standalone skills take priority. See [specialist management and recovery](optional-skills.md).

## How the agent chooses collaborators

The lead skill chooses a small set of specialists based on the task, surface and current stage. It reads their instructions when needed and checks the result against the project's actual constraints. Specialist preferences cannot authorize new dependencies or bypass approval. See [orchestration](../skills/product-ui-design/references/design-orchestration.md).

- **Marketing sites** use Taste for composition. Consider motion and scroll storytelling, then choose GSAP or native techniques appropriate to the existing project. Check keyboard navigation, metadata and reduced motion.
- **Dashboards** use Interface Design and UI UX Pro Max to prioritize content, alignment and density. Concentrate animation on selection, execution paths and chart updates. Apply Impeccable's adaptation, recovery and copy guidance.
- **Mobile and desktop** need different evidence. Exercise cancellations, navigation and touch targets on phones. Test window resizing, keyboard focus and host integrations on desktop.
- **Reviews** use the approved version and actual product behavior. A screenshot alone cannot establish timing or interaction fidelity.

### Preview a specialist selection in read-only mode

Run these read-only examples from the repository root. The first command selects guides for a dashboard prototype with data and coordinated motion. The second reads a single section from Interface Design. Omit `--root companions` to search default local roots. The host determines which skills are enabled.

```sh
python3 skills/product-ui-design/scripts/route_skills.py product preview data motion sequence --root companions
python3 skills/product-ui-design/scripts/route_skills.py component preview --only interface-design --section "One focal point per view" --root companions
```

## Roles and use cases

[Upstream revisions, notices and licenses](../THIRD_PARTY_NOTICES.md) are tracked for each directory. The main project is [MIT](../LICENSE). The individual upstream licenses apply to their respective files. GSAP and LottieFiles guides provide implementation guidance. Animation runtimes, third-party services and commercial assets remain separate.

### Product design, branding and Stitch

| Skill · open the source | Area | When to use it |
| --- | --- | --- |
| [ui-ux-pro-max](../companions/ui-ux-pro-max/SKILL.md) | Product and industry | Search the local catalog for product patterns, palettes, type and chart choices using the included Python tools. |
| [design-taste-frontend](../companions/design-taste-frontend/SKILL.md) | Art direction | Shape hierarchy and narrative for marketing sites and portfolios. |
| [interface-design](../companions/interface-design/SKILL.md) | Product surfaces | Design dense dashboards and editors around actual task frequency. |
| [enhance-prompt](../companions/enhance-prompt/SKILL.md) | Google Stitch | Turn a vague request into a brief for Stitch when that workflow is selected. |
| [site-md](../companions/site-md/SKILL.md) | Google Stitch | Describe the site and its pages in SITE.md only when authorized. |

### Interface review and accessibility

| Skill · open the source | Area | When to use it |
| --- | --- | --- |
| [baseline-ui](../companions/baseline-ui/SKILL.md) | UI Skills | Check spacing, states and interaction conventions. |
| [improve-ui](../companions/improve-ui/SKILL.md) | UI Skills | Audit changes against the project’s own evidence. Keep review-only requests read-only. |
| [fixing-accessibility](../companions/fixing-accessibility/SKILL.md) | UI Skills | Trace focus, keyboard paths, accessible names and touch behavior. |
| [fixing-metadata](../companions/fixing-metadata/SKILL.md) | UI Skills | Inspect titles, descriptions and social previews on actual pages. |
| [fixing-motion-performance](../companions/fixing-motion-performance/SKILL.md) | UI Skills | Identify layout, painting and main-thread work during animation. |
| [adapt](../companions/adapt/SKILL.md) | Impeccable | Adapt layouts for narrow screens, large text and different inputs. |
| [harden](../companions/harden/SKILL.md) | Impeccable | Exercise long content, empty states, errors and late responses in isolation. |
| [clarify](../companions/clarify/SKILL.md) | Impeccable | Make actions, errors and recovery instructions clear. |
| [web-design-guidelines](../companions/web-design-guidelines/SKILL.md) | Vercel | Review forms, navigation, interaction and accessibility against web guidelines. |

### Motion design and choreography

| Skill · open the source | Area | When to use it |
| --- | --- | --- |
| [motion-design](../companions/motion-design/SKILL.md) | LottieFiles | Set the visual lead, timing, anticipation and follow-through. |
| [animate](../companions/animate/SKILL.md) | Emil | Build an interaction with concrete timing, easing and feedback. |
| [animation-vocabulary](../companions/animation-vocabulary/SKILL.md) | Emil | Name an effect from an informal description. |
| [choreograph](../companions/choreograph/SKILL.md) | Emil | Coordinate entrances, overlaps and exits across elements. |
| [improve-animations](../companions/improve-animations/SKILL.md) | Emil | Check existing effects for interruptions, reversals, dropped frames and input blocking. |

### Mobile and Apple platforms

| Skill · open the source | Area | When to use it |
| --- | --- | --- |
| [mobile-native](../companions/mobile-native/SKILL.md) | Mobile | Account for native navigation, safe areas and gesture conflicts. |
| [apple-design](../companions/apple-design/SKILL.md) | Apple platform patterns | Consider platform controls, hierarchy and input expectations. |
| [animate-expo](../companions/animate-expo/SKILL.md) | Mobile | Plan gesture, haptic and navigation feedback for Expo and React Native. |

### GSAP

| Skill · open the source | Area | When to use it |
| --- | --- | --- |
| [gsap-core](../companions/gsap-core/SKILL.md) | GSAP | Control tweens, easing, contexts and teardown. |
| [gsap-timeline](../companions/gsap-timeline/SKILL.md) | GSAP | Coordinate sequences with labels and overlaps. |
| [gsap-scrolltrigger](../companions/gsap-scrolltrigger/SKILL.md) | GSAP | Connect scrolling to progress, resizing and breakpoints. |
| [gsap-plugins](../companions/gsap-plugins/SKILL.md) | GSAP | Choose plugins supported by the project. |
| [gsap-react](../companions/gsap-react/SKILL.md) | GSAP | Scope and clean up animations in React. |
| [gsap-frameworks](../companions/gsap-frameworks/SKILL.md) | GSAP | Handle mounting, routing and disposal in other frameworks. |
| [gsap-utils](../companions/gsap-utils/SKILL.md) | GSAP | Map ranges, clamp values, snap and distribute motion. |
| [gsap-performance](../companions/gsap-performance/SKILL.md) | GSAP | Diagnose scroll jank, redundant computation, painting and resource leaks. |
