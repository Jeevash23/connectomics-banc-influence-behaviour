"""Influence as BANC computed it: ConnectomeInfluenceCalculator v0.4 (Ajabi, Bates and Drugowitsch; Zenodo
17693838, BSD-3-Clause), unsigned, count_thresh 5, input-normalised weights, W rescaled so that its largest real
eigenvalue is at most 0.99, steady state r = -(W~ - I)^-1 s, influence |r|.

The package's own methods build W, rescale it and solve. Two things differ in how they are called, and neither
should change the numbers (the pilot checks both):
- the wiring is passed as an in-memory edge list rather than read from an SQLite file;
- W is rescaled, and the GMRES/ILU solver set up, once per wiring rather than once per seed. With no silenced
  neurons, the package's calculate_influence() rebuilds the same rescaled matrix for every seed.

Adjusted influence (BANC's transform) is max(0, ln(raw) + 24), applied after summing raw influence over the
neurons of an effector sub-class.
"""
import numpy as np
import pandas as pd
from petsc4py import PETSc
from slepc4py import SLEPc
from InfluenceCalculator import InfluenceCalculator as _IC

ADJUST = 24.0


class Calculator(_IC):
    def __init__(self, elist):
        """elist: DataFrame with pre, post (root-ID strings), count and norm, for edges with count >= 5."""
        self.W_signed = False
        self.meta = pd.DataFrame({'root_id': pd.unique(np.hstack([elist['post'].to_numpy(),
                                                                  elist['pre'].to_numpy()]))})
        self._create_neuron_W_id_mapping(elist)
        self._create_sparse_W(elist)
        self.W_norm = self.W.copy()
        self._normalize_W(self.W_norm)
        self.ksp = PETSc.KSP().create()
        self.ksp.setOperators(self.W_norm)
        self.ksp.setType(PETSc.KSP.Type.GMRES)
        self.ksp.getPC().setType(PETSc.PC.Type.ILU)
        self.ksp.setUp()
        self.ids = np.array([self.id_to_index.inv[i] for i in range(self.n_neurons)], dtype=object)

    def _normalize_W(self, W_norm):
        """The package's _normalize_W, also keeping the eigenvalue and the scale factor."""
        eps = SLEPc.EPS().create()
        eps.setOperators(W_norm)
        eps.setProblemType(SLEPc.EPS.ProblemType.NHEP)
        eps.setDimensions(1)
        eps.setWhichEigenpairs(SLEPc.EPS.Which.LARGEST_REAL)
        eps.setFromOptions()
        eps.solve()
        if eps.getConverged() < 1:
            raise RuntimeError("Eigenvalue solver did not converge")
        eig_val_largest = eps.getEigenvalue(0).real
        self.lambda_max, self.alpha = float(eig_val_largest), 1.0
        if eig_val_largest > 0.99:
            self.alpha = 0.99 / eig_val_largest
            W_norm.scale(self.alpha)
        W_norm.shift(-1.0)

    def solve(self, seed_ids):
        """Raw influence of a unit signal at the seed neurons on every neuron, in matrix-index order."""
        seed_vec = np.zeros(self.n_neurons)
        idx = [self.id_to_index[s] for s in seed_ids if s in self.id_to_index]
        if not idx:
            return np.zeros(self.n_neurons)
        seed_vec[idx] = 1
        b = PETSc.Vec().createWithArray(-seed_vec, comm=PETSc.COMM_SELF)
        x = self.W_norm.createVecRight()
        self.ksp.solve(b, x)
        return np.abs(np.real(x.getArray().copy()))

    def aggregator(self, sets, order):
        """Matrix summing raw influence over each effector sub-class's neurons (rows in `order`)."""
        from scipy import sparse
        rows, cols = [], []
        for r, k in enumerate(order):
            ix = [self.id_to_index[i] for i in sets.get(k, []) if i in self.id_to_index]
            rows += [r] * len(ix)
            cols += ix
        return sparse.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(order), self.n_neurons))


def adjusted(raw):
    raw = np.asarray(raw, dtype=float)
    with np.errstate(divide='ignore'):
        return np.maximum(0.0, np.log(raw) + ADJUST)
