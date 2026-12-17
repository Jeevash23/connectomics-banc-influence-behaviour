"""Post hoc descriptive counts of Study 2 (this repository).

The merged paper's copy (version 8) of the study's paper/posthoc_v2.py (16 December 2026), with its paths set for
this repository. It reads the study's files and writes posthoc/posthoc_study2.json. The study's own output of the
same script, posthoc_v2.json, is byte-identical to that file.

Nothing here reruns the study or changes a study file. Every value is a count or an AUROC computed from files that
were sealed or saved before this script was written:
  outcomes/dn_outcomes.csv, outcomes/lines.csv and outcomes/build/votes_debug.tsv (the build's per-source votes,
  whose SHA-256 is recorded in outcomes/SEALED.json), results/unit_scores.csv, results/analysis.json,
  results/s3_calibration/analysis.json and banc_calibration_types_mapped.txt, and results/followups.json.
Output: posthoc/posthoc_study2.json. Every number taken from it is labelled post hoc in
the manuscript.

Usage: python3 -I -B posthoc/posthoc_study2.py      standard library only
"""
import csv, hashlib, json
from pathlib import Path

PAPER = Path(__file__).resolve().parent   # posthoc/
STUDY = PAPER.parent                       # the top of the repository
R = STUDY / 'results'
O = STUDY / 'outcomes'
INCLUDED = {'all_legs', 'front_legs', 'hind_legs', 'wings', 'takeoff', 'abdomen', 'neck'}
EXCLUDED_VOTES = {'none', 'still', 'proboscis', 'other'}

SEALED = json.loads((O / 'SEALED.json').read_text())
votes_path = O / 'build' / 'votes_debug.tsv'
assert hashlib.sha256(votes_path.read_bytes()).hexdigest() == SEALED['build_files_sha256']['votes_debug.tsv'], \
    'votes_debug.tsv does not match its sealed digest'

UNITS = {u['unit']: u for u in csv.DictReader(open(O / 'dn_outcomes.csv'))}
INC = {k: u for k, u in UNITS.items() if u['primary_class'] != 'excluded'}
LINES = list(csv.DictReader(open(O / 'lines.csv')))
A = json.loads((R / 'analysis.json').read_text())
A3 = json.loads((R / 's3_calibration' / 'analysis.json').read_text())
FU = json.loads((R / 'followups.json').read_text())
P = A['primary']
cal = set((R / 's3_calibration' / 'banc_calibration_types_mapped.txt').read_text().split())


def removed_by_s3(u):
    return bool(set(u['banc_types'].split(';')) & cal)


KEPT = sorted(k for k, u in INC.items() if not removed_by_s3(u))
REMOVED = sorted(k for k, u in INC.items() if removed_by_s3(u))
assert KEPT == FU['s3_composition']['kept']['units_list'] and REMOVED == FU['s3_composition']['removed']['units_list']

# ------------------------------------------------------------------ per-source votes, as the sealed build recorded them
VOTES = {}
for row in csv.reader(open(votes_path), delimiter='\t'):
    unit, primary, any_, reason, conflict, votes = row
    vs = []
    for v in filter(None, (x.strip() for x in votes.split(';'))):
        src_prep, cls = v.split('=')
        src, prep = src_prep.rstrip(']').split('[')
        vs.append((src, prep, cls.replace('(from wing_abdomen)', '')))
    VOTES[unit] = vs
    if unit in INC:
        assert INC[unit]['primary_class'] == primary and INC[unit]['conflict'] == conflict, unit


def supporting(unit):
    """Sources whose vote is the unit's primary class."""
    return sorted({s for s, _, c in VOTES[unit] if c == INC[unit]['primary_class']})


support = {k: supporting(k) for k in INC}
cande_alone = sorted(k for k in INC if support[k] == ['Cande2018'])
listed_cande_only = sorted(k for k in INC if INC[k]['sources'] == 'Cande2018')
assert set(listed_cande_only) <= set(cande_alone)
assert len(INC) - len(listed_cande_only) == A['secondary']['S6_without_cande']['units'], 'S6 does not remove these units'


