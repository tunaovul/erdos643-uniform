"""Optional generation of cert643e.txt with NumPy and SciPy.

Run python3 search643e.py 24 44 and redirect stdout to a candidate file.
The optimizer only suggests rows. verify643e.py checks them in exact arithmetic.
"""
from fractions import Fraction as F
from itertools import groupby
from math import comb
import sys
from warnings import filterwarnings

import numpy as np
from scipy.optimize import linprog

from verify643e import constraints, cost, obj, survives, target

# SciPy forwards this option directly to HiGHS.
filterwarnings("ignore", message="Unrecognized options.*threads")

PARAMETERS = (
    (190, 100, 88), (200, 100, 88), (165, 98, 91), (220, 99, 90),
    (130, 99, 90), (148, 100, 87), (225, 99, 91), (140, 98, 83),
)


def propose(n, l, r, tolerance):
    """Maximize the smaller endpoint margin subject to (14)."""
    N = n-3
    S = comb(n-1, 3)
    pts = list(constraints(n, l, r))
    mat = np.array([[1, w/N, float(p), float(q), float(ex), -w/N*(float(p)+w/S)]
                    for w, h, p, q, ex in pts])
    ends = np.array([obj(n, l, r, z) for z in (l, r)], dtype=float)
    rows = np.vstack((np.column_stack((-mat, np.zeros(len(mat)))),
                      np.column_stack((ends, np.ones(2)))))
    # Nonnegative coefficients on both hit counts also suffice in the search.
    limits = [(None, None)]*2 + [(0, None)]*4 + [(None, None)]
    for param in PARAMETERS:
        targ = np.array([float(target(n, z, *param)) for z in (l, r)])
        costs = np.array([float(cost(n, *param, w, h)) for w, h, *_ in pts])
        sol = linprog([0]*6 + [-1], A_ub=rows, b_ub=np.concatenate((-costs, targ)),
                      bounds=limits, method="highs", options={"threads": 1})
        if sol.success and sol.x[-1] > tolerance:
            coeff = [round(float(x)*10**7) for x in sol.x[:6]]
            coeff[0] += 20  # allow for rounding at vertices
            return (*param, *coeff)
    return None


def make(n):
    S = comb(n-1, 3)

    def cover(lo, hi):
        row = propose(n, F(lo, S), F(hi, S), .008 if lo < hi else .00001)
        if row is not None:
            print(n, lo, hi, *row, flush=True)
        elif lo < hi:
            mid = (lo+hi)//2
            cover(lo, mid)
            cover(mid+1, hi)
        else:
            raise ArithmeticError("no certificate", n, lo)

    # The difference between index and degree is constant on each run.
    for _, run in groupby(enumerate(survives(n)), key=lambda item: item[1]-item[0]):
        degrees = [d for _, d in run]
        cover(degrees[0], degrees[-1])


if __name__ == "__main__":
    start, stop = map(int, sys.argv[1:])
    for n in range(start, stop+1):
        make(n)
