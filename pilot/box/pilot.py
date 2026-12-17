"""P5 pilot (before the freeze): does the pipeline run on BANC, does it reproduce BANC's published influence, and
how long does one influence recomputation on one null wiring take? Runs on an AWS machine, never on the laptop.

Blinding: nothing here is scored against behaviour, and no influence value of any descending neuron is computed
or written. Reproduction and timing use random non-descending seed neurons. Null draws use pilot draw numbers
(9000), never the primary run's draws 0-99. The descending-neuron type list written here holds annotation names
and counts only.

Output: ~/work/p5/pilot/out/ (pilot.json, pilot.log, banc_dn_types.csv), all small.
"""
import json, sys, time, traceback
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import pyarrow.compute as pc

HOME = Path.home()
sys.path.insert(0, str(HOME / 'work/p5/code'))
import banc, influence, nulls, baselines  # noqa: E402

DATA = HOME / 'data'
OUT = HOME / 'work/p5/pilot/out'
OUT.mkdir(parents=True, exist_ok=True)
LOG = open(OUT / 'pilot.log', 'a')
R = {}
N_SEEDS = 30
PILOT_DRAW = 9000


def say(*a):
    s = time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a)
    print(s, flush=True)
    LOG.write(s + '\n'); LOG.flush()


def save():
    (OUT / 'pilot.json').write_text(json.dumps(R, indent=1, default=str))


def timed(label, f, *a, **k):
    t = time.time()
    v = f(*a, **k)
    R.setdefault('seconds', {})[label] = round(time.time() - t, 2)
    say(f'{label}: {R["seconds"][label]} s')
    save()
    return v


def adj(x):
    return influence.adjusted(x)


