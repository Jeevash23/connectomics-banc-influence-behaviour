#!/usr/bin/env python3
"""Check every file of this repository against the study's freeze and seal records and the release lists.

  python3 tools/verify_release.py              check everything, print a summary
  python3 tools/verify_release.py --list       also print the status of every pinned file
  python3 tools/verify_release.py --profiles   also require the 208 per-draw profile files of the release
                                               attachment, unpacked into results/predictors/nulls/
  python3 tools/verify_release.py --data DIR   also check the third-party inputs in DIR against data/MANIFEST.json

What it checks.
  1. The study's records agree with each other. freeze.json, outcomes/SEALED.sha256, outcomes/SEALED.json (if
     present), results/pushed-sha256.txt and results/s3_calibration/list-sha256.txt give one digest per file.
  2. Every pinned file is present and byte-identical to its recorded digest, or is listed in REDACTIONS.md as held
     back or as a redacted copy with the digest of the released copy.
  3. Every per-draw profile file present matches results/predictors/nulls_parquet_sha256.txt, and every draw has
     its JSON record.
  4. Every file listed in REDACTIONS.md as edited for the release has the released digest given there.
  5. SHA256SUMS matches every file it lists.
The exit status is 1 if there is any error. The script only reads files. Standard library only.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROW4 = re.compile(r"^\|\s*`([^`]+)`\s*\|.*\|\s*`([0-9a-f]{64})`\s*\|\s*`([0-9a-f]{64})`\s*\|\s*$")
ROW_HELD = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*`([0-9a-f]{64})`\s*\|.*\|\s*$")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def records(errors):
    pins = {}

    def put(path, digest, where):
        if path in pins and pins[path][0] != digest:
            errors.append(("RECORDS DISAGREE", f"{path} ({where})"))
        pins.setdefault(path, [digest, []])[1].append(where)

    for p, d in json.loads((ROOT / "freeze.json").read_text())["files"].items():
        put(p, d, "freeze.json")
    for line in (ROOT / "outcomes/SEALED.sha256").read_text().splitlines():
        d, p = line.split()
        put("outcomes/" + p, d, "SEALED.sha256")
    if (ROOT / "outcomes/SEALED.json").exists():
        for p, d in json.loads((ROOT / "outcomes/SEALED.json").read_text())["build_files_sha256"].items():
            put("outcomes/build/" + p, d, "SEALED.json")
    for line in (ROOT / "results/pushed-sha256.txt").read_text().splitlines():
        d, p = line.split()
        put(p[2:] if p.startswith("./") else p, d, "pushed-sha256.txt")
    d = (ROOT / "results/s3_calibration/list-sha256.txt").read_text().split()[0]
    put("results/s3_calibration/banc_calibration_types_mapped.txt", d, "list-sha256.txt")
    return pins


def redactions():
    sections, cur = {}, None
    for line in (ROOT / "REDACTIONS.md").read_text().splitlines():
        if line.startswith("## "):
            cur = line[3:].strip().lower()
            sections[cur] = []
        elif cur:
            sections[cur].append(line)
    held, redacted, edited = {}, {}, {}
    for line in sections.get("pinned files held back", []):
        m = ROW_HELD.match(line)
        if m:
            held[m.group(1)] = m.group(2)
    for line in sections.get("pinned files released as redacted copies", []):
        m = ROW4.match(line)
        if m:
            redacted[m.group(1)] = (m.group(2), m.group(3))
    for line in sections.get("files edited for release", []):
        m = ROW4.match(line)
        if m:
            edited[m.group(1)] = (m.group(2), m.group(3))
    return held, redacted, edited


def main():
    errors, counts, rows = [], {}, []

    def note(status, path):
        counts[status] = counts.get(status, 0) + 1
        rows.append((status, path))
        if status.startswith(("CHANGED", "MISSING", "UNLISTED")):
            errors.append((status, path))

    pins = records(errors)
    held, redacted, edited = redactions()
    for path in sorted(pins):
        digest = pins[path][0]
        p = ROOT / path
        if path in held:
            if held[path] != digest:
                note("CHANGED (held-back digest differs from the records)", path)
            elif p.exists():
                note("UNLISTED (listed as held back but present)", path)
            else:
                note("held back, listed in REDACTIONS.md", path)
        elif not p.exists():
            note("MISSING (pinned)", path)
        elif sha(p) == digest:
            note("pinned, byte-identical", path)
        elif path in redacted and redacted[path] == (digest, sha(p)):
            note("redacted copy, listed in REDACTIONS.md", path)
        else:
            note("CHANGED (pinned)", path)

    want_profiles = "--profiles" in sys.argv
    prof = {}
    for line in (ROOT / "results/predictors/nulls_parquet_sha256.txt").read_text().splitlines():
        d, p = line.split()
        prof["results/predictors/" + p] = d
    present = 0
    for path, d in sorted(prof.items()):
        p = ROOT / path
        if p.exists():
            present += 1
            note("profile file, digest matches" if sha(p) == d else "CHANGED (profile file)", path)
        if not (ROOT / path.replace(".parquet", ".json")).exists():
            note("MISSING (per-draw JSON record)", path.replace(".parquet", ".json"))
    if want_profiles and present != 208:
        errors.append(("MISSING", f"{208 - present} of the 208 attached profile files are not unpacked"))
    counts["profile files not present (208 are in the attachment, 192 were not kept)"] = len(prof) - present

    for path, (orig, rel) in sorted(edited.items()):
        p = ROOT / path
        note("edited for release, digest as listed" if p.exists() and sha(p) == rel else "CHANGED (edited file)", path)

    if "--data" in sys.argv:
        d = Path(sys.argv[sys.argv.index("--data") + 1])
        man = json.loads((ROOT / "data/MANIFEST.json").read_text())["files"]
        for name, e in sorted(man.items()):
            p = d / name
            if not p.exists():
                note("third-party input not present", name)
            else:
                note("third-party input, digest matches" if sha(p) == e["sha256"] else "CHANGED (third-party input)", name)

    n_sums, bad = 0, []
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        d, rel = line.split("  ", 1)
        n_sums += 1
        if not (ROOT / rel).exists() or sha(ROOT / rel) != d:
            bad.append(rel)

    if "--list" in sys.argv:
        for s, path in rows:
            if not s.startswith("profile"):
                print(f"{s:52s} {path}")
    print(f"files pinned by the study's records: {len(pins)}")
    for s in sorted(counts):
        print(f"  {s:56s} {counts[s]}")
    print(f"SHA256SUMS: {n_sums - len(bad)} of {n_sums} files match")
    for s, path in errors:
        print(f"ERROR {s}: {path}")
    for rel in bad:
        print(f"ERROR SHA256SUMS: {rel}")
    sys.exit(1 if errors or bad else 0)


if __name__ == "__main__":
    main()
