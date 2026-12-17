"""BANC v888 wiring and annotations, as used for BANC's influence scores (Bates et al., Nature 2026).

Wiring: `banc_888_proofread_influence.sqlite` from the public SJCABS bucket. It is the file BANC's influence
pipeline built and used (bancpipeline, banc/influence/banc-build-influence.R): the v2 simple edgelist restricted
to proofread and roughly proofread neurons, 143,837 neurons and 11,483,393 edges. `norm` is count / post_count,
where post_count is the postsynaptic neuron's total input synapse count over the full v2 edgelist.

Influence uses only edges with at least 5 synapses (count_thresh = 5), weighted by `norm`.
Effector sub-classes follow BANC's aggregator (banc/influence/banc-aggregate-influence.R): neurons whose
`flow` is "efferent" and whose `cell_sub_class` is set.
"""
import sqlite3
from dataclasses import dataclass

import numpy as np
import pandas as pd

COUNT_THRESH = 5
NORM_DECIMALS = 6   # the SQLite file stores norm rounded to 6 decimal places (checked in the pilot)
BUCKET = 'https://storage.googleapis.com/lee-lab_brain-and-nerve-cord-fly-connectome/compiled_data/'
# Meta columns derived from influence or behaviour curation. Code that maps outcomes to BANC types must not read them.
UNBLINDING_COLUMNS = ['cluster', 'manual_cluster', 'super_cluster', 'cns_network', 'cell_function',
                      'cell_function_detailed'] + [f'seed_{i:02d}' for i in range(1, 15)]


@dataclass
class Wiring:
    """Edges with count >= COUNT_THRESH, in the SQLite file's row order."""
    pre: np.ndarray        # root IDs (str)
    post: np.ndarray
    count: np.ndarray      # int64 synapse counts
    norm: np.ndarray       # float64 weights used to build W
    in_total: dict         # root ID -> total input synapses (post_count) for every postsynaptic neuron

    def frame(self):
        return pd.DataFrame({'pre': self.pre, 'post': self.post, 'count': self.count, 'norm': self.norm})


def load_measured(sqlite_path):
    con = sqlite3.connect(sqlite_path)
    e = pd.read_sql_query(f'SELECT pre, post, count, norm, post_count FROM edgelist_simple '
                          f'WHERE count >= {COUNT_THRESH}', con)
    tot = pd.read_sql_query('SELECT post, MIN(post_count) AS lo, MAX(post_count) AS hi '
                            'FROM edgelist_simple GROUP BY post', con)
    con.close()
    if not (tot['lo'] == tot['hi']).all():
        raise ValueError('post_count is not constant within a postsynaptic neuron')
    in_total = dict(zip(tot['post'], tot['hi'].astype(float)))
    return Wiring(e['pre'].to_numpy(), e['post'].to_numpy(), e['count'].to_numpy(np.int64),
                  e['norm'].to_numpy(np.float64), in_total)


def renormalise(measured, pre, post, count):
    """Weights for a rewired copy of the thresholded wiring, by the same rule as the measured weights.

    A neuron's total input is its measured total minus its measured thresholded input, plus its thresholded
    input in the rewired copy. Its sub-threshold and non-proofread inputs thus stay with it, and each weight
    is count / total input, as in BANC's `norm`, rounded to NORM_DECIMALS places as in the SQLite file.
    """
    m_in = pd.Series(measured.count, index=measured.post).groupby(level=0).sum()
    n_in = pd.Series(count, index=post).groupby(level=0).sum()
    base = pd.Series(measured.in_total)
    rest = base.sub(m_in, fill_value=0.0)
    total = rest.add(n_in, fill_value=0.0)
    norm = np.round(count / total.reindex(post).to_numpy(), NORM_DECIMALS)
    return Wiring(pre, post, count, norm, total.to_dict())


def load_meta(path):
    meta = pd.read_feather(path)
    meta = meta.drop(columns=[c for c in UNBLINDING_COLUMNS if c in meta.columns])
    return meta.set_index('banc_888_id', drop=False)


def effector_sets(meta):
    """Effector sub-class -> array of root IDs, by BANC's aggregator rule."""
    eff = meta[(meta['flow'] == 'efferent') & meta['cell_sub_class'].notna()]
    return {k: g.index.to_numpy() for k, g in eff.groupby('cell_sub_class')}


def is_descending(meta):
    return meta['super_class'].fillna('').str.contains('descend', case=False)
