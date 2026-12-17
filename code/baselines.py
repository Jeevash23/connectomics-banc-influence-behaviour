"""Wiring baselines for P5, computed on the measured wiring only.

B1 hop distance     for each effector sub-class, the mean over its neurons of 1/h, where h is the fewest directed
                    hops from the seed neuron over edges with count >= 5 (unreachable neurons contribute 0).
B2 output neuropil  for each effector group, the fraction of the seed neuron's output synapses (v2 synapse table,
                    the set BANC's edgelist was built from) that lie in that group's neuropils.
B3 strongest path   for each effector sub-class, the sum over its neurons of the largest product of rescaled
                    weights (alpha * norm, as in influence) along any single directed path from the seed. This is
                    influence with every path but the strongest removed. Adjusted like influence.
"""
import numpy as np
import pandas as pd
from scipy import sparse
from scipy.sparse import csgraph


class Graph:
    def __init__(self, wiring, alpha):
        """wiring: banc.Wiring (count >= 5 edges); alpha: the influence rescaling factor for this wiring."""
        ids = pd.unique(np.hstack([wiring.post, wiring.pre]))
        self.index = pd.Series(np.arange(ids.size), index=ids)
        self.ids = ids
        i = self.index.reindex(wiring.pre).to_numpy()
        j = self.index.reindex(wiring.post).to_numpy()
        n = ids.size
        w = pd.DataFrame({'i': i, 'j': j, 'w': alpha * wiring.norm}).groupby(['i', 'j'], sort=False)['w'].sum()
        ii, jj = w.index.get_level_values(0).to_numpy(), w.index.get_level_values(1).to_numpy()
        self.hops = sparse.csr_matrix((np.ones(ii.size), (ii, jj)), shape=(n, n))
        # A weight of 1 (alpha = 1 and a neuron's whole input from one partner) would cost 0, which a sparse
        # matrix would read as no edge, so costs are floored at 1e-12.
        self.cost = sparse.csr_matrix((np.maximum(-np.log(w.to_numpy()), 1e-12), (ii, jj)), shape=(n, n))

    def seeds(self, seed_ids):
        return [int(self.index[s]) for s in seed_ids if s in self.index.index]

    def closeness(self, seed_id):
        ix = self.seeds([seed_id])
        if not ix:
            return None
        h = csgraph.shortest_path(self.hops, method='D', unweighted=True, indices=ix[0])
        with np.errstate(divide='ignore'):
            c = np.where(np.isfinite(h) & (h > 0), 1.0 / h, 0.0)
        return c

    def strongest(self, seed_id):
        ix = self.seeds([seed_id])
        if not ix:
            return None
        d = csgraph.dijkstra(self.cost, indices=ix[0])
        p = np.exp(-d)
        p[ix[0]] = 0.0
        return p

    def per_subclass(self, vec, sets, order, how):
        out = np.zeros(len(order))
        for r, k in enumerate(order):
            ix = self.index.reindex(sets.get(k, [])).dropna().to_numpy(np.int64)
            if ix.size:
                out[r] = vec[ix].mean() if how == 'mean' else vec[ix].sum()
        return out


def neuropil_fractions(synapses, groups):
    """synapses: DataFrame with pre (root ID) and neuropil; groups: neuropil label -> effector group.
    Returns DataFrame (pre x group) of the fraction of each neuron's output synapses in each group's neuropils."""
    g = synapses['neuropil'].map(groups).fillna('none')
    tab = pd.crosstab(synapses['pre'], g)
    return tab.div(tab.sum(axis=1), axis=0).drop(columns=['none'], errors='ignore')
