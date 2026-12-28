# Product UI Design

[简体中文](README.zh-CN.md) · [Download the latest release](https://github.com/YEMAOYANG/product-ui-design/releases/latest) · [Interactive demo](demos/README.md) · [MIT](LICENSE)

**See the design and try the interactions before your agent changes your app.** A local skill for Codex, Claude Code and Google Antigravity. Use it for a new product, a complete UI rebuild or a focused design review.

![Linjian prototype with the egret and fern illustrations changing on hover, followed by a trip to the site details and back](demos/linjian/preview.gif)

[Download the offline prototype](https://github.com/YEMAOYANG/product-ui-design/raw/main/demos/linjian/index.html) or open `demos/linjian/index.html` from the ZIP. Compare two phone layouts side by side. Hover over the second field note, then follow its link to the hillside and back. The [walkthrough](demos/README.md) also includes a reproducible screenshot comparison.

## What happens when you ask for a rebuild?

1. **Map the current product.** Record deep links, permissions, keyboard behavior and task outcomes. The interface can change while these contracts stay intact.
2. **Research and design.** Look at relevant products from China and other markets. Use public references such as Stringers to inform an original layout, visual effects and motion. If offline, work from local evidence.
3. **Review a real preview.** Get matching high-fidelity screens and an interactive prototype outside the app. Ask for revisions or approve a specific version and scope. The agent waits for approval before implementation.
4. **Build and verify.** Capture the approved decisions in the project's `DESIGN.md` where useful. Compare real screens at matching viewports, test the interaction and motion, repair differences and repeat.

This is an agent workflow. Actual browsing, rendering and file access depend on the host and its permissions. Existing-style fixes stay lightweight. An explicitly approved design or an explicit request to skip preview can go directly to implementation.

## Install in Codex

Download and extract the [release ZIP](https://github.com/YEMAOYANG/product-ui-design/releases/latest). Keep the folder for updates and removal. The launchers use **Python 3.9+** and its standard library. Review [the rules](examples/AGENTS.ui.md) before installing.

| Action | Windows | macOS |
| --- | --- | --- |
| Install skill and Codex UI rules | `install.cmd` | `install.command` |
| Update managed copy from the latest release | `update.cmd` | `update.command` |
| Remove managed copy and its rule block | `uninstall.cmd` | `uninstall.command` |

Run the matching file in the extracted folder. If macOS doesn't open the launcher, open Terminal there and run `sh install.command` after review. No admin privileges are needed. To install the skill alone, run `python3 tools/manage.py install`. On Windows substitute `py -3` or `python` for `python3`.

No Python? Copy the full [skill folder](skills/product-ui-design) into the [appropriate skills directory](docs/compatibility.md) and merge the optional rules yourself. Manual copies remain under your control.

## Claude Code and Antigravity

Select the host you use. All commands run from the repository root. Installing for all hosts adds the optional global rules only to Codex when requested.

```sh
python3 tools/manage.py install --agent claude
python3 tools/manage.py install --agent antigravity
python3 tools/manage.py install --agent all --with-rules
```

| Host | Personal skill root | Try in a fresh session |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | `$product-ui-design` in CLI or IDE |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `/product-ui-design` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/` | `/product-ui-design` in the CLI, or mention the skill in the IDE |

[Host differences, project installs and verification](docs/compatibility.md) · These paths follow vendor documentation. Installer tests exercise isolated home directories and do not certify every client build.

> Rebuild my field journal UI for desktop and phone. Preserve the entry links and navigation. Let me try a prototype before implementation.

## Optional skills and updates

The core skill works independently. `doctor` checks local skill names and Pillow availability. `add` downloads only the named integration at a pinned upstream commit from GitHub. The installer doesn't run downloaded scripts. Check [the full catalog and its limitations](docs/optional-skills.md).

```sh
python3 tools/manage.py doctor --agent all
python3 tools/manage.py add animate --agent claude
python3 tools/manage.py remove animate --agent claude
```

Available on demand: `ui-ux-pro-max`, `design-taste-frontend` and `animate`. Six other integrations are detection-only. Browser tools, model access and external libraries remain separate. The optional [screenshot checker](skills/product-ui-design/scripts/compare_screens.py) needs Pillow.

- Use `update --agent claude`, `update --agent antigravity` or `update --agent all` after `python3 tools/manage.py`. Use the same target for `uninstall`. With `--local`, update reads the extracted release or your checkout without network access.
- Updates refresh the managed core skill and any managed Codex rule block. To refresh the launchers or catalog, download a new release. Optional skills are managed separately with `add` and `remove`.
- The installer checks for existing skills and local edits before writing. If a previous copy exists, compare it first. Backups go to `~/.product-ui-design/backups/`. User text outside the managed block is preserved. No credentials or user settings are bundled.

## Contributing

Run `python3 -B -m unittest discover -s tests -v` before opening a pull request. For a UI change, include the user task, viewport, reference and observed result. Keep private product data out of examples.

[Release notes](CHANGELOG.md) · [MIT license](LICENSE) · External resources and optional skills retain their own licenses.