def main():
    # ---- wiring and annotations ----
    w = timed('load_sqlite_thresholded', banc.load_measured, DATA / 'banc_888_proofread_influence.sqlite')
    R['wiring'] = {'edges_count_ge5': int(w.pre.size), 'neurons_with_input_total': len(w.in_total),
                   'neurons_in_W': int(pd.unique(np.hstack([w.pre, w.post])).size)}
    exact = np.round(w.count / pd.Series(w.in_total).reindex(w.post).to_numpy(), banc.NORM_DECIMALS)
    R['wiring']['norm_equals_rounded_count_over_post_count'] = float(np.mean(np.isclose(exact, w.norm, rtol=0, atol=1e-12)))
    R['wiring']['norm_max_abs_diff'] = float(np.max(np.abs(exact - w.norm)))
    save()

    ids_W = pd.unique(np.hstack([w.pre, w.post]))
    metas = {}
    for name, fn in [('bucket', 'banc_888_meta.feather'), ('dataverse', 'banc_888_meta_dataverse.feather')]:
        try:
            mm = banc.load_meta(DATA / fn)
        except Exception as e:  # keep going with whichever meta loads
            R[f'meta_{name}_error'] = repr(e)
            say('meta', name, 'failed to load:', repr(e))
            continue
        if pd.Index(ids_W).isin(mm.index).mean() < 0.99 and pd.Index(ids_W).isin(mm['root_id']).mean() >= 0.99:
            R[f'meta_{name}_index'] = 'root_id'
            mm = mm.drop_duplicates('root_id').set_index('root_id', drop=False)
        metas[name] = mm
    for name, m in metas.items():
        d = {'rows': int(len(m)),
             'W_ids_in_banc_888_id': float(pd.Index(ids_W).isin(m.index).mean()),
             'W_ids_in_root_id': float(pd.Index(ids_W).isin(m['root_id'].to_numpy()).mean())}
        mw = m.reindex(ids_W)
        d['super_class_in_W'] = mw['super_class'].fillna('NA').value_counts().to_dict()
        d['flow_in_W'] = mw['flow'].fillna('NA').value_counts().to_dict()
        d['label_level_in_W'] = nulls.labels(m).reindex(ids_W).fillna('unlabelled').str.split(':').str[0].value_counts().to_dict()
        sets = banc.effector_sets(m)
        d['effector_subclasses'] = {k: [int(len(v)), int(pd.Index(v).isin(ids_W).sum())] for k, v in sets.items()}
        eff_all = m[m['flow'] == 'efferent']
        d['efferent_without_sub_class'] = int(eff_all['cell_sub_class'].isna().sum())
        d['efferent_body_part_effector_counts'] = eff_all['body_part_effector'].fillna('NA').value_counts().to_dict()
        dn = m[banc.is_descending(m)]
        d['descending_neurons'] = int(len(dn))
        d['descending_neurons_in_W'] = int(dn.index.isin(ids_W).sum())
        d['descending_types'] = int(dn['cell_type'].nunique())
        d['descending_untyped'] = int(dn['cell_type'].isna().sum())
        R['meta_' + name] = d
        say(name, 'meta', {k: v for k, v in d.items() if not isinstance(v, dict)})
    save()

    # Descending-neuron type lookup for the blind outcome extraction: names and counts only.
    m = metas['bucket']
    dn = m[banc.is_descending(m)].copy()
    dn['in_W'] = dn.index.isin(ids_W)
    cols = ['fafb_cell_type', 'manc_cell_type', 'malecns_cell_type', 'hemibrain_cell_type']
    def join(s): return ';'.join(sorted({str(x) for x in s.dropna() if str(x)}))
    tab = dn.groupby(dn['cell_type'].fillna('(untyped)')).agg(
        n_neurons=('banc_888_id', 'size'), n_in_W=('in_W', 'sum'),
        sides=('side', lambda s: join(s)), **{c: (c, join) for c in cols})
    tab.to_csv(OUT / 'banc_dn_types.csv')
    say('banc_dn_types.csv rows', len(tab))

    # ---- measured influence: build, rescale, reproduce ----
    calc = timed('measured_build_W_and_lambda', influence.Calculator, w.frame())
    R['measured'] = {'n_neurons': int(calc.n_neurons), 'lambda_max': calc.lambda_max, 'alpha': calc.alpha}
    say('measured', R['measured']); save()

    meta = metas['bucket']
    dn_any = set().union(*[set(mm.index[banc.is_descending(mm)]) for mm in metas.values()])
    chunk_path = DATA / 'chunk_0100.parquet'
    ups = pq.read_table(chunk_path, columns=['upstream_id']).column(0)
    ups = pd.unique(ups.to_numpy(zero_copy_only=False))
    pool = [u for u in ups if u not in dn_any and u in calc.id_to_index]
    rng = np.random.default_rng(20261018)
    seeds = list(rng.choice(sorted(pool), size=N_SEEDS, replace=False))
    R['repro_seeds'] = {'chunk': 'chunk_0100.parquet', 'chunk_upstream_ids': int(len(ups)),
                        'non_descending_in_W': len(pool), 'chosen': seeds}
    chunk = pq.read_table(chunk_path, filters=[('upstream_id', 'in', seeds)]).to_pandas()
    say('chunk rows for seeds', len(chunk))

    # same numbers whether the package rescales per seed or once per wiring?
    t = time.time()
    df = influence._IC.calculate_influence(calc, [seeds[0]])
    fresh = df['Influence_score_(unsigned)'].to_numpy()
    R['seconds']['package_calculate_influence_one_seed'] = round(time.time() - t, 2)
    mine = calc.solve([seeds[0]])
    R['fresh_vs_reused_max_abs_diff_adjusted'] = float(np.max(np.abs(adj(fresh) - adj(mine))))
    R['fresh_vs_reused_max_rel_diff_raw'] = float(np.max(np.abs(fresh - mine) / np.maximum(fresh, 1e-300)))
    save()

    order = sorted(set().union(*[set(banc.effector_sets(mm)) for mm in metas.values()]))
    A = {n: calc.aggregator(banc.effector_sets(mm), order) for n, mm in metas.items()}
    eff = pq.read_table(DATA / 'influence_all_to_effector_subclass.parquet',
                        filters=[('source', 'in', seeds)]).to_pandas()
    pub = eff.pivot_table(index='source', columns='target', values='influence', aggfunc='sum').reindex(seeds)
    R['published_effector_subclasses'] = sorted(eff['target'].unique().tolist())

    per_target, per_sub = [], {n: [] for n in A}
    chunk_sub = {n: [] for n in A}
    solve_t, iters = [], []
    for s in seeds:
        t = time.time()
        x = calc.solve([s])
        solve_t.append(time.time() - t); iters.append(calc.ksp.getIterationNumber())
        c = chunk[chunk['upstream_id'] == s]
        xi = x[[calc.id_to_index[i] for i in c['downstream_id']]]
        ra, rb = adj(c['raw_influence'].to_numpy()), adj(xi)
        live = (ra > 0) | (rb > 0)
        per_target.append({'seed': s, 'targets_in_chunk': int(len(c)), 'targets_in_W': int(calc.n_neurons),
                           'max_abs_diff_adjusted': float(np.max(np.abs(ra - rb)[live])) if live.any() else 0.0,
                           'median_abs_diff_adjusted': float(np.median(np.abs(ra - rb)[live])) if live.any() else 0.0,
                           'n_live': int(live.sum())})
        craw = pd.Series(c['raw_influence'].to_numpy(), index=c['downstream_id'].to_numpy())
        for n, mm in metas.items():
            mine_sub = adj(A[n] @ x)
            sets = banc.effector_sets(mm)
            from_chunk = adj(np.array([craw.reindex(sets.get(k, [])).fillna(0).sum() for k in order]))
            p = adj(pub.loc[s].reindex(order).fillna(0).to_numpy())
            per_sub[n].append(np.abs(mine_sub - p))
            chunk_sub[n].append(np.abs(from_chunk - p))
    R['reproduction_per_target'] = per_target
    R['reproduction_per_target_summary'] = {
        'max_abs_diff_adjusted': max(d['max_abs_diff_adjusted'] for d in per_target),
        'median_of_medians': float(np.median([d['median_abs_diff_adjusted'] for d in per_target]))}
    for n in A:
        a, b = np.array(per_sub[n]), np.array(chunk_sub[n])
        R[f'reproduction_effector_{n}_meta'] = {
            'recomputed_vs_published_max_abs_diff_adjusted': float(a.max()),
            'recomputed_vs_published_pairs_over_0.01': int((a > 0.01).sum()),
            'chunk_summed_vs_published_max_abs_diff_adjusted': float(b.max()),
            'chunk_summed_vs_published_pairs_over_0.01': int((b > 0.01).sum()),
            'pairs': int(a.size),
            'worst_subclasses': dict(zip(np.array(order)[np.argsort(-a.max(axis=0))[:5]].tolist(),
                                         np.round(np.sort(a.max(axis=0))[::-1][:5], 4).tolist()))}
    R['measured_solve_seconds'] = {'median': float(np.median(solve_t)), 'max': float(np.max(solve_t)),
                                   'gmres_iterations_median': float(np.median(iters))}
    say('reproduction', R['reproduction_per_target_summary'], R['measured_solve_seconds'])
    for n in A:
        say(n, R[f'reproduction_effector_{n}_meta'])
    save()
    measured_sub = {s: adj(A['bucket'] @ calc.solve([s])) for s in seeds[:10]}

    # ---- one null wiring, timed end to end (N2), and the other families' builders checked ----
    for fam in ['N2', 'N1', 'N3', 'N4']:
        t0 = time.time()
        nw = nulls.make(w, meta, fam, PILOT_DRAW)
        t_make = time.time() - t0
        chk = nulls.check(w, nw, meta, fam)
        t1 = time.time()
        nc = influence.Calculator(nw.frame())
        t_build = time.time() - t1
        k = N_SEEDS if fam == 'N2' else 5
        st, it, shift = [], [], []
        for s in seeds[:k]:
            t = time.time()
            x = nc.solve([s])
            st.append(time.time() - t); it.append(nc.ksp.getIterationNumber())
            if s in measured_sub:
                agg = nc.aggregator(banc.effector_sets(meta), order)
                shift.append(float(np.median(np.abs(adj(agg @ x) - measured_sub[s]))))
        R[f'null_{fam}_draw{PILOT_DRAW}'] = {
            'make_seconds': round(t_make, 2), 'build_W_and_lambda_seconds': round(t_build, 2),
            'lambda_max': nc.lambda_max, 'alpha': nc.alpha, 'n_neurons': int(nc.n_neurons),
            'solve_seconds_median': float(np.median(st)), 'solve_seconds_max': float(np.max(st)),
            'gmres_iterations_median': float(np.median(it)), 'seeds_solved': k,
            'median_abs_change_adjusted_effector_vs_measured': float(np.median(shift)) if shift else None,
            'check': chk}
        say(fam, R[f'null_{fam}_draw{PILOT_DRAW}'])
        save()
        del nc

    # ---- baselines: timing on the measured wiring ----
    t = time.time()
    g = baselines.Graph(w, calc.alpha)
    R['seconds']['baseline_graph_build'] = round(time.time() - t, 2)
    sets = banc.effector_sets(meta)
    bt = []
    for s in seeds[:5]:
        t = time.time()
        c = g.closeness(s); g.per_subclass(c, sets, order, 'mean')
        p = g.strongest(s); g.per_subclass(p, sets, order, 'sum')
        bt.append(time.time() - t)
    R['baseline_seconds_per_seed_median'] = float(np.median(bt))
    say('baselines per seed', R['baseline_seconds_per_seed_median']); save()

    # ---- synapse table for the output-neuropil baseline: schema and neuropil labels only ----
    syn = DATA / 'banc_888_synapses_v2_enriched.parquet'
    if syn.exists():
        f = pq.ParquetFile(syn)
        R['synapses_v2'] = {'rows': f.metadata.num_rows, 'row_groups': f.metadata.num_row_groups,
                            'schema': [f'{x.name}:{x.type}' for x in f.schema_arrow]}
        t = time.time()
        col = [x.name for x in f.schema_arrow if x.name == 'neuropil']
        if col:
            npl = pq.read_table(syn, columns=['neuropil']).column(0)
            vc = pc.value_counts(npl).to_pylist()
            R['synapses_v2']['neuropil_counts'] = {str(d['values']): int(d['counts']) for d in vc}
        R['seconds']['synapses_read_neuropil_column'] = round(time.time() - t, 2)
        pre_col = [x.name for x in f.schema_arrow if x.name.startswith('pre')]
        if pre_col:
            t = time.time()
            pre = pq.read_table(syn, columns=[pre_col[0]]).column(0)
            R['synapses_v2']['pre_column'] = pre_col[0]
            R['synapses_v2']['pre_in_W_fraction_sample'] = float(pd.Index(
                pre.slice(0, 1_000_000).to_numpy(zero_copy_only=False).astype(str)).isin(ids_W).mean())
            R['seconds']['synapses_read_pre_column'] = round(time.time() - t, 2)
        say('synapses', {k: v for k, v in R['synapses_v2'].items() if k != 'neuropil_counts'})
        save()
    say('PILOT-DONE')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        R['error'] = traceback.format_exc()
        save()
        say('PILOT-FAILED', R['error'])
        raise
