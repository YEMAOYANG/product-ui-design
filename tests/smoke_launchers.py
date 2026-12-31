"""Run the actual installer launchers against a temporary Codex configuration."""
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    home = Path(tmp).resolve() / "Sample User"
    config = home / ".codex"
    config.mkdir(parents=True)
    rules = config / "AGENTS.md"
    original = b"# Personal instructions\r\n"
    rules.write_bytes(original)
    env = {k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "WINDIR", "COMSPEC", "PATHEXT", "LANG") if k in os.environ}
    env.update(HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(config),
               UI_DESIGN_NO_PAUSE="1", PYTHONNOUSERSITE="1", PYTHONUTF8="1")
    for index, action in enumerate(["install", "install", "uninstall"]):
        if os.name == "nt":
            command = ["cmd.exe", "/d", "/c", action + ".cmd"]
        else:
            command = ["/bin/sh", action + ".command"]
        run = subprocess.run(command, cwd=ROOT, env=env, check=True, timeout=45,
                             stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
        offer = b"[codex] enhanced-trigger=ask"
        question = "是否开启增强自动触发？可选「开启（推荐）」或「暂不开启」。".encode()
        if any(run.stdout.count(text) != int(index == 0) for text in (offer, question)):
            raise RuntimeError(f"Expected a single offer on first install only: {run.stdout!r}")
        print(f"{action}: verified launcher behavior, trigger offer count {int(index == 0)}")
        core = home / ".agents/skills/product-ui-design"
        if rules.read_bytes() != original or (config / "AGENTS.override.md").exists():
            raise RuntimeError(f"Launcher changed global instructions during {action}")
        for file in (core / "SKILL.md", core / "specialists/animate/GUIDE.md"):
            if file.is_file() != (action == "install"):
                raise RuntimeError(f"Unexpected output after {action}: {file}")
        if action == "install" and (home / ".product-ui-design/backups").exists():
            raise RuntimeError("New or identical installs must not replace files")
        entries = list(core.parent.rglob("SKILL.md"))
        if entries != ([core / "SKILL.md"] if action == "install" else []):
            raise RuntimeError(f"Unexpected global entry points: {entries}")
