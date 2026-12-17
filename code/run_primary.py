"""P5 primary run, predictor side (PROTOCOL.md, section 8). Runs on an AWS machine, only after the outcome table
has been sealed.

For every BANC descending neuron in the wiring it computes:
- influence on the measured wiring, recomputed and checked against BANC's published table (gate G2);
- influence on draws 0-99 of each null family (N1-N4), with each draw's invariants checked (gate G3);
- the three baselines on the measured wiring.
Each is summed over the effector groups of grouping A (published sub-classes) and grouping B (body parts).

Output: results/predictors/ (neurons.csv, published.parquet, measured.parquet, baselines.parquet,
nulls/<family>_<draw>.parquet, nulls/<family>_<draw>.json, run.json).

--test swaps the descending neurons for random non-descending neurons grouped in pairs into pseudo-types, to
check the code end to end without computing any descending neuron's influence; it uses draw numbers from 9100.
"""
import argparse, json, os, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.dataset as ds
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import banc, influence, nulls, baselines, predict  # noqa: E402

FAMILIES = ['N1', 'N2', 'N3', 'N4']
GATE_TOL = 1e-6   # largest allowed difference in adjusted influence, recomputed against published
_W = {}


def seed_table(meta, ids_w, test):
    if not test:
        dn = meta[banc.is_descending(meta) & meta.index.isin(ids_w)]
        return pd.DataFrame({'neuron': dn.index, 'banc_type': dn['cell_type'].to_numpy()})
    rng = np.random.default_rng(20261021)
    pool = sorted(set(ids_w) - set(meta.index[banc.is_descending(meta)]))
    pick = rng.choice(pool, size=1318, replace=False)
    return pd.DataFrame({'neuron': pick, 'banc_type': [f'P{i // 2:04d}' for i in range(len(pick))]})


def group_sets(meta):
    sub = banc.effector_sets(meta)
    return {'A': predict.group_members(sub), 'B': predict.body_part_members(meta), 'sub': sub}


def profiles(calc, seeds, sets):
    order_a, order_b, order_s = list(predict.GROUPS), list(predict.BODY_PARTS), sorted(sets['sub'])
    agg = {'A': calc.aggregator(sets['A'], order_a), 'B': calc.aggregator(sets['B'], order_b),
           'sub': calc.aggregator(sets['sub'], order_s)}
    rows = {k: [] for k in agg}
    for s in seeds:
        x = calc.solve([s])
        for k in agg:
            rows[k].append(agg[k] @ x)
    return {'A': pd.DataFrame(rows['A'], index=seeds, columns=order_a),
            'B': pd.DataFrame(rows['B'], index=seeds, columns=order_b),
            'sub': pd.DataFrame(rows['sub'], index=seeds, columns=order_s)}


def _init(data, meta_path):
    _W['w'] = banc.load_measured(Path(data) / 'banc_888_proofread_influence.sqlite')
    _W['meta'] = banc.load_meta(Path(data) / meta_path)
    _W['sets'] = group_sets(_W['meta'])


def null_job(family, draw, seeds, out):
    t0 = time.time()
    w, meta = _W['w'], _W['meta']
    nw = nulls.make(w, meta, family, draw)
    chk = nulls.check(w, nw, meta, family)
    calc = influence.Calculator(nw.frame())
    p = profiles(calc, seeds, _W['sets'])
    frame = pd.concat({'A': p['A'], 'B': p['B']}, axis=1)
    frame.columns = [f'{a}:{b}' for a, b in frame.columns]
    frame.index.name = 'neuron'
    frame.reset_index().to_parquet(out / f'{family}_{draw:03d}.parquet', index=False)
    rec = {'family': family, 'draw': draw, 'lambda_max': calc.lambda_max, 'alpha': calc.alpha,
           'n_neurons': int(calc.n_neurons), 'check': chk, 'seconds': round(time.time() - t0, 1)}
    (out / f'{family}_{draw:03d}.json').write_text(json.dumps(rec, indent=1))
    return rec


