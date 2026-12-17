"""P5 analysis (PROTOCOL.md, sections 6-7). Reads the sealed outcome table and results/predictors/, and writes
results/analysis.json. Nothing here changes after the freeze; later analyses go in new, post hoc files.

Usage: python analyse.py --outcomes outcomes/dn_outcomes.csv --pred results/predictors --out results
"""
import argparse, json, sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import metrics, predict  # noqa: E402

FAMILIES = ['N1', 'N2', 'N3', 'N4']
CLASSES = list(predict.CLASSES)


def split(s):
    return [x.strip() for x in str(s).split(';') if x.strip() and x.strip() != 'nan']


def load_outcomes(path, neurons):
    o = pd.read_csv(path, dtype=str).fillna('')
    by_type = neurons.groupby('banc_type')['neuron'].apply(list).to_dict()
    o['members'] = o['banc_types'].map(lambda s: sum((by_type.get(t, []) for t in split(s)), []))
    o['measurable'] = o['members'].map(len) > 0
    for col in ['conflict', 'high_confidence', 'no_gal4_control']:
        o[col] = o[col].str.lower().isin(['true', '1', 'yes'])
    return o.set_index('unit')


def block(frame, prefix, transform):
    cols = [c for c in frame.columns if c.startswith(prefix)]
    out = frame[cols].copy()
    out.columns = [c[len(prefix):] for c in cols]
    return transform(out)


def adj(x):
    return x.apply(predict.adjusted)


