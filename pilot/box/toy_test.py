"""Toy check of P5's null builders and baselines on a random 300-neuron wiring (no BANC data)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / 'work/p5/code'))
import numpy as np, pandas as pd
import banc, nulls, baselines
rng = np.random.default_rng(0)
n = 300
ids = np.array([str(720000 + i) for i in range(n)], dtype=object)
E = 4000
df = pd.DataFrame({'pre': ids[rng.integers(0, n, E)], 'post': ids[rng.integers(0, n, E)]}).drop_duplicates()
df = df[df.pre != df.post]
cnt = rng.integers(5, 40, len(df))
in_total = {i: float(cnt[df.post.to_numpy() == i].sum() + rng.integers(0, 200)) for i in ids}
norm = np.round(cnt / pd.Series(in_total).reindex(df.post).to_numpy(), 6)
w = banc.Wiring(df.pre.to_numpy(), df.post.to_numpy(), cnt.astype(np.int64), norm, in_total)
flow = np.array(['afferent'] * 30 + ['intrinsic'] * 220 + ['efferent'] * 30 + ['intrinsic'] * 20)
sc = np.array(['sensory'] * 30 + ['central'] * 220 + ['motor'] * 30 + ['descending'] * 20)
ct = np.array([f't{i % 40}' if i % 7 else None for i in range(n)], dtype=object)
meta = pd.DataFrame({'banc_888_id': ids, 'root_id': ids, 'super_class': sc, 'flow': flow, 'cell_class': None,
                     'cell_sub_class': np.where(flow == 'efferent', 'front_leg_motor_neuron', None),
                     'cell_type': ct}).set_index('banc_888_id', drop=False)
r = banc.renormalise(w, w.pre, w.post, w.count)
print('renormalise on measured edges, max |norm diff|:', np.abs(r.norm - w.norm).max())
for fam in ['N1', 'N2', 'N3', 'N4']:
    print(fam, nulls.check(w, nulls.make(w, meta, fam, 9000), meta, fam))
g = baselines.Graph(w, 0.99)
cl, sp = g.closeness(ids[0]), g.strongest(ids[0])
print('closeness max', cl.max(), 'strongest max', sp.max(),
      g.per_subclass(sp, banc.effector_sets(meta), ['front_leg_motor_neuron'], 'sum'))
try:
    import influence
    c = influence.Calculator(w.frame())
    x = c.solve([ids[0]])
    df2 = influence._IC.calculate_influence(c, [ids[0]])
    print('influence toy: lambda', c.lambda_max, 'alpha', c.alpha, 'max |fresh - reused|',
          np.abs(df2['Influence_score_(unsigned)'].to_numpy() - x).max())
except ImportError as e:
    print('influence not importable here:', e)
