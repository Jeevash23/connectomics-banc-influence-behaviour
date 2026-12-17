"""P5 endpoints (PROTOCOL.md, s. 6): macro-averaged one-vs-rest AUROC of class scores over eligible classes,
balanced accuracy of the top-scoring class, stratified bootstrap intervals and a label-permutation test.

Inputs: `labels`, a Series (type -> primary behaviour class) over the measurable labelled types, and score
tables, DataFrames (type x class) from predict.class_scores. Each table is turned once into an array aligned to
`labels`; resampling then works on row indices.
"""
import numpy as np
import pandas as pd

MIN_POS = 3    # a class is eligible with at least this many positive and this many negative types
MARGIN = 0.05
N_BOOT = 10_000
N_PERM = 10_000
BOOT_SEED = 20261018
PERM_SEED = 20261019


def eligible(labels, classes):
    n = labels.value_counts()
    return [c for c in classes if n.get(c, 0) >= MIN_POS and (len(labels) - n.get(c, 0)) >= MIN_POS]


class Task:
    def __init__(self, labels, classes):
        self.labels, self.classes = labels, list(classes)
        self.y = np.array([self.classes.index(c) if c in self.classes else -1 for c in labels])

    def array(self, scores):
        return scores.reindex(self.labels.index)[self.classes].to_numpy(float)


def _auroc(pos, neg):
    pos, neg = pos[~np.isnan(pos)], neg[~np.isnan(neg)]   # a class with no score (signature group dropped)
    if pos.size == 0 or neg.size == 0:
        return np.nan
    d = pos[:, None] - neg[None, :]
    return ((d > 0).sum() + 0.5 * (d == 0).sum()) / d.size


def per_class(S, y, k):
    return np.array([_auroc(S[y == j, j], S[y != j, j]) for j in range(k)])


def macro(S, y, k):
    return float(np.nanmean(per_class(S, y, k)))


def balanced_accuracy(S, y, k):
    """Mean recall over eligible classes of the top-scoring eligible class; types whose primary class is not
    eligible are left out of this endpoint."""
    keep = y >= 0
    pred = np.nanargmax(np.where(np.isnan(S[keep]), -np.inf, S[keep]), axis=1)
    yy = y[keep]
    return float(np.mean([(pred[yy == j] == j).mean() for j in range(k) if (yy == j).any()]))


def bootstrap_indices(labels, n=N_BOOT, seed=BOOT_SEED):
    """Resample types with replacement within each primary class (class sizes kept)."""
    rng = np.random.default_rng(seed)
    groups = [np.flatnonzero((labels == c).to_numpy()) for c in sorted(labels.unique())]
    return [np.concatenate([g[rng.integers(0, g.size, g.size)] for g in groups]) for _ in range(n)]


def summary(task, scores, boot):
    S, k = task.array(scores), len(task.classes)
    dist = [macro(S[ix], task.y[ix], k) for ix in boot]
    lo, hi = np.percentile(dist, [2.5, 97.5])
    return {'macro_auroc': macro(S, task.y, k), 'ci95': [float(lo), float(hi)],
            'per_class': dict(zip(task.classes, per_class(S, task.y, k).round(4).tolist())),
            'balanced_accuracy': balanced_accuracy(S, task.y, k)}


def contrast(task, scores_a, scores_b_list, boot):
    """Macro-AUROC of A minus the mean over the tables in B (null draws fixed), with a percentile bootstrap 95%
    interval over types, and the interpretation flags of PROTOCOL.md s. 6."""
    k = len(task.classes)
    A = task.array(scores_a)
    Bs = [task.array(s) for s in scores_b_list]
    def stat(ix):
        return macro(A[ix], task.y[ix], k) - np.mean([macro(B[ix], task.y[ix], k) for B in Bs])
    allix = np.arange(len(task.y))
    est = stat(allix)
    dist = np.array([stat(ix) for ix in boot])
    lo, hi = np.percentile(dist, [2.5, 97.5])
    return {'estimate': float(est), 'ci95': [float(lo), float(hi)],
            'clearly_above': bool(lo > 0 and est >= MARGIN),
            'within_margin': bool(lo > -MARGIN and hi < MARGIN)}


def permutation_p(task, scores, n=N_PERM, seed=PERM_SEED):
    """One-sided p for macro-AUROC against primary labels permuted among types."""
    rng = np.random.default_rng(seed)
    S, k = task.array(scores), len(task.classes)
    obs = macro(S, task.y, k)
    hits = sum(macro(S, rng.permutation(task.y), k) >= obs for _ in range(n))
    return {'observed': obs, 'p_one_sided': (hits + 1) / (n + 1), 'permutations': n}


def multilabel(classes_any, scores, classes, boot):
    """Secondary endpoint: a unit is positive for every class it was reported to evoke in any source.
    classes_any: Series (unit -> set of classes). Classes need MIN_POS positives and negatives."""
    units = classes_any.index
    Y = np.array([[c in classes_any[u] for c in classes] for u in units])
    keep = [j for j in range(len(classes)) if MIN_POS <= Y[:, j].sum() <= len(units) - MIN_POS]
    S = scores.reindex(units)[[classes[j] for j in keep]].to_numpy(float)
    Y = Y[:, keep]
    def stat(ix):
        return float(np.nanmean([_auroc(S[ix, j][Y[ix, j]], S[ix, j][~Y[ix, j]]) for j in range(len(keep))]))
    est = stat(np.arange(len(units)))
    lo, hi = np.percentile([stat(ix) for ix in boot], [2.5, 97.5])
    return {'classes': [classes[j] for j in keep], 'macro_auroc': est, 'ci95': [float(lo), float(hi)]}


def null_rank(task, measured, null_list):
    k = len(task.classes)
    m = macro(task.array(measured), task.y, k)
    v = np.array([macro(task.array(s), task.y, k) for s in null_list])
    return {'draws': int(v.size), 'draws_at_or_above_measured': int((v >= m).sum()),
            'null_min': float(v.min()), 'null_mean': float(v.mean()), 'null_max': float(v.max())}
