"""Build lines.csv and dn_outcomes.csv from extracted records, following EXTRACTION.md sections 3-6.
Usage: python3 -I build.py <scratch_dir> <outcomes_dir>
"""
import csv, sys, importlib.util, collections

scratch, outdir = sys.argv[1], sys.argv[2]

def load(name):
    s = importlib.util.spec_from_file_location(name, f"{scratch}/{name}.py")
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

mine = load("records_mine"); ag = load("records_agents"); mt = load("matching")
COLS = mine.COLS
records = mine.R + ag.R
for r in records:
    assert set(r) == set(COLS), (r["source"], set(r) ^ set(COLS))

INCLUDED = ["all_legs", "front_legs", "hind_legs", "wings", "takeoff", "abdomen", "neck"]
EXCLUDED = ["still", "proboscis", "none", "other"]
SCREENS = {"Braun2024", "Cande2018", "Namiki2022"}
FREE = {"free"}
VALID_CLASS = set(INCLUDED + EXCLUDED + ["wing_abdomen", "uncertain"])
for r in records:
    assert r["class"] in VALID_CLASS, r
    assert r["prep"] in {"free", "ball", "flight", "headless", ""}, r
    assert r["role"] in {"main", "secondary", "weak"}, r
    assert r["access"] in {"full_text", "abstract_only"}, r
    assert len(r["behaviour_text"].split()) <= 15, r["behaviour_text"]