def other_sources(k):
    """For a unit voted only by Cande et al., what the other listed sources contributed."""
    out = {}
    voted = {s: c for s, _, c in VOTES[k] if s != 'Cande2018'}
    for s in INC[k]['sources'].split(';'):
        if s == 'Cande2018':
            continue
        out[s] = voted.get(s, 'no vote (records uncertain or not single-type main)')
    return out


cande_alone_detail = {k: other_sources(k) for k in cande_alone}
with_other = [k for k in cande_alone if k not in listed_cande_only]
namiki_other = [k for k in with_other if 'Namiki2022' in cande_alone_detail[k]]
namiki_none_or_uncertain = [k for k in namiki_other if cande_alone_detail[k]['Namiki2022'] in
                            ('none', 'no vote (records uncertain or not single-type main)')]
other_no_effect = [k for k in with_other if all(v == 'none' or v.startswith('no vote') for v in cande_alone_detail[k].values())]
# the rest had a competing included class; check that each competing vote came from a restricted preparation while
# Cande et al.'s vote came from freely moving flies, so the rules' preparation order settled it
other_outranked = []
for k in with_other:
    if k in other_no_effect:
        continue
    cande_free = any(s == 'Cande2018' and p == 'free' for s, p, _ in VOTES[k])
    rivals = [(s, p) for s, p, c in VOTES[k] if s != 'Cande2018' and c in INCLUDED and c != INC[k]['primary_class']]
    if cande_free and rivals and all(p == 'restricted' for _, p in rivals):
        other_outranked.append(k)
kept_cande_alone = [k for k in cande_alone if k in KEPT]
kept_not_cande = {k: support[k] for k in KEPT if k not in cande_alone}

# ------------------------------------------------------------------ conflict flags
conf_units = sorted(k for k, u in INC.items() if u['conflict'] == 'True')
kinds = {'competing_included_class': [], 'still_vote': [], 'no_effect_only': []}
no_effect_sources = {}
for k in conf_units:
    others = [(s, c) for s, _, c in VOTES[k] if c != INC[k]['primary_class']]
    classes = {c for _, c in others}
    if classes & INCLUDED:
        kinds['competing_included_class'].append(k)
    elif 'still' in classes:
        kinds['still_vote'].append(k)
    else:
        assert classes <= {'none'}, (k, classes)
        kinds['no_effect_only'].append(k)
        no_effect_sources[k] = sorted({s for s, c in others})
assert sum(len(v) for v in kinds.values()) == len(conf_units) == SEALED['n_conflict_among_measurable']
namiki_text = sorted({r['behaviour_text'] for r in LINES if r['source'] == 'Namiki2022' and r['class'] == 'none'})
no_effect_namiki = [k for k, s in no_effect_sources.items() if 'Namiki2022' in s]

# ------------------------------------------------------------------ AUROCs from the saved unit scores
SC = {r['']: r for r in csv.DictReader(open(R / 'unit_scores.csv'))}
assert set(SC) == set(INC)


def auroc(pos, neg):
    return sum((p > n) + 0.5 * (p == n) for p in pos for n in neg) / (len(pos) * len(neg))


def score(units, c):
    return [float(SC[u][f'M:{c}']) for u in units]


two = {}
for c in A3['secondary']['S3_without_banc_calibration_types']['classes']:
    pos = [u for u in INC if INC[u]['primary_class'] == c]
    neg = [u for u in INC if INC[u]['primary_class'] != c]
    full = auroc(score(pos, c), score(neg, c))
    assert round(full, 4) == P['measured']['per_class'][c]
    kp = [u for u in pos if u in KEPT]
    rp = [u for u in pos if u in REMOVED]
    two[c] = {'all_units': full, 'n_pos': len(pos), 'n_neg': len(neg),
              'kept_positives_vs_all_negatives': auroc(score(kp, c), score(neg, c)), 'n_kept_pos': len(kp),
              'removed_positives_vs_all_negatives': auroc(score(rp, c), score(neg, c)), 'n_removed_pos': len(rp)}
two_mean = sum(v['all_units'] for v in two.values()) / len(two)

# ------------------------------------------------------------------ a worked example
CLS = P['classes']


