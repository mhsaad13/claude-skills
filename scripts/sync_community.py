#!/usr/bin/env python3
"""Copy the community skills from their authors' repositories at the pinned commits. Needs git.

python3 scripts/sync_community.py           refresh the copies
python3 scripts/sync_community.py --check   fail if a copy differs from its author's version
"""
import filecmp
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "plugins/community-skills/skills"
IGNORE = shutil.ignore_patterns(".git", ".github", ".gitignore", ".claude-plugin", "__pycache__")


def same(a, b):
    diff = filecmp.dircmp(a, b, ignore=[])
    if diff.left_only or diff.right_only or diff.funny_files:
        return False
    if filecmp.cmpfiles(a, b, diff.common_files, shallow=False)[1:] != ([], []):
        return False
    return all(same(Path(a, d), Path(b, d)) for d in diff.common_dirs)


market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
entries = {p["name"]: p for p in market["plugins"]}
config = json.loads((ROOT / "scripts/community.json").read_text(encoding="utf-8"))

with tempfile.TemporaryDirectory() as temp:
    built = Path(temp, "skills")
    for skill in config:
        entry = entries[skill["entry"]]
        source = entry["source"]
        repo, sha = source.get("repo") or source["url"], source["sha"]
        clone = Path(temp, repo.replace("/", "_"))
        if not clone.exists():
            subprocess.run(["git", "init", "-q", clone], check=True)
            subprocess.run(["git", "-C", clone, "fetch", "-q", "--depth", "1", f"https://github.com/{repo}", sha], check=True)
            subprocess.run(["git", "-C", clone, "-c", "core.autocrlf=false", "checkout", "-q", "FETCH_HEAD"], check=True)
        folder = built / skill["name"]
        shutil.copytree(clone / skill["path"], folder, ignore=IGNORE)
        for name in ("LICENSE", "LICENSE-MIT", "NOTICE"):
            if (clone / name).is_file():
                shutil.copy(clone / name, folder / name)
        (folder / "SOURCE.md").write_text(
            f"# Source\n\n`{skill['name']}` is by {skill['author']}, not by the owner of this repository.\n\n"
            f"- Original: https://github.com/{repo}\n- Commit: {sha}\n- License: {entry['license']}, see LICENSE\n"
            "- Copied unchanged. This page and the license files next to it were added here.\n",
            encoding="utf-8",
        )
    if "--check" in sys.argv:
        ok = same(built, TARGET)
        print("OK: copies match their sources" if ok else "Copies differ. Run python3 scripts/sync_community.py")
        sys.exit(not ok)
    shutil.rmtree(TARGET, ignore_errors=True)
    shutil.copytree(built, TARGET)
print(f"Copied {len(config)} skills")
