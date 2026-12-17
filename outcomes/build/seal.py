"""Write SEALED.json next to SEALED.sha256 (EXTRACTION.md section 7, step 2).
Usage: python3 -I seal.py <outcomes_dir>
"""
import csv, json, sys, collections, datetime, hashlib, os

d = sys.argv[1]
rows = list(csv.DictReader(open(os.path.join(d, "dn_outcomes.csv"))))
lines = list(csv.DictReader(open(os.path.join(d, "lines.csv"))))
INCLUDED = ["all_legs", "front_legs", "hind_legs", "wings", "takeoff", "abdomen", "neck"]
pc = collections.Counter(r["primary_class"] for r in rows)
counts = {c: pc.get(c, 0) for c in INCLUDED}
measurable = sum(counts.values())
classes_ge3 = [c for c in INCLUDED if counts[c] >= 3]
excl = collections.Counter(r["exclusion_reason"] for r in rows if r["primary_class"] == "excluded")
digests = {}
for ln in open(os.path.join(d, "SEALED.sha256")):
    h, name = ln.split()
    digests[name] = h
    assert hashlib.sha256(open(os.path.join(d, name), "rb").read()).hexdigest() == h, name
build_dir = os.path.join(d, "build")
build_digests = {n: hashlib.sha256(open(os.path.join(build_dir, n), "rb").read()).hexdigest()
                 for n in sorted(os.listdir(build_dir)) if n != "seal.py" and os.path.isfile(os.path.join(build_dir, n))}
out = {
    "sealed_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
    "sealed_by": "P5 blind outcome extractor (separate session; no wiring or influence data seen)",
    "files_sha256": digests,
    "build_files_sha256": build_digests,
    "note": "Section 7 seal covers lines.csv, dn_outcomes.csv and EXTRACTION-LOG.md (SEALED.sha256). build/ holds the records and scripts that produced the two tables.",
    "n_records_lines_csv": len(lines),
    "n_sources": len({r["source"] for r in lines}),
    "n_units": len(rows),
    "primary_class_counts": counts,
    "n_measurable_units": measurable,
    "n_excluded_units": pc.get("excluded", 0),
    "exclusion_reasons": dict(sorted(excl.items())),
    "n_high_confidence": sum(1 for r in rows if r["primary_class"] != "excluded" and r["high_confidence"] == "True"),
    "n_conflict_among_measurable": sum(1 for r in rows if r["primary_class"] != "excluded" and r["conflict"] == "True"),
    "gate_G4": {"rule": ">=20 measurable labelled units and >=3 classes with >=3 units each",
                "measurable_units": measurable, "classes_with_3plus": classes_ge3,
                "met": measurable >= 20 and len(classes_ge3) >= 3},
}
json.dump(out, open(os.path.join(d, "SEALED.json"), "w"), indent=2)
print(json.dumps(out, indent=2))
