#!/usr/bin/env python3
"""Compare an analysis.json written again from this repository with the published one, value by value.

  python3 tools/compare_analysis.py NEW.json [PUBLISHED.json]     (default published: results/analysis.json)

Without the 192 per-draw profile files that were not kept (draws 8 to 99 of N3 and all 100 draws of N4), the
frozen analysis sees 8 N3 draws and no N4 draw. Every value that does not involve N3 or N4 should then be identical,
the contrasts against N3 should differ, and those against N4 should be missing. This script prints how many values
fall in each group and lists any value outside N3 and N4 that differs. Exit status 1 if there is such a value.
Standard library only.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def flat(x, pre=""):
    if isinstance(x, dict):
        out = {}
        for k, v in x.items():
            out.update(flat(v, f"{pre}/{k}"))
        return out
    if isinstance(x, list):
        out = {}
        for i, v in enumerate(x):
            out.update(flat(v, f"{pre}[{i}]"))
        return out
    return {pre: x}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    new = flat(json.loads(Path(sys.argv[1]).read_text()))
    pub = flat(json.loads(Path(sys.argv[2] if len(sys.argv) > 2 else ROOT / "results/analysis.json").read_text()))
    groups = {}
    other_diff = []
    for k in sorted(set(new) | set(pub)):
        fam = "N3" if "/vs_N3" in k else "N4" if "/vs_N4" in k else "other"
        if k == "/outcome_file":
            fam = "other"
        state = "identical" if k in new and k in pub and new[k] == pub[k] else \
                "missing in the new file" if k not in new else "only in the new file" if k not in pub else "differs"
        groups.setdefault((fam, state), 0)
        groups[(fam, state)] += 1
        if fam == "other" and state != "identical":
            other_diff.append((k, pub.get(k), new.get(k)))
    for (fam, state), n in sorted(groups.items()):
        print(f"{'values involving ' + fam if fam != 'other' else 'values not involving N3 or N4':34s} {state:24s} {n}")
    for k, a, b in other_diff:
        print(f"DIFFERS {k}: published {a!r}, new {b!r}")
    sys.exit(1 if other_diff else 0)


if __name__ == "__main__":
    main()
