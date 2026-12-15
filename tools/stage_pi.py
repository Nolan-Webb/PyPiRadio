"""Stage a self-contained source bundle; no SSH, installation or machine changes."""

import argparse
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INCLUDE = ("src", "platform", "docs", "tests", "tools")
FILES = ("pyproject.toml", "uv.lock", ".python-version", "README.md", "AGENTS.md", "LICENSE")


def stage(destination: Path) -> Path:
    destination.mkdir(parents=True, exist_ok=True)
    paths = [ROOT / name for name in FILES]
    for folder in INCLUDE:
        paths.extend(
            path
            for path in (ROOT / folder).rglob("*")
            if path.is_file() and "__pycache__" not in path.parts
        )
    archive = destination / "aperture-pi-source.zip"
    hashes = {}
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as bundle:
        for path in sorted(paths):
            relative = path.relative_to(ROOT).as_posix()
            data = path.read_bytes()
            hashes[relative] = hashlib.sha256(data).hexdigest()
            bundle.writestr(relative, data)
        bundle.writestr("MANIFEST.sha256.json", json.dumps(hashes, indent=2))
    return archive


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "artifacts" / "deployment")
    print(stage(parser.parse_args().output))