def expected_check(family, chk):
    """Gate G3: the invariants each family must keep (PROTOCOL.md, section 4)."""
    keep = ['out_degree_same', 'in_degree_same', 'count_multiset_same']
    keep += {'N1': ['label_block_counts_same', 'boundary_edges_same'], 'N2': ['out_strength_same'],
             'N3': ['out_strength_same', 'label_block_counts_same'],
             'N4': ['out_strength_same', 'boundary_edges_same']}[family]
    if family == 'N1' and chk['pairs_retained'] != 1.0:
        return False
    return all(chk[k] for k in keep)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', default=str(Path.home() / 'data'))
    ap.add_argument('--meta', default='banc_888_meta.feather')
    ap.add_argument('--out', default='results/predictors')
    ap.add_argument('--draws', type=int, default=100)
    ap.add_argument('--first', type=int, default=0, help='first draw number (the code check uses 9100)')
    ap.add_argument('--workers', type=int, default=max(1, os.cpu_count() // 2))
    ap.add_argument('--test', action='store_true')
    a = ap.parse_args()
    out = Path(a.out); (out / 'nulls').mkdir(parents=True, exist_ok=True)
    run = {'started': time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'args': vars(a)}

    _init(a.data, a.meta)
    w, meta, sets = _W['w'], _W['meta'], _W['sets']
    calc = influence.Calculator(w.frame())
    st = seed_table(meta, calc.ids, a.test)
    st.to_csv(out / 'neurons.csv', index=False)
    seeds = st['neuron'].tolist()
    run['seeds'] = len(seeds)
    run['measured'] = {'lambda_max': calc.lambda_max, 'alpha': calc.alpha, 'n_neurons': int(calc.n_neurons)}

    # measured wiring, and gate G2 against BANC's published effector table
    p = profiles(calc, seeds, sets)
    pub = pq.read_table(Path(a.data) / 'influence_all_to_effector_subclass.parquet',
                        filters=[('source', 'in', seeds)]).to_pandas()
    pub = pub.pivot_table(index='source', columns='target', values='influence', aggfunc='sum')
    pub = pub.reindex(index=seeds, columns=p['sub'].columns).fillna(0.0)
    diff = np.abs(influence.adjusted(p['sub'].to_numpy()) - influence.adjusted(pub.to_numpy()))
    run['gate_G2'] = {'max_abs_diff_adjusted': float(diff.max()), 'tolerance': GATE_TOL,
                      'passed': bool(diff.max() <= GATE_TOL)}
    pub.index.name = 'neuron'
    pub.reset_index().to_parquet(out / 'published.parquet', index=False)
    meas = pd.concat({'A': p['A'], 'B': p['B']}, axis=1)
    meas.columns = [f'{x}:{y}' for x, y in meas.columns]
    meas.index.name = 'neuron'
    meas.reset_index().to_parquet(out / 'measured.parquet', index=False)
    (out / 'run.json').write_text(json.dumps(run, indent=1, default=str))
    if not run['gate_G2']['passed']:
        print('GATE G2 FAILED', run['gate_G2'], flush=True)
        sys.exit(2)

    # baselines on the measured wiring
    g = baselines.Graph(w, calc.alpha)
    rows = []
    for s in seeds:
        c, sp = g.closeness(s), g.strongest(s)
        r = {'neuron': s}
        for key, gs in (('A', sets['A']), ('B', sets['B'])):
            for grp, ids in gs.items():
                ix = g.index.reindex(ids).dropna().to_numpy(np.int64)
                r[f'hop:{key}:{grp}'] = float(c[ix].mean()) if (c is not None and ix.size) else 0.0
                r[f'path:{key}:{grp}'] = float(sp[ix].sum()) if (sp is not None and ix.size) else 0.0
        rows.append(r)
    base = pd.DataFrame(rows).set_index('neuron')
    syn = ds.dataset(Path(a.data) / 'banc_888_synapses_v2_enriched.parquet').to_table(
        columns=['pre_root_id', 'neuropil'], filter=ds.field('pre_root_id').isin(seeds)).to_pandas()
    frac = baselines.neuropil_fractions(syn.rename(columns={'pre_root_id': 'pre'}), predict.NEUROPILS)
    frac = frac.reindex(index=seeds, columns=list(predict.GROUPS)).fillna(0.0)
    frac.columns = [f'neuropil:{c}' for c in frac.columns]
    base = base.join(frac)
    base.index.name = 'neuron'
    base.reset_index().to_parquet(out / 'baselines.parquet', index=False)
    run['baselines_done'] = time.strftime('%H:%M:%S')
    (out / 'run.json').write_text(json.dumps(run, indent=1, default=str))

    # null draws, in increasing draw order, interleaved across families
    jobs = [(f, d) for d in range(a.first, a.first + a.draws) for f in FAMILIES
            if not (out / 'nulls' / f'{f}_{d:03d}.json').exists()]
    failed = []
    with ProcessPoolExecutor(a.workers, initializer=_init, initargs=(a.data, a.meta)) as ex:
        futs = {ex.submit(null_job, f, d, seeds, out / 'nulls'): (f, d) for f, d in jobs}
        for fu in as_completed(futs):
            rec = fu.result()
            ok = expected_check(rec['family'], rec['check'])
            if not ok:
                failed.append([rec['family'], rec['draw']])
            print(rec['family'], rec['draw'], rec['seconds'], 'check ok' if ok else 'CHECK FAILED', flush=True)
    run['gate_G3_failed_draws'] = failed
    run['finished'] = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    (out / 'run.json').write_text(json.dumps(run, indent=1, default=str))
    print('PRIMARY-PREDICTORS-DONE', flush=True)


if __name__ == '__main__':
    main()
