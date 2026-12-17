"""Check that every number in REPORT.md comes from P5's saved outputs, or is a stated protocol constant or date.

Usage: python3 scripts/check_report.py     exits 1 and lists any number it cannot trace.
Numbers are rebuilt from results/analysis.json, results/s3_calibration/analysis.json, results/followups.json,
results/predictors/run.json, results/predictors/nulls/*.json, outcomes/SEALED.json, outcomes/dn_outcomes.csv,
pilot/out/pilot.json, pilot/out/pilot2.json and results/aws_costs.json. Two pilot costs are stated constants, taken
from the study's status notes, which are not released.
"""
import csv, json, re, sys
from pathlib import Path

P5 = Path(__file__).resolve().parents[1]
R = P5 / 'results'
ok = set()


def f3(x):
    return f'{x:.3f}'


def signed(x):
    return ('+' if x >= 0 else '−') + f'{abs(x):.3f}'


def add(*xs):
    ok.update(str(x) for x in xs)


def add_summary(s):
    add(f3(s['macro_auroc']), *[f3(c) for c in s['ci95']])
    if 'balanced_accuracy' in s:
        add(f3(s['balanced_accuracy']))
    for v in s.get('per_class', {}).values():
        if v is not None and v == v:
            add(f3(v))


def add_contrast(c):
    add(signed(c['estimate']), f3(c['estimate']), *[signed(x) for x in c['ci95']], *[f3(x) for x in c['ci95']])
    for k in ('draws', 'draws_at_or_above_measured'):
        if k in c:
            add(c[k])
    for k in ('null_min', 'null_mean', 'null_max'):
        if k in c:
            add(f3(c[k]))


def add_endpoints(E):
    add(E['units'], len(E['classes']))
    add_summary(E['measured'])
    add(f"{E['chance']['p_one_sided']:.4f}", E['chance']['permutations'])
    for k, v in E.items():
        if k.startswith('vs_'):
            add_contrast(v)
        if k.endswith('_alone'):
            add_summary(v)


for path in (R / 'analysis.json', R / 's3_calibration' / 'analysis.json'):
    if not path.exists():
        continue
    a = json.loads(path.read_text())
    add(a['units_in_table'], a['labelled_measurable_units'], *a['class_counts'].values(), len(a['eligible_classes']))
    add_endpoints(a['primary'])
    for k, v in a['secondary'].items():
        if 'macro_auroc' in v:
            add(len(v['classes'])); add_summary(v)
        if 'measured' in v:
            add(v['units'], len(v['classes'])); add_summary(v['measured'])
            for kk, vv in v.items():
                if kk.startswith('vs_'):
                    add_contrast(vv)
            if 'chance' in v:
                add_endpoints(v)
        if 'units' in v:
            add(v['units'])

fu = json.loads((R / 'followups.json').read_text())
for k, v in fu['agreement'].items():
    for kk in ('records_in_both', 'sealed_uncertain_left_out', 'compared', 'agree'):
        if kk in v:
            add(v[kk])
    add(f"{v['kappa']:.2f}", f"{100 * v['percent_agreement']:.0f}%", len(v.get('disagreements', [])))
for v in fu['headless'].values():
    add(v['units'], v['correct'])

run = json.loads((R / 'predictors' / 'run.json').read_text())
SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
def sci(x):
    m, e = f'{x:.1e}'.split('e')
    return f"{m}×10⁻{str(abs(int(e))).translate(SUP)}"
add(f'{run["seeds"]:,}', run['seeds'], sci(run['gate_G2']['max_abs_diff_adjusted']))
recs = [json.loads(p.read_text()) for p in (R / 'predictors' / 'nulls').glob('*.json')]
add(len(recs), len(run.get('gate_G3_failed_draws', [])))
for fam in ('N1', 'N2', 'N3', 'N4'):
    lam = [r['lambda_max'] for r in recs if r['family'] == fam]
    if lam:
        add(f'{min(lam):.2f}', f'{max(lam):.2f}')
    pr = [r['check']['pairs_retained'] for r in recs if r['family'] == fam]
    if pr:
        add(*[f'{100 * x:.1f}%'.replace('100.0%', '100%') for x in (min(pr), max(pr), sum(pr) / len(pr))])

