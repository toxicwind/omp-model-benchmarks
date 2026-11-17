#!/usr/bin/env python3
"""Generate diskaudit/todo.json from scratch/TODO.md (goal states for the live board)."""
import re, pathlib, json
P = pathlib.Path(r"C:/Users/Snacky/AppData/Local/hermes/cache/scratch/TODO.md")
OUT = pathlib.Path(r"C:/Users/Snacky/AppData/Local/hermes/cache/scratch/diskaudit/todo.json")
text = P.read_text(encoding="utf-8")
group = ""; goals = []
for ln in text.splitlines():
    m = re.match(r"## (.+?) —", ln)
    if m:
        group = m.group(1).strip(); continue
    m = re.match(r"### ([A-Z]\d+) — (.+?) `\[(\w+)\]`$", ln)
    if m:
        goals.append({"id": m.group(1), "title": m.group(2), "state": m.group(3),
                      "group": group, "success": "", "verify": ""})
        continue
    if goals:
        g = goals[-1]
        s = re.search(r"\*\*Success =\*\*\s*(.+)", ln)
        v = re.search(r"\*\*Verify =\*\*\s*(.+)", ln)
        if s: g["success"] = s.group(1).strip()
        if v: g["verify"] = v.group(1).strip()
OUT.write_text(json.dumps(goals, indent=1), encoding="utf-8")
print(f"{len(goals)} goals -> {OUT}")