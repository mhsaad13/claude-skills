#!/usr/bin/env python3
"""Check the repository: manifests, skill frontmatter, links and pins. Standard library only."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
names = [p["name"] for p in market["plugins"]]
check(len(names) == len(set(names)), "marketplace.json: duplicate names")
pack_page = (ROOT / "PACK.md").read_text(encoding="utf-8")
for plugin in market["plugins"]:
    source = plugin["source"]
    if isinstance(source, str):
        check((ROOT / source / ".claude-plugin/plugin.json").is_file(), f"{plugin['name']}: no plugin.json")
    else:
        check(re.fullmatch(r"[0-9a-f]{40}", source.get("sha", "")), f"{plugin['name']}: not pinned to a full commit")
        check(f"`{plugin['name']}`" in pack_page, f"{plugin['name']}: missing from PACK.md")

skills = sorted((ROOT / "plugins/saad-skills/skills").iterdir())
for folder in skills:
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    check(front, f"{folder.name}: no frontmatter")
    if not front:
        continue
    fields = dict(line.split(": ", 1) for line in front[1].splitlines() if ": " in line)
    check(fields.get("name") == folder.name, f"{folder.name}: name does not match the folder")
    check(0 < len(fields.get("description", "")) <= 1024, f"{folder.name}: description missing or over 1024 characters")
    check(len(text.splitlines()) <= 500, f"{folder.name}: SKILL.md is over 500 lines")

community = sorted((ROOT / "plugins/community-skills/skills").iterdir())
listed = {skill["name"] for skill in json.loads((ROOT / "scripts/community.json").read_text(encoding="utf-8"))}
check({folder.name for folder in community} == listed, "community-skills: folders and scripts/community.json differ")
for folder in community:
    for name in ("SKILL.md", "LICENSE", "SOURCE.md"):
        check((folder / name).is_file(), f"{folder.name}: no {name}")

for page in ROOT.rglob("*.md"):
    if ".git" in page.parts or "community-skills" in page.parts:
        continue
    for link in re.findall(r"\]\(([^)#\s]+)", page.read_text(encoding="utf-8")):
        if not re.match(r"[a-z]+:", link) and not link.startswith("../../"):
            check((page.parent / link).exists(), f"{page.relative_to(ROOT)}: broken link {link}")

print("\n".join(errors) or f"OK: {len(skills)} own skills, {len(community)} community skills, {len(names)} marketplace entries")
sys.exit(bool(errors))