sealed = json.loads((P5 / 'outcomes' / 'SEALED.json').read_text())
add(sealed['n_records_lines_csv'], sealed['n_sources'], sealed['n_units'], sealed['n_measurable_units'],
    sealed['n_excluded_units'], sealed['n_high_confidence'], sealed['n_conflict_among_measurable'],
    *sealed['primary_class_counts'].values(), *sealed['exclusion_reasons'].values())
units = list(csv.DictReader(open(P5 / 'outcomes' / 'dn_outcomes.csv')))
inc = [u for u in units if u['primary_class'] != 'excluded']
add(sum(u['no_gal4_control'] == 'True' for u in inc), sum(u['high_confidence'] == 'True' for u in inc))

add(len(list((R / 'predictors' / 'nulls').glob('*.parquet'))))
s3c = fu['s3_composition']
add(s3c['calibration_types'], *[s3c[k][kk] for k in ('kept', 'removed') for kk in ('units', 'citing_cande', 'cande_only', 'high_confidence')])
add(len((R / 's3_calibration' / 'banc_calibration_types.txt').read_text().split()))
add(len(json.loads((P5 / 'freeze.json').read_text())['files']))
cost = json.loads((R / 'aws_costs.json').read_text())
for m in cost['machines'].values():
    add(m['hours'], f"{m['cost_usd']:.3f}")
add(f"{cost['p5_total_usd']:.3f}", cost['laptop_download_primary_run_mb'], cost['null_profile_files_left_on_box'],
    cost['null_profile_files_left_on_box_mb'])

p1 = json.loads((P5 / 'pilot' / 'out' / 'pilot.json').read_text())
add(f"{p1['wiring']['edges_count_ge5']:,}", f"{p1['wiring']['neurons_in_W']:,}")
p2 = json.loads((P5 / 'pilot' / 'out' / 'pilot2.json').read_text())
add(f"{p2['full_null_recomputation']['total_s']:.1f}")

# Stated constants: protocol settings (PROTOCOL.md sections 3-9), dates, times, costs from the study's status notes, citations.
CONSTANTS = {
    '0', '0.5', '0.55', '0.05', '1', '2', '3', '4', '5', '6', '7', '10', '20', '24', '99', '100', '400', '477', '478',
    '10,000', '95%', '2018', '2022', '2024', '2025', '2026', '0–99', '1.4×10⁻¹²', '10⁻⁶', '1,014', '298', '27',
    '0.066', '0.103', '0.17', '1,329', '1,318', '0.25', '0.99', '8', '9', '11',
}
ok |= CONSTANTS
extra = json.loads((R / 'report_constants.json').read_text()) if (R / 'report_constants.json').exists() else []
ok |= set(extra)

text = (P5 / 'REPORT.md').read_text()
text = re.sub(r'\b(N[1-4]|B[1-3]|S[1-7]|G[1-4]|H[1-5]|P[1-6])\b', ' ', text)    # family, gate and section labels
text = re.sub(r'\bDN[a-z]{0,2}\d+(?:_[a-z])?\b|\b[a-z]?[A-Z]{1,3}\d+\b', ' ', text)  # neuron type names
text = re.sub(r'SHA-256', ' ', text)
text = re.sub(r'`[^`]*`', ' ', text)
text = re.sub(r'\]\([^)]*\)', ']', text)
text = re.sub(r'\S*-2026-10-18\S*', ' ', text)
text = re.sub(r'\b\d\d:\d\d\b', ' ', text)
bad = []
for m in re.finditer(r'(?<![\w.])[+−-]?\d[\d,]*(?:\.\d+)?(?:×10⁻[⁰¹²³⁴⁵⁶⁷⁸⁹]+)?(?:[–-]\d[\d,]*(?:\.\d+)?)?%?(?![\w])', text):
    tok = m.group(0).rstrip(',')
    if tok in ok or tok.lstrip('+') in ok:
        continue
    parts = tok.split('–')
    if len(parts) == 2 and tok.endswith('%') and not parts[0].endswith('%'):
        parts[0] += '%'                                    # a range like 53.4–53.5% carries one % sign
    if len(parts) == 2 and all(p.lstrip('+') in ok for p in parts):
        continue
    bad.append(tok)
