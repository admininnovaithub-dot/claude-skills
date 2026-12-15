#!/usr/bin/env python3
"""List open requirements from a REQUIREMENTS.md table.

  open_reqs.py FILE            list items whose status is not LIVE
  open_reqs.py FILE --all      list everything with counts
  open_reqs.py FILE --next-id  print the next free REQ-nnn
Exit code 0 always when the file parses; 2 if the file is missing.
"""
import re, sys, pathlib

ORDER = ["TODO", "BUILT", "TESTED", "LIVE"]


def rows(text):
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and re.fullmatch(r"REQ-\d+", cells[0]):
            status = re.sub(r"[^A-Za-z]", "", cells[3]).upper()
            yield cells[0], cells[1], cells[2], status, (cells[4] if len(cells) > 4 else "")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__); return 2
    p = pathlib.Path(argv[0])
    if not p.exists():
        print(f"missing: {p}"); return 2
    data = list(rows(p.read_text(encoding="utf-8")))
    if "--next-id" in argv:
        n = max([int(r[0][4:]) for r in data] + [0]) + 1
        print(f"REQ-{n:03d}"); return 0
    show = data if "--all" in argv else [r for r in data if r[3] != "LIVE"]
    counts = {s: sum(1 for r in data if r[3] == s) for s in ORDER}
    unknown = [r[0] for r in data if r[3] not in ORDER]
    print(f"requirements: {len(data)} total, " + ", ".join(f"{k}={v}" for k, v in counts.items()))
    for rid, date, text, status, notes in show:
        print(f"  {rid} [{status or '?'}] {text}" + (f"  ({notes})" if notes else ""))
    if unknown:
        print("  unknown status on: " + ", ".join(unknown))
    if not show:
        print("  nothing open")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
