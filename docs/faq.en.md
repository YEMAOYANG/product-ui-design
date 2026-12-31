# FAQ and manual setup

[简体中文](faq.md) · **English** · [Overview](../README.en.md) · [Agent instructions](../INSTALL.md)

[Manual setup](#install) · [Updates and recovery](#updates-and-recovery) · [Client paths](compatibility.md)

### Is the repository URL enough?

If you already asked to install, the URL can follow in a second message. For a fresh session, send `Install https://github.com/YEMAOYANG/product-ui-design`. The agent needs file access on the intended computer. A remote sandbox install affects only the sandbox. Installation targets the client you specify or the current client by default. Clarify the goal if a URL arrives without context.

### What happens to my other design skills?

A standard install registers one skill with 30 internal guides. Existing standalone specialists stay in place and take priority when relevant. Reinstalling the same version checks the files. Stop and [inspect the existing copies](optional-skills.md) on a personal copy of the same name, duplicates, links, conflicting versions or local edits.

### Can Codex select it with the optional instructions off?

Yes. Selection depends on the host, the task and the available skills. Start a fresh session with “Rework the order page to prevent accidental refunds.” Mention the skill explicitly to request it. We recommend enabling the optional guidance if you have several design skills. [See the 56 sessions](benchmarks.md)

### Will this overwrite my global AGENTS.md?

Default installation leaves global rules alone. The extra guidance is specific to Codex. After an eligible, verified first install, the manager prints `enhanced-trigger=ask` and a preview. The installing agent asks in chat. Scripts continue without waiting for terminal input. With a matching manager you can [preview, enable or disable it manually](../INSTALL.md#可选增强触发--optional-codex-trigger). See the [copy-only exception](../INSTALL.md#4-检查结果--check-the-result) for first installs without Python.

- **After approval**, the manager prefers a nonempty `AGENTS.override.md`, otherwise `AGENTS.md`. It backs up an existing file and appends a [marked design section](../examples/AGENTS.ui.md), creating a file only if absent. The guidance does not register other skills globally.
- **Not now or no reply** leaves settings untouched and records no preference. To skip the offer, pass `--no-trigger-prompt` at preview and install. Same-version reinstalls and normal updates do not ask again.
- **Existing mentions or managed sections** remain in place. You control personal instructions. Skip the question on uncertain detection. Disabling removes only the unchanged managed section and keeps the skill. If the path or section has changed, stop for review.

### What if browsing, screenshots or real devices are unavailable?

The agent uses the local project, existing guidelines and supplied materials, and notes the gaps. A still image cannot verify motion. Browser testing of a prototype cannot establish performance on a target device.

### Does every task pause for review?

A new product UI or full redesign pauses by default. You can supply an approved version for implementation or explicitly skip the preview. Small fixes go straight to verification. Review-only requests remain read-only. Approving a preview by itself does not expand the assignment to development.

### Do my other computers update too?

Run updates manually on each machine. The manager schedules no background work. Separately installed specialists follow their own maintenance process.

## Install

Both release packages include the same design capabilities. Check the filename and SHA-256 against the [release notes](https://github.com/YEMAOYANG/product-ui-design/releases/latest).

- **First install without Python.** Extract [product-ui-design-skill.zip](https://github.com/YEMAOYANG/product-ui-design/releases/latest/download/product-ui-design-skill.zip) in a separate location. Check [current and legacy paths](compatibility.md) first. Stop if a matching skill, linked path or existing destination is found. Copy the entire `product-ui-design/` folder into the appropriate user skills directory below, including the hidden `.product-ui-design.json`. Avoid extracting over an existing folder. Copying the repository's `skills/product-ui-design/` alone omits the guides.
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

If discovery needs refreshing, restart the host and check that the skill is enabled. See [paths, permissions and verification](compatibility.md). Network access, image generation, browser control and device testing depend on the host.

## Updates and recovery

**Updates are manual.** No scheduled tasks or background checks. For your first upgrade to v3.3, use the new manager and keep the existing installation and backups. Replace `codex` with your client as needed. Preview an update or migration by replacing `--verify` with `--dry-run`.

- **Inspect.** `python3 -B tools/manage.py doctor --agent codex` lists paths, independent skills, six optional integrations and Pillow. Run `verify --agent codex` with the matching manager to check the installed files.
- **Existing v3.** From the extracted release, run `python3 -B tools/manage.py update --agent codex --local --verify`. For future updates, omit `--local` to fetch the latest stable release from GitHub. This updates the skill and its guides. Download a fresh management package for newer launchers and installer code.
- **Older releases.** Only after approving a v2 migration, use `python3 -B tools/manage.py migrate --agent codex --verify`. This retires unchanged specialists managed by the old suite and restores originals from backups where available. [Inspect the source](optional-skills.md) of v1 or unmanaged copies. The tool leaves those in place.
- **Conflicts and uninstall.** Duplicate copies, linked targets or changes to managed files or rule blocks stop the operation. Preview with `python3 -B tools/manage.py uninstall --agent codex --dry-run`. Omit `--dry-run` after checking. Uninstall removes the managed block and restores originals from past takeovers. See `paths.json` in each batch under `~/.product-ui-design/backups/` and [specialist management and recovery](optional-skills.md).

[CI](../.github/workflows/test.yml) · Run `python3 -B -m unittest discover -s tests -v` from the repository root. Include reproduction steps and sanitized screenshots when reporting issues.