print(f'{len(bad)} untraced numbers' + (': ' + ', '.join(sorted(set(bad))) if bad else ''))

# Row-by-row check of the result tables: each row's cells must come from that row's own record.
report = (P5 / 'REPORT.md').read_text()
lines = report.splitlines()
def row(prefix):
    return next((l for l in lines if l.startswith(prefix)), '')
def verdict(c):
    return 'clearly above' if c['clearly_above'] else ('within margin' if c['within_margin'] else 'inconclusive')
a = json.loads((R / 'analysis.json').read_text())
p = a['primary']
row_bad = []
names = {'N1': 'N1 weight shuffle', 'N2': 'N2 degree-preserving', 'N3': 'N3 cell-type block', 'N4': 'N4 boundary'}
for f, label in names.items():
    c = p[f'vs_{f}']
    want = (f"| {label} | {f3(c['null_mean'])} ({f3(c['null_min'])}–{f3(c['null_max'])}) | "
            f"{signed(c['estimate'])} [{signed(c['ci95'][0])}, {signed(c['ci95'][1])}] | "
            f"{c['draws_at_or_above_measured']} | {verdict(c)} |")
    if row(f'| {label} |') != want:
        row_bad.append(f'null row {f}')
for k, label in (('B1_hop', 'B1 hop distance'), ('B2_neuropil', 'B2 output neuropil'), ('B3_path', 'B3 strongest single path')):
    s, c = p[f'{k}_alone'], p[f'vs_{k}']
    want = (f"| {label} | {f3(s['macro_auroc'])} [{f3(s['ci95'][0])}, {f3(s['ci95'][1])}] | "
            f"{signed(c['estimate'])} [{signed(c['ci95'][0])}, {signed(c['ci95'][1])}] | {verdict(c)} |")
    if row(f'| {label} |') != want:
        row_bad.append(f'baseline row {k}')
s3 = json.loads((R / 's3_calibration' / 'analysis.json').read_text())['secondary']['S3_without_banc_calibration_types']
subsets = {'S3 without': s3, 'S4 high-confidence': a['secondary']['S4_high_confidence'],
           'S5 no-GAL4': a['secondary']['S5_no_gal4_controlled'], 'S6 not resting': a['secondary']['S6_without_cande']}
for prefix, v in subsets.items():
    m = v['measured']
    cells = [str(v['units']), str(len(v['classes'])), f"{f3(m['macro_auroc'])} [{f3(m['ci95'][0])}, {f3(m['ci95'][1])}]"]
    cells += [f"{signed(v[f'vs_{f}']['estimate'])} [{signed(v[f'vs_{f}']['ci95'][0])}, {signed(v[f'vs_{f}']['ci95'][1])}]"
              for f in ('N1', 'N2', 'N3', 'N4')]
    got = [x.strip() for x in row(f'| {prefix}').strip('|').split('|')[1:]]
    if got != cells:
        row_bad.append(f'subset row {prefix}')
m = p['measured']
want = (f"Macro-AUROC is {f3(m['macro_auroc'])} (95% interval {f3(m['ci95'][0])}–{f3(m['ci95'][1])}), and the permutation "
        f"p against chance is {p['chance']['p_one_sided']:.4f}")
if want not in report:
    row_bad.append('primary sentence')
pc = m['per_class']
want = (f"all legs {f3(pc['all_legs'])}, front legs {f3(pc['front_legs'])}, wings {f3(pc['wings'])}, "
        f"abdomen {f3(pc['abdomen'])}")
if want not in report:
    row_bad.append('per-class sentence')
print(f'{len(row_bad)} table rows or key sentences wrong' + (': ' + ', '.join(row_bad) if row_bad else ''))
sys.exit(1 if bad or row_bad else 0)
