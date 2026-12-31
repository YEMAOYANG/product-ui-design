"""Build the single-folder release from the same sources as the offline installer."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import shutil
import tempfile
import zipfile

import manage


def build(output):
    root, name = manage.ROOT, manage.NAME
    source = root / "skills" / name
    guides = manage.guide_map(manage.bundle(root))
    files = manage.core_files(root, guides)
    if manage.skill_name(source) != name or [p for p in files if Path(p).name.lower() == "skill.md"] != ["SKILL.md"]:
        raise ValueError("Expected a single root skill entry")
    if (source / "LICENSE").read_text(encoding="utf-8") != (root / "LICENSE").read_text(encoding="utf-8"):
        raise ValueError("The skill must include the project license")
    handoff = (source / "POST_INSTALL.md").read_text(encoding="utf-8")
    block = (root / "examples/AGENTS.ui.md").read_text(encoding="utf-8").strip()
    if handoff.count("```markdown\n" + block + "\n```") != 1:
        raise ValueError("The copy-only preview must match the manager's rule block")
    receipt = dict(name=name, agent="portable", version=manage.version(root), files=files, guides=guides)
    record = (json.dumps(receipt, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()

    # Fixed entry metadata keeps local paths, timestamps and host permissions out of the release.
    archive = io.BytesIO()
    with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(archive, "w") as package:
        staged = Path(tmp) / name
        shutil.copytree(source, staged, ignore=manage.skip_runtime_cache)
        manage.stage_guides(root, staged, guides)
        if manage.inventory(staged) != files:
            raise ValueError("Staged files differ from the installer manifest")
        for path in sorted([*files, manage.RECEIPT]):
            entry = zipfile.ZipInfo(f"{name}/{path}")
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            data = record if path == manage.RECEIPT else (staged / path).read_bytes()
            package.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(archive) as package:
        for path, digest in files.items():
            if hashlib.sha256(package.read(f"{name}/{path}")).hexdigest() != digest:
                raise ValueError(f"Invalid file in portable archive: {path}")
        if package.read(f"{name}/{manage.RECEIPT}") != record:
            raise ValueError("Invalid receipt in portable archive")
    with output.open("xb") as stream:
        stream.write(archive.getbuffer())
    print(f"{output}  SHA-256 {hashlib.sha256(archive.getbuffer()).hexdigest()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New product-ui-design-skill.zip path")
    try:
        build(parser.parse_args().output)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        parser.error(str(exc))
