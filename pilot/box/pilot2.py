"""P5 pilot, step 2 (before the freeze). Runs on an AWS machine, never on the laptop.

1. Times one complete influence recomputation on one null wiring (N2, pilot draw 9001) at full size: as many
   seeds as BANC has descending neurons in the wiring (1,318), but drawn from non-descending neurons, so no
   descending neuron's influence is computed.
2. Times the output-neuropil baseline's read of the v2 synapse table, for the same non-descending neurons.
3. Runs the scoring code (predict.py, metrics.py) on synthetic labels and scores to check it works and how long
   the bootstrap takes. No BANC data enter this step.

Output: ~/work/p5/pilot/out/pilot2.json and pilot2.log.
"""
import json, sys, time, traceback
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.dataset as ds

HOME = Path.home()
sys.path.insert(0, str(HOME / 'work/p5/code'))
import banc, influence, nulls, baselines, predict, metrics  # noqa: E402

DATA = HOME / 'data'
OUT = HOME / 'work/p5/pilot/out'
LOG = open(OUT / 'pilot2.log', 'a')
R = {}


def say(*a):
    s = time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a)
    print(s, flush=True)
    LOG.write(s + '\n'); LOG.flush()


def save():
    (OUT / 'pilot2.json').write_text(json.dumps(R, indent=1, default=str))


def main():
    w = banc.load_measured(DATA / 'banc_888_proofread_influence.sqlite')
    meta = banc.load_meta(DATA / 'banc_888_meta.feather')
    calc = influence.Calculator(w.frame())
    dn = meta.index[banc.is_descending(meta)]
    n_dn_in_W = int(pd.Index(dn).isin(calc.ids).sum())
    pool = sorted(set(calc.ids) - set(dn))
    rng = np.random.default_rng(20261020)
    seeds = list(rng.choice(pool, size=n_dn_in_W, replace=False))
    sets = predict.group_members(banc.effector_sets(meta))
    order = list(predict.GROUPS)

    # 1. one full null recomputation
    t0 = time.time()
    nw = nulls.make(w, meta, 'N2', 9001)
    t1 = time.time()
    nc = influence.Calculator(nw.frame())
    t2 = time.time()
    agg = nc.aggregator(sets, order)
    rows = np.vstack([agg @ nc.solve([s]) for s in seeds])
    t3 = time.time()
    R['full_null_recomputation'] = {
        'family': 'N2', 'draw': 9001, 'seeds': len(seeds), 'make_s': round(t1 - t0, 2),
        'build_W_lambda_s': round(t2 - t1, 2), 'solve_and_aggregate_s': round(t3 - t2, 2),
        'total_s': round(t3 - t0, 2), 'lambda_max': nc.lambda_max, 'alpha': nc.alpha,
        'groups_with_any_nonzero': int((rows > 0).any(axis=0).sum())}
    say('full null recomputation', R['full_null_recomputation']); save()

    # 2. output-neuropil read for the same number of neurons
    t0 = time.time()
    tab = ds.dataset(DATA / 'banc_888_synapses_v2_enriched.parquet').to_table(
        columns=['pre_root_id', 'neuropil'], filter=ds.field('pre_root_id').isin(seeds)).to_pandas()
    t1 = time.time()
    frac = baselines.neuropil_fractions(tab.rename(columns={'pre_root_id': 'pre'}), {'ProNM-T1': 'front_leg'})
    R['neuropil_read'] = {'neurons': len(seeds), 'synapse_rows': int(len(tab)), 'read_s': round(t1 - t0, 2),
                          'fractions_s': round(time.time() - t1, 2), 'neurons_with_synapses': int(len(frac))}
    say('neuropil read', R['neuropil_read']); save()

    # 3. scoring code on synthetic data
    rng = np.random.default_rng(1)
    classes = list(predict.CLASSES)[:5]
    types = [f'T{i}' for i in range(45)]
    lab = pd.Series(rng.choice(classes, size=len(types), p=[.3, .25, .2, .15, .1]), index=types)
    def fake(signal):
        z = pd.DataFrame(rng.normal(size=(len(types), len(predict.GROUPS))), index=types, columns=list(predict.GROUPS))
        for t, c in lab.items():
            z.loc[t, predict.CLASSES[c]] += signal
        return predict.class_scores(z)
    meas = fake(1.0)
    nulls_ = [fake(0.3) for _ in range(100)]
    task = metrics.Task(lab, metrics.eligible(lab, classes))
    boot = metrics.bootstrap_indices(lab)
    t0 = time.time()
    s = metrics.summary(task, meas, boot)
    t1 = time.time()
    c = metrics.contrast(task, meas, nulls_, boot)
    t2 = time.time()
    p = metrics.permutation_p(task, meas)
    t3 = time.time()
    R['synthetic_scoring'] = {'eligible': task.classes, 'summary': s, 'contrast_vs_100_draws': c, 'perm': p,
                              'summary_s': round(t1 - t0, 2), 'contrast_s': round(t2 - t1, 2),
                              'perm_s': round(t3 - t2, 2)}
    say('synthetic scoring', R['synthetic_scoring']); save()
    say('PILOT2-DONE')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        R['error'] = traceback.format_exc()
        save()
        say('PILOT2-FAILED', R['error'])
        raise
