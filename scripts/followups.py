"""P5 follow-ups that PROTOCOL.md section 7 specifies outside analyse.py: the agreement check between the sealed
outcome table and the preliminary (unsealed) transcription, and the exploratory headless comparison.

Usage: python3 scripts/followups.py   writes results/followups.json

Agreement check. The preliminary transcription (notes/outcome-sources-survey-2026-10-18.md) gives one class per
line for the two screens it covers, not a primary class per unit, so the check compares the two transcriptions
record by record for those screens: Braun et al. 2024 (its section 1c "suggested P5 class" and the five lines
excluded for no phenotype in 1b) and Cande et al. 2018 Figure 6B (its section 2 table, single-type entries only).
The survey's wording is mapped to classes by the frozen dictionary (outcomes/EXTRACTION.md, section 4). Sealed
records are the `main` records of single-type lines in outcomes/lines.csv. Records the sealed table marks
`uncertain` are counted and left out of kappa.

S3 composition (descriptive). Which units S3 keeps and removes, by primary class, source and confidence, using
results/s3_calibration/banc_calibration_types_mapped.txt.

Headless comparison (descriptive). Units with a Braun et al. 2024 headless result: whether the top-scoring
eligible class of the measured influence equals the unit's primary class, for units whose behaviour persisted
without the brain against units whose behaviour was lost.
"""
import csv, json
from collections import Counter
from pathlib import Path

P5 = Path(__file__).resolve().parents[1]

SURVEY_BRAUN = {
    'DNp09': 'all_legs', 'aDN2': 'front_legs', 'MDN': 'all_legs', 'DNp42': 'all_legs', 'aDN1': 'front_legs',
    'DNa01': 'all_legs', 'DNb02': 'all_legs', 'DNa02': 'all_legs', 'oviDN': 'abdomen', 'DNg11': 'front_legs',
    'Mute': 'abdomen', 'DNg14': 'abdomen',
    'Web': 'none', 'DNp24': 'none', 'DNg30': 'none', 'DNb01': 'none', 'DNg16': 'none'}
_c = {
    'all_legs': ['DNa05', 'DNa07', 'DNa08', 'DNb05', 'DNb06', 'DNc02', 'DNg07', 'DNg09', 'DNg16', 'DNg25', 'DNg27',
                 'DNp01', 'DNp05', 'DNp16', 'DNp17', 'DNp18',            # fast locomotion
                 'DNb02', 'DNg03', 'DNg15',                               # slow locomotion
                 'DNa01', 'DNa02', 'DNb03', 'DNp04', 'DNp26', 'DNp28'],   # broad locomotion
    'front_legs': ['DNg01', 'DNg10', 'DNg13', 'DNg17', 'DNg26', 'DNp03', 'DNp06', 'DNp07', 'DNp15', 'DNp20',
                   'DNg12'],
    'still': ['DNb01', 'DNd02', 'DNp02', 'DNp09'],
    'wing_abdomen': ['DNg02', 'DNg11', 'DNg30', 'DNp10', 'DNp27', 'DNp29', 'pIP10'],
}
SURVEY_CANDE = {t: c for c, ts in _c.items() for t in ts}


def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n ** 2
    return po, (po - pe) / (1 - pe) if pe < 1 else float('nan')


def main():
    lines = list(csv.DictReader(open(P5 / 'outcomes/lines.csv')))
    out = {'agreement': {}}
    allpairs = []
    for src, survey in (('Braun2024', SURVEY_BRAUN), ('Cande2018', SURVEY_CANDE)):
        sealed = {r['dn_name']: r['class'] for r in lines
                  if r['source'] == src and r['role'] == 'main' and r['n_dn_types'] == '1'}
        both = sorted(set(sealed) & set(survey))
        unc = [t for t in both if sealed[t] == 'uncertain']
        pairs = [(survey[t], sealed[t]) for t in both if sealed[t] != 'uncertain']
        po, k = kappa(pairs)
        out['agreement'][src] = {
            'records_in_both': len(both), 'sealed_uncertain_left_out': len(unc), 'compared': len(pairs),
            'agree': sum(a == b for a, b in pairs), 'percent_agreement': po, 'kappa': k,
            'disagreements': [[t, survey[t], sealed[t]] for t in both if sealed[t] not in ('uncertain', survey[t])],
            'only_in_survey': sorted(set(survey) - set(sealed)), 'only_in_sealed': sorted(set(sealed) - set(survey))}
        allpairs += pairs
    po, k = kappa(allpairs)
    out['agreement']['pooled'] = {'compared': len(allpairs), 'agree': sum(a == b for a, b in allpairs),
                                  'percent_agreement': po, 'kappa': k}

    # headless comparison
    a = json.loads((P5 / 'results/analysis.json').read_text())
    elig = a['primary']['classes']
    scores = {r['']: r for r in csv.DictReader(open(P5 / 'results/unit_scores.csv'))}
    units = {r['unit']: r for r in csv.DictReader(open(P5 / 'outcomes/dn_outcomes.csv'))}
    groups = {'persisted': [], 'lost': []}
    for u, r in units.items():
        h = dict(x.split(':') for x in r['headless'].split(';') if ':' in x).get('Braun2024')
        if h not in groups or u not in scores or r['primary_class'] not in elig:
            continue
        s = scores[u]
        top = max(elig, key=lambda c: float(s[f'M:{c}']))
        groups[h].append({'unit': u, 'primary_class': r['primary_class'], 'top_class': top,
                          'correct': top == r['primary_class']})
    out['headless'] = {g: {'units': len(v), 'correct': sum(x['correct'] for x in v), 'detail': v}
                       for g, v in groups.items()}
    cal = set((P5 / 'results/s3_calibration/banc_calibration_types_mapped.txt').read_text().split())
    inc = [r for r in units.values() if r['primary_class'] != 'excluded']
    kept = [r for r in inc if not (set(r['banc_types'].split(';')) & cal)]
    removed = [r for r in inc if r not in kept]
    def desc(rs):
        return {'units': len(rs), 'by_class': dict(Counter(r['primary_class'] for r in rs)),
                'citing_cande': sum('Cande2018' in r['sources'] for r in rs),
                'cande_only': sum(r['sources'] == 'Cande2018' for r in rs),
                'high_confidence': sum(r['high_confidence'] == 'True' for r in rs),
                'units_list': sorted(r['unit'] for r in rs)}
    out['s3_composition'] = {'calibration_types': len(cal), 'kept': desc(kept), 'removed': desc(removed)}
    (P5 / 'results/followups.json').write_text(json.dumps(out, indent=1))
    print(json.dumps({'agreement': {k: {kk: vv for kk, vv in v.items() if kk in ('compared', 'agree', 'kappa')}
                                     for k, v in out['agreement'].items()},
                      'headless': {g: {k: v[k] for k in ('units', 'correct')} for g, v in out['headless'].items()}},
                     indent=1))


if __name__ == '__main__':
    main()
