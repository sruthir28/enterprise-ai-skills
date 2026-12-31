#!/usr/bin/env python3
"""Turn a decision (JSON) into an interactive board (one HTML file).

Usage: python3 build_board.py decision.json decision-board.html

Checks the data first and lists every problem. Standard library only.
"""

import json
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "board-template.html"
SLOT = "__BOARD_DATA__"


def is_number(value, low, high):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and low <= value <= high


def check(data):
    """Return a list of problems. An empty list means the data is ready."""
    if not isinstance(data, dict):
        return ["the file must hold one JSON object"]
    problems = [f"'{key}' is missing" for key in ("title", "context", "complication") if not data.get(key)]
    criteria, options = data.get("criteria") or [], data.get("options") or []
    if not 2 <= len(criteria) <= 5:
        problems.append(f"use 2 to 5 criteria, not {len(criteria)}")
    if not 2 <= len(options) <= 4:
        problems.append(f"use 2 to 4 options, not {len(options)}")
    for label, items in (("criteria", criteria), ("options", options)):
        ids = [item.get("id") for item in items]
        if not all(ids) or len(set(ids)) != len(ids):
            problems.append(f"every item in {label} needs its own id")
    for c in criteria:
        who = f"criterion '{c.get('id')}'"
        problems += [f"{who}: '{key}' is missing" for key in ("name", "hint") if not c.get(key)]
        if not is_number(c.get("weight"), 0, 10):
            problems.append(f"{who}: weight must be 0 to 10")
    if criteria and not any(c.get("weight") for c in criteria):
        problems.append("at least one weight must be above 0")
    for o in options:
        who = f"option '{o.get('id')}'"
        needed = ("name", "summary", "tradeoff", "memoTitle", "case", "ask")
        problems += [f"{who}: '{key}' is missing" for key in needed if not o.get(key)]
        for c in criteria:
            if not is_number((o.get("scores") or {}).get(c.get("id")), 1, 10):
                problems.append(f"{who}: score for '{c.get('id')}' must be 1 to 10")
            if not (o.get("reasons") or {}).get(c.get("id")):
                problems.append(f"{who}: reason for the '{c.get('id')}' score is missing")
        risks = o.get("risks") or []
        if not 1 <= len(risks) <= 3 or not all(r.get("risk") and r.get("mitigation") for r in risks):
            problems.append(f"{who}: give 1 to 3 risks, each with a mitigation")
    return problems


def render(data):
    """Put the data into the template, safe to sit inside a script tag."""
    return TEMPLATE.read_text(encoding="utf-8").replace(
        SLOT, json.dumps(data, ensure_ascii=False, indent=1).replace("<", "\\u003c"), 1
    )


def main(args):
    if len(args) != 2:
        print(__doc__)
        return 2
    data = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    problems = check(data)
    if problems:
        print("Fix these first:\n" + "\n".join(f"- {p}" for p in problems))
        return 1
    Path(args[1]).write_text(render(data), encoding="utf-8")
    print(f"Wrote {args[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
