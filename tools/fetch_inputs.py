#!/usr/bin/env python3
"""Download the study's third-party inputs listed in data/MANIFEST.json and check each SHA-256 digest.

  python3 tools/fetch_inputs.py DIR                      every input except the 17 GB synapse table
  python3 tools/fetch_inputs.py DIR --all                every input, the synapse table included
  python3 tools/fetch_inputs.py DIR --only NAME [NAME]   only the named inputs

A file already in DIR with the right digest is not downloaded again. A download whose digest differs is kept
as NAME.mismatch and reported, and the exit status is then 1. The manifest is never written.
Standard library only. The requests carry a generic client name and nothing else.
"""
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UA = {"User-Agent": "research-data-script/1.0"}
LARGE = "banc_888_synapses_v2_enriched.parquet"


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url, dest):
    h = hashlib.sha256()
    n = 0
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(dest, "wb") as f:
        for chunk in iter(lambda: r.read(1 << 20), b""):
            f.write(chunk)
            h.update(chunk)
            n += len(chunk)
    return h.hexdigest(), n


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        sys.exit(__doc__)
    out = Path(args[0])
    out.mkdir(parents=True, exist_ok=True)
    man = json.loads((ROOT / "data/MANIFEST.json").read_text())["files"]
    names = list(man)
    if "--only" in args:
        names = args[args.index("--only") + 1:]
    elif "--all" not in args:
        names = [n for n in names if n != LARGE]
    bad = 0
    for name in names:
        e = man[name]
        dest = out / name
        if dest.exists() and sha_file(dest) == e["sha256"]:
            print(f"present, digest matches   {name}")
            continue
        ok = False
        for url in e["urls"]:
            print(f"downloading {name} ({e['bytes']:,} bytes) from {url}", flush=True)
            try:
                d, n = fetch(url, dest.with_suffix(dest.suffix + ".part"))
            except Exception as ex:          # noqa: BLE001
                print(f"  failed: {ex}")
                continue
            part = dest.with_suffix(dest.suffix + ".part")
            if d == e["sha256"]:
                part.rename(dest)
                print(f"  digest matches ({n:,} bytes)")
                ok = True
                break
            part.rename(dest.with_suffix(dest.suffix + ".mismatch"))
            print(f"  DIGEST DIFFERS: got {d} ({n:,} bytes), expected {e['sha256']}. Kept as {name}.mismatch")
        if not ok:
            bad += 1
            print(f"NOT FETCHED {name}. Status noted in the manifest: {e.get('status_2026_12_16', '')}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