def ident(x):
    return x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--outcomes', required=True)
    ap.add_argument('--pred', default='results/predictors')
    ap.add_argument('--out', default='results')
    ap.add_argument('--calibration', default='', help='optional list of BANC Extended Data Fig. 5e types (S4)')
    a = ap.parse_args()
    pred, out = Path(a.pred), Path(a.out)
    neurons = pd.read_csv(pred / 'neurons.csv', dtype=str)
    ntype = neurons.set_index('neuron')['banc_type']
    reference = sorted(neurons['banc_type'].unique())
    o = load_outcomes(a.outcomes, neurons)
    R = {'outcome_file': a.outcomes, 'units_in_table': int(len(o))}

    prim = o[(o['primary_class'].isin(CLASSES)) & o['measurable']]
    members = prim['members'].to_dict()
    labels = prim['primary_class']
    elig = metrics.eligible(labels, CLASSES)
    R['labelled_measurable_units'] = int(len(labels))
    R['class_counts'] = labels.value_counts().to_dict()
    R['eligible_classes'] = elig
    R['adequate'] = bool(len(labels) >= 20 and len(elig) >= 3)   # gate G4
    if not elig:
        (out / 'analysis.json').write_text(json.dumps(R, indent=1)); return

    meas = pd.read_parquet(pred / 'measured.parquet').set_index('neuron')
    pub = pd.read_parquet(pred / 'published.parquet').set_index('neuron')
    base = pd.read_parquet(pred / 'baselines.parquet').set_index('neuron')
    null_files = {f: sorted((pred / 'nulls').glob(f'{f}_*.parquet')) for f in FAMILIES}
    run = json.loads((pred / 'run.json').read_text())
    bad = {tuple(x) for x in run.get('gate_G3_failed_draws', [])}
    first = int(run['args'].get('first', 0))
    if any(d == first for _, d in bad):   # gate G3: a failed draw 0 stops the analysis until the author decides
        R['halted'] = f'gate G3: draw {first} failed its invariant check in {sorted(bad)}'
        (out / 'analysis.json').write_text(json.dumps(R, indent=1)); return

    def scores(per_neuron, mem=members):
        return predict.unit_scores(per_neuron, ntype, reference, mem)

    def predictors(grouping, mem=members):
        P = {}
        if grouping == 'A':
            P['M'] = scores(adj(predict.group_raw_from_subclasses(pub)), mem)
        else:
            P['M'] = scores(block(meas, 'B:', adj), mem)
        P['B1_hop'] = scores(block(base, f'hop:{grouping}:', ident), mem)
        P['B2_neuropil'] = scores(block(base, 'neuropil:', ident), mem)
        P['B3_path'] = scores(block(base, f'path:{grouping}:', adj), mem)
        for f in FAMILIES:
            P[f] = [scores(block(pd.read_parquet(p).set_index('neuron'), f'{grouping}:', adj), mem)
                    for p in null_files[f] if (f, int(p.stem.split('_')[1])) not in bad]
        return P

    def endpoints(P, lab, classes, tag):
        task = metrics.Task(lab, classes)
        boot = metrics.bootstrap_indices(lab)
        E = {'units': int(len(lab)), 'classes': classes,
             'measured': metrics.summary(task, P['M'], boot),
             'chance': metrics.permutation_p(task, P['M'])}
        lo, est = E['measured']['ci95'][0], E['measured']['macro_auroc']
        E['measured']['clearly_above_chance'] = bool(E['chance']['p_one_sided'] < 0.05 and lo > 0.5
                                                     and est >= 0.5 + metrics.MARGIN)
        for f in FAMILIES:
            if P[f]:
                E[f'vs_{f}'] = metrics.contrast(task, P['M'], P[f], boot)
                E[f'vs_{f}'].update(metrics.null_rank(task, P['M'], P[f]))
        for b in ['B1_hop', 'B2_neuropil', 'B3_path']:
            E[f'vs_{b}'] = metrics.contrast(task, P['M'], [P[b]], boot)
            E[f'{b}_alone'] = metrics.summary(task, P[b], boot)
        print(tag, 'done', flush=True)
        return E

    PA = predictors('A')
    R['primary'] = endpoints(PA, labels, elig, 'primary')

    # secondary analyses (PROTOCOL.md, section 7)
    S = {}
    anyc = prim['classes_any'].map(lambda s: set(split(s)) | set())
    anyc = pd.Series([anyc[u] | {labels[u]} for u in prim.index], index=prim.index)
    S['S2_multilabel'] = metrics.multilabel(anyc, PA['M'], CLASSES, metrics.bootstrap_indices(labels))

    def subset(mask, tag):
        lab = labels[mask]
        el = metrics.eligible(lab, CLASSES)
        if len(el) < 2:
            return {'units': int(len(lab)), 'skipped': 'fewer than 2 eligible classes'}
        task = metrics.Task(lab, el)
        boot = metrics.bootstrap_indices(lab)
        r = {'units': int(len(lab)), 'classes': el, 'measured': metrics.summary(task, PA['M'], boot)}
        for f in FAMILIES:
            if PA[f]:
                r[f'vs_{f}'] = metrics.contrast(task, PA['M'], PA[f], boot)
        print(tag, 'done', flush=True)
        return r

    if a.calibration and Path(a.calibration).exists():
        cal = {x.strip() for x in Path(a.calibration).read_text().split() if x.strip()}
        S['S3_without_banc_calibration_types'] = subset(
            ~prim['banc_types'].map(lambda s: bool(set(split(s)) & cal)), 'S3')
    else:
        S['S3_without_banc_calibration_types'] = {'skipped': 'no calibration list given'}
    S['S4_high_confidence'] = subset(prim['high_confidence'] & ~prim['conflict'], 'S4')
    S['S5_no_gal4_controlled'] = subset(prim['no_gal4_control'], 'S5')
    S['S6_without_cande'] = subset(~prim['sources'].str.contains('Cande2018') |
                                   prim['sources'].map(lambda s: len(split(s)) > 1), 'S6')
    PB = predictors('B')
    S['S7_grouping_B_body_parts'] = endpoints(PB, labels, elig, 'S7')
    R['secondary'] = S

    per_unit = pd.concat({k: PA[k] for k in ['M', 'B1_hop', 'B2_neuropil', 'B3_path']}, axis=1)
    per_unit.columns = [f'{x}:{y}' for x, y in per_unit.columns]
    per_unit.insert(0, 'primary_class', labels)
    per_unit.to_csv(out / 'unit_scores.csv')
    (out / 'analysis.json').write_text(json.dumps(R, indent=1, default=float))
    print('ANALYSIS-DONE', flush=True)


if __name__ == '__main__':
    main()
