#!/usr/bin/env python3
"""Compare each pinned pack entry with its repository today. Needs git and Python, nothing else.

Fails when a repository or its pinned commit is gone, or when a license file changed since the pin.
Pins that are behind are only listed.
"""
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True, timeout=300).stdout


def check(pin):
    repo, sha = pin
    with tempfile.TemporaryDirectory() as folder:
        try:
            git("clone", "--quiet", "--bare", "--filter=blob:none", f"https://github.com/{repo}.git", folder)
            behind = int(git("-C", folder, "rev-list", "--count", f"{sha}..HEAD"))
            changed = git("-C", folder, "diff", "--no-renames", "--name-only", sha, "HEAD").splitlines()
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as error:
            reason = (getattr(error, "stderr", "") or "timed out").strip().splitlines()[-1]
            return repo, f"PROBLEM: {reason}"
    licenses = [f for f in changed if "/" not in f and f.upper().startswith(("LICENSE", "LICENCE", "COPYING"))]
    if licenses:
        return repo, f"PROBLEM: {', '.join(licenses)} changed since the pin, {behind} commits behind"
    return repo, f"pin is {behind} commits behind" if behind else "up to date"


market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
pins = {}
for plugin in market["plugins"]:
    source = plugin["source"]
    if isinstance(source, dict):
        pins[source.get("repo") or source["url"]] = source["sha"]

with ThreadPoolExecutor(4) as pool:
    results = list(pool.map(check, sorted(pins.items())))
print("| Repository | Status |\n|---|---|")
for repo, status in results:
    print(f"| {repo} | {status} |")
sys.exit(any("PROBLEM" in status for _, status in results))