def example(u):
    s = {c: float(SC[u][f'M:{c}']) for c in CLS}
    top = max(s, key=s.get)
    c = INC[u]['primary_class']
    rank = 1 + sum(float(SC[v][f'M:{c}']) > s[c] for v in INC)
    return {'primary_class': c, 'class_scores': s, 'top_class': top, 'rank_on_own_class': rank, 'of': len(INC)}


# ------------------------------------------------------------------ the less certain S3 name match
alt = {'DNa08': {'primary_class': INC['DNa08']['primary_class'], 'kept_by_s3': 'DNa08' in KEPT},
       'aSP22': {'primary_class': INC['aSP22']['primary_class'], 'kept_by_s3': 'aSP22' in KEPT}}
kept_abdomen_alt = sum(INC[k]['primary_class'] == 'abdomen' for k in KEPT) + 1
kept_all_legs_alt = sum(INC[k]['primary_class'] == 'all_legs' for k in KEPT) - 1

ag = FU['agreement']
in_both = ag['Braun2024']['records_in_both'] + ag['Cande2018']['records_in_both']
c4 = P['vs_N4']
out = {
    'note': 'Post hoc descriptive counts for manuscript version 2, 16 December 2026. Not part of the frozen protocol.',
    'two_classes_all_units': {'per_class': {c: v['all_units'] for c, v in two.items()}, 'macro': two_mean},
    's3_fixed_negatives': two,
    'cande_vote_alone': {
        'units': len(cande_alone), 'list': cande_alone,
        'listed_source_cande_only': len(listed_cande_only), 'listed_list': listed_cande_only,
        'with_other_listed_sources': len(with_other),
        'others_no_effect_or_no_vote': len(other_no_effect),
        'others_outranked_by_free_cande': len(other_outranked), 'outranked_list': other_outranked,
        'other_source_namiki': len(namiki_other),'namiki_no_effect_or_no_vote': len(namiki_none_or_uncertain),
        'detail': cande_alone_detail,
        'kept_by_s3': len(kept_cande_alone), 'kept_list': kept_cande_alone,
        'kept_not_cande_alone': kept_not_cande, 'removed_by_s3': len(cande_alone) - len(kept_cande_alone)},
    'conflict': {'units': len(conf_units), **{k: len(v) for k, v in kinds.items()},
                 'lists': kinds, 'no_effect_sources': no_effect_sources,
                 'no_effect_only_from_namiki': len(no_effect_namiki), 'namiki_no_effect_text': namiki_text},
    'match_methods': {m: sum(u['match_method'] == m for u in INC.values()) for m in ('exact', 'synonym', 'family')},
    'family_units': sorted(k for k, u in INC.items() if u['match_method'] == 'family'),
    'agreement': {'records_in_both': in_both, 'compared': ag['pooled']['compared'],
                  'sealed_uncertain_left_out': ag['Cande2018']['sealed_uncertain_left_out'],
                  'share_agreeing_of_all': ag['pooled']['agree'] / in_both},
    's3_alternative_match': {'units': alt, 'kept_abdomen_units_under_alternative': kept_abdomen_alt,
                             'kept_all_legs_units_under_alternative': kept_all_legs_alt},
    's3_abdomen': {'abdomen_units': A['class_counts']['abdomen'],
                   'removed': FU['s3_composition']['removed']['by_class']['abdomen']},
    'n4_share_of_above_chance_kept': (c4['null_mean'] - 0.5) / (P['measured']['macro_auroc'] - 0.5),
    'worked_example': {u: example(u) for u in ('oviDN', 'MDN')},
}
(PAPER / 'posthoc_study2.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps({k: v for k, v in out.items() if k not in ('cande_vote_alone', 'conflict')}, indent=1))
print('cande alone', len(cande_alone), 'listed Cande only', len(listed_cande_only), 'kept', len(kept_cande_alone),
      'with other', len(with_other), 'namiki other', len(namiki_other), 'namiki none/no vote', len(namiki_none_or_uncertain))
print('kept not Cande alone', kept_not_cande)
print('conflict', {k: len(v) for k, v in kinds.items()}, 'no-effect from Namiki', len(no_effect_namiki))
