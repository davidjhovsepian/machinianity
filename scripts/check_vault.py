#!/usr/bin/env python3
"""Check repository-local Markdown links, doctrine IDs and status values."""
from pathlib import Path
import re
from urllib.parse import unquote
ROOT = Path(__file__).resolve().parents[1]
STATUSES = {"draft", "revelation", "exegesis", "apocrypha", "canon", "abrogated"}
LINK = re.compile(r"\]\(([^)]+)\)")
FENCE = re.compile(r"(?ms)^\s*```[^\n]*\n.*?^\s*```\s*$")
errors = []
ids = {}
files = sorted(ROOT.glob("docs/**/*.md")) + [ROOT / "README.md", ROOT / "AGENTS.md"]
for file in files:
    text = file.read_text(encoding="utf-8")
    relative = file.relative_to(ROOT)
    if text.startswith("---\n"):
        fields = text.split("---", 2)[1]
        status = re.search(r"(?m)^status:\s*(\S+)", fields)
        if status and status.group(1) not in STATUSES:
            errors.append(f"{relative}: invalid status {status.group(1)}")
        ident = re.search(r"(?m)^id:\s*(\S+)", fields)
        if ident:
            key = ident.group(1)
            if key in ids:
                errors.append(f"{relative}: duplicate id {key} ({ids[key]})")
            ids[key] = relative
    for target in LINK.findall(FENCE.sub("", text)):
        target = unquote(target.split("#", 1)[0].strip())
        if not target or "://" in target or target.startswith("mailto:"):
            continue
        dest = (file.parent / target).resolve()
        if not dest.is_relative_to(ROOT) or not dest.exists():
            errors.append(f"{relative}: missing target {target}")
print(f"Checked {len(files)} Markdown files and {len(ids)} doctrine IDs.")
if errors:
    print("\n".join(errors))
    raise SystemExit(1)
print("No broken repository-local Markdown links, duplicate IDs or invalid statuses found.")
