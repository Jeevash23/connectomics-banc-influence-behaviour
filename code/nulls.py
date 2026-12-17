"""Null wirings for P5, adapted from P1's four families (P1-null-wiring-benchmark/code/nulls.py) to BANC.

Every family rewires only the edges that enter BANC's influence (count >= 5) and keeps the neuron set and the
number of such edges. Weights are then recomputed by BANC's rule (banc.renormalise): count / total input of the
receiving neuron, whose sub-threshold and non-proofread input stays with it. Each draw has its own fixed seed,
built from the project code 5, the family and the draw number.

N1 weight shuffle     permute synapse counts across all edges. Keeps every connected pair; removes which pair
                      has which strength.
N2 degree-preserving  permute postsynaptic ends across all edges; each edge keeps its presynaptic neuron and
                      count. Keeps every neuron's out-degree, out-strength and in-degree (directed configuration
                      null). Removes partners and cell-type structure.
N3 cell-type block    as N2, but postsynaptic ends are permuted only among edges with the same (presynaptic label,
                      postsynaptic label). The label is cell_type, or for untyped neurons the finest of
                      cell_sub_class, cell_class or super_class that is set (else one 'unlabelled' group). Also
                      keeps edge and synapse counts between every pair of labels.
N4 boundary           edges out of afferent (sensory) neurons and edges into efferent (effector) neurons stay
                      fixed; the remaining interior edges get N2's permutation among themselves (after Park 2026).
                      A descending neuron's direct synapses onto effectors are therefore kept.
Self-loops and repeated pairs created by permutation are kept (repeated pairs add in W); check() reports them.
"""
import numpy as np
import pandas as pd

import banc

FAMILY_CODE = {'N1': 1, 'N2': 2, 'N3': 3, 'N4': 4}
PROJECT_CODE = 5


def labels(meta):
    """Root ID -> N3 block label (level-prefixed so names at different levels cannot collide)."""
    out = pd.Series('unlabelled', index=meta.index, dtype=object)
    for col in ['super_class', 'cell_class', 'cell_sub_class', 'cell_type']:
        v = meta[col]
        ok = v.notna() & (v.astype(str) != '')
        out[ok] = col + ':' + v[ok].astype(str)
    return out


def _permute_within(groups, values, rng):
    """Permute values among positions with the same group key (P1's rule)."""
    base = np.argsort(groups, kind='stable')
    shuffled = np.lexsort((rng.random(groups.size), groups))
    out = values.copy()
    out[base] = values[shuffled]
    return out


def _codes(keys):
    return pd.factorize(keys)[0].astype(np.int64)


def block_keys(meta, pre, post):
    lab = labels(meta)
    a = lab.reindex(pre).fillna('unlabelled').reset_index(drop=True)
    b = lab.reindex(post).fillna('unlabelled').reset_index(drop=True)
    return (a + '|' + b).to_numpy()


def make(measured, meta, family, draw):
    rng = np.random.default_rng([PROJECT_CODE, FAMILY_CODE[family], int(draw)])
    pre, post, count = measured.pre, measured.post, measured.count
    if family == 'N1':
        new_post, new_count = post, count[rng.permutation(count.size)]
    elif family == 'N2':
        new_post, new_count = post[rng.permutation(post.size)], count
    elif family == 'N3':
        groups = _codes(block_keys(meta, pre, post))
        new_post, new_count = _permute_within(groups, post, rng), count
    elif family == 'N4':
        fixed = boundary_mask(meta, pre, post)
        new_post = _permute_within(fixed.astype(np.int64), post, rng)
        new_post[fixed] = post[fixed]
        new_count = count
    else:
        raise ValueError(family)
    return banc.renormalise(measured, pre, new_post, new_count)


def boundary_mask(meta, pre, post):
    flow = meta['flow']
    return (flow.reindex(pre).to_numpy() == 'afferent') | (flow.reindex(post).to_numpy() == 'efferent')


def check(measured, null, meta, family):
    """Statistics a family should keep (True) and how much wiring it changed."""
    def deg(a): return pd.Series(a).value_counts().sort_index()
    def strength(a, c): return pd.Series(c, index=a).groupby(level=0).sum().sort_index()
    km = pd.Series(measured.pre).astype(str) + '>' + pd.Series(measured.post).astype(str)
    kn = pd.Series(null.pre).astype(str) + '>' + pd.Series(null.post).astype(str)
    res = {
        'edges': int(null.pre.size),
        'out_degree_same': bool(deg(measured.pre).equals(deg(null.pre))),
        'in_degree_same': bool(deg(measured.post).equals(deg(null.post))),
        'out_strength_same': bool(strength(measured.pre, measured.count).equals(strength(null.pre, null.count))),
        'in_strength_same': bool(strength(measured.post, measured.count).equals(strength(null.post, null.count))),
        'count_multiset_same': bool(np.array_equal(np.sort(measured.count), np.sort(null.count))),
        'pairs_retained': float(kn.isin(set(km)).mean()),
        'self_loops': int((null.pre == null.post).sum()),
        'repeated_pairs': int(kn.size - kn.nunique()),
        'max_row_weight_sum': float(pd.Series(null.norm, index=null.post).groupby(level=0).sum().max()),
    }
    def blocks(w):
        return pd.Series(block_keys(meta, w.pre, w.post)).value_counts().sort_index()
    res['label_block_counts_same'] = bool(blocks(measured).equals(blocks(null)))
    fm = boundary_mask(meta, measured.pre, measured.post)
    fn = boundary_mask(meta, null.pre, null.post)
    res['boundary_edges_same'] = bool(np.array_equal(np.sort(km[fm].to_numpy()), np.sort(kn[fn].to_numpy())))
    return res