# ---- lines.csv ----
order = {s: i for i, s in enumerate(dict.fromkeys(r["source"] for r in records))}
with open(f"{outdir}/lines.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=COLS); w.writeheader()
    for r in records: w.writerow(r)

# ---- units ----
def unit_of(dn):
    return mt.UNIT_ALIAS.get(dn, dn)

single = [r for r in records if r["n_dn_types"] == "1"]
by_unit = collections.defaultdict(list)
for r in single:
    by_unit[unit_of(r["dn_name"])].append(r)

# Cande wing_abdomen resolution from the same source's text (section 5, step 5)
CANDE_TEXT_RESOLVE = mt.CANDE_TEXT_RESOLVE

def source_votes(recs):
    """One vote per source per preparation group (free / restricted).
    Returns list of (source, group, class_or_ambiguous, preps, controls)."""
    votes = []
    by_sg = collections.defaultdict(list)
    for r in recs:
        if r["role"] != "main" or r["class"] == "uncertain":
            continue
        g = "free" if r["prep"] in FREE else "restricted"
        by_sg[(r["source"], g)].append(r)
    for (src, g), rs in by_sg.items():
        per_line = collections.defaultdict(set)
        for r in rs:
            c = r["class"]
            if src == "Cande2018" and c == "wing_abdomen":
                c = CANDE_TEXT_RESOLVE.get(unit_of(r["dn_name"]), c)
            per_line[r["line"]].add(c)
        line_cls = []
        for ln, cs in per_line.items():
            line_cls.append(cs.pop() if len(cs) == 1 else "ambiguous")
        cnt = collections.Counter(line_cls).most_common()
        if len(cnt) > 1 and cnt[0][1] == cnt[1][1]:
            vote = "ambiguous"
        else:
            vote = cnt[0][0]
        votes.append(dict(source=src, group=g, vote=vote, preps=sorted({r["prep"] for r in rs}),
                          controls=sorted({c for r in rs if r["class"] == vote for c in r["control"].split(";")})))
    return votes

def decide(votes):
    """Apply steps 3-4 to included-class votes. Returns (primary, group, tie_conflict)."""
    for g in ("free", "restricted"):
        vs = [v for v in votes if v["group"] == g and v["vote"] in INCLUDED]
        if not vs:
            continue
        cnt = collections.Counter(v["vote"] for v in vs)
        top = max(cnt.values())
        tied = [c for c, n in cnt.items() if n == top]
        if len(tied) == 1:
            return tied[0], g, False
        # tie: a single-type study outranks a screen
        with_study = [c for c in tied if any(v["vote"] == c and v["source"] not in SCREENS for v in vs)]
        if len(with_study) == 1:
            return with_study[0], g, False
        return None, g, True
    return None, None, False

rows = []
for unit in sorted(by_unit, key=str.lower):
    recs = by_unit[unit]
    votes = source_votes(recs)
    # step 5: resolve remaining wing_abdomen votes by another source's wings/abdomen/hind_legs vote
    other_specific = {v["vote"] for v in votes if v["vote"] in ("wings", "abdomen", "hind_legs")}
    for v in votes:
        if v["vote"] == "wing_abdomen":
            others = {x["vote"] for x in votes if x is not v and x["source"] != v["source"] and x["vote"] in ("wings", "abdomen", "hind_legs")}
            if len(others) == 1:
                v["vote"] = others.pop(); v["resolved_from"] = "wing_abdomen"
    primary, group, tie_conflict = decide(votes)
    included_votes = {v["vote"] for v in votes if v["vote"] in INCLUDED}
    excluded_votes = {v["vote"] for v in votes if v["vote"] in EXCLUDED}
    ambiguous_votes = [v for v in votes if v["vote"] in ("ambiguous", "wing_abdomen")]
    conflict = tie_conflict or (primary is not None and (len(included_votes) > 1 or bool(excluded_votes)))
    reasons = []
    if primary is None:
        if tie_conflict:
            reasons.append("conflict")
        elif ambiguous_votes and not included_votes:
            reasons.append("ambiguous")
        elif excluded_votes:
            reasons.append("no_included_class")
        else:
            reasons.append("uncertain_only")
    m = mt.MATCH.get(unit)
    if m is None:
        raise SystemExit(f"no matching entry for unit {unit}")
    banc, method, conf = m
    if conf != "high" or not banc:
        reasons.append("no_banc_match")
    # classes_any: included classes reported as main or secondary by any source (single-type lines)
    cany = set()
    for r in recs:
        if r["role"] in ("main", "secondary") and r["class"] in INCLUDED:
            cany.add(r["class"])
    for v in votes:
        if v["vote"] in INCLUDED:
            cany.add(v["vote"])
    supporters = [v for v in votes if v["vote"] == primary] if primary else []
    sup_sources = {v["source"] for v in supporters}
    hc = False
    if primary:
        if len(sup_sources) >= 2 and not conflict:
            hc = True
        for v in supporters:
            if v["source"] not in SCREENS and v["group"] == "free" and set(v["controls"]) & {"no_gal4", "empty_split"}:
                hc = True
    ng = bool(primary) and any(set(v["controls"]) & {"no_gal4", "empty_split"} for v in supporters)
    hl = sorted({f'{r["source"]}:{r["headless"]}' for r in recs if r["headless"] and r["source"] in ("Braun2024", "Feng2020") and r["role"] == "main"})
    srcs = sorted({r["source"] for r in recs}, key=lambda s: order[s])
    excluded = bool(reasons)
    rows.append(dict(
        unit=unit, banc_types=banc, match_method=method, match_confidence=conf,
        primary_class=("excluded" if excluded else primary),
        classes_any=";".join(c for c in INCLUDED if c in cany),
        sources=";".join(srcs), n_sources=len(srcs),
        prep_of_primary=(";".join(sorted({p for v in supporters for p in v["preps"] if (v["group"] == group)})) if primary and not excluded else ""),
        conflict=str(bool(conflict)), high_confidence=str(hc and not excluded), no_gal4_control=str(ng and not excluded),
        headless=";".join(hl), exclusion_reason=";".join(reasons),
        _primary_unexcluded=primary or "", _votes="; ".join(f'{v["source"]}[{v["group"]}]={v["vote"]}' + ("(from wing_abdomen)" if v.get("resolved_from") else "") for v in votes),
    ))

OUT = ["unit", "banc_types", "match_method", "match_confidence", "primary_class", "classes_any", "sources", "n_sources",
       "prep_of_primary", "conflict", "high_confidence", "no_gal4_control", "headless", "exclusion_reason"]
with open(f"{outdir}/dn_outcomes.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=OUT, extrasaction="ignore"); w.writeheader()
    for r in rows: w.writerow(r)
with open(f"{scratch}/votes_debug.tsv", "w") as f:
    for r in rows:
        f.write("\t".join([r["unit"], r["primary_class"], r["_primary_unexcluded"], r["exclusion_reason"], r["conflict"], r["_votes"]]) + "\n")

pc = collections.Counter(r["primary_class"] for r in rows)
inc = {c: pc.get(c, 0) for c in INCLUDED}
measurable = sum(inc.values())
g4 = measurable >= 20 and sum(1 for c in INCLUDED if inc[c] >= 3) >= 3
excl = collections.Counter(r["exclusion_reason"] for r in rows if r["primary_class"] == "excluded")
print("records", len(records), "units", len(rows))
print("primary class counts", inc, "excluded", pc.get("excluded", 0))
print("exclusion reasons", dict(excl))
print("G4 met:", g4, "measurable units:", measurable)
