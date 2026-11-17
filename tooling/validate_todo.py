#!/usr/bin/env python3
"""Validate scratch/TODO.md goal structure. Exit 0 iff every goal block has
non-empty State (in the allowed set), Success =, Verify =, Trace =."""
import re, sys, pathlib

P = pathlib.Path(r"C:/Users/Snacky/AppData/Local/hermes/cache/scratch/TODO.md")
ALLOWED = {"DONE", "OPEN", "BLOCKED", "ABANDONED"}
KEYS = ("Success", "Verify", "Trace")

text = P.read_text(encoding="utf-8")
lines = text.splitlines()
blocks = []          # (title, [lines])
cur = None
for ln in lines:
    if ln.startswith("### "):
        cur = [ln]
        blocks.append(cur)
    elif cur is not None and ln.strip():
        cur.append(ln)

fails = 0
for title, blines in blocks:
    m = re.match(r"### \d*[A-Z]\d* — .+ `\[(\w+)\]`", title)
    if not m:
        print(f"FAIL {title!r}: no `[STATE]` suffix")
        fails += 1
        continue
    state = m.group(1)
    if state not in ALLOWED:
        print(f"FAIL {title!r}: bad state {state!r} (allowed {sorted(ALLOWED)})")
        fails += 1
        continue
    joined = "\n".join(blines)
    for key in KEYS:
        pat = re.compile(r"\*\*" + re.escape(key) + r" =\*\*\s*([^\n]+)")
        mm = pat.search(joined)
        if not mm or not mm.group(1).strip() or mm.group(1).strip().startswith(("(n/a)", "")) and key != "Success":
            print(f"FAIL {title!r}: missing/non-empty **{key} =**");
            fails += 1
            continue
        if key == "Success" and mm.group(1).strip() == "(n/a)":
            pass  # allowed for ABANDONED
    print(f"OK   {title}")

print(f"\n{len(blocks)} goals, {fails} failures")
sys.exit(1 if fails else 0)