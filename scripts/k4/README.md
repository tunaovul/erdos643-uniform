# The programs for k = 4 to 9

These programs settle the finite and the tail checks of [EXTENSION_K4.md](../../EXTENSION_K4.md),
which completes the formula for $k=4,\dots,9$ and all $n\ge2k+1$. They were written by the author of
the reviewed texts D and E, GPT-6.3 Astra, and are kept unchanged except for three docstrings (see
below). Python 3.9 or later. The proof programs need only the standard library.

Run them from inside this folder. Every proof program prints a fixed text and raises an
`ArithmeticError` instead if any inequality fails. All decisions are made in integer or exact
rational arithmetic (`fractions.Fraction`, and `math.isqrt` for square roots rounded in the safe
direction). Floating point appears only in printed numbers and in the additional tests marked as
such below.

## What each program establishes

| Program | What it establishes | Expected output | Time |
|---|---|---|---|
| [verify643d.py](verify643d.py), with [cert643d.py](cert643d.py) and [quart643d.py](quart643d.py) | **Part I of the proof**, [EXTENSION_K4.md](../../EXTENSION_K4.md), Sections 2 to 6. The 14 rows of the certificate: $k=5,\dots,9$ from the first $n$ after the earlier texts ($56,129,290,642,1404$) to infinity, and $k=4$ from $n=126$ to infinity. The rows ending in `inf` use one set of frozen bounds for the whole tail (Section 3.1 says why one evaluation per row suffices) | [expected/verify643d.txt](expected/verify643d.txt) | 20 to 35 s |
| [verify643e.py](verify643e.py), with [cert643e.txt](cert643e.txt) | **Part II of the proof**, [EXTENSION_K4.md](../../EXTENSION_K4.md), Section 7: $k=4$ and $24\le n\le125$. For $24\le n\le44$ it checks the 68 affine certificate rows of `cert643e.txt` (Section 7.7) by induction on $n$, for $45\le n\le125$ the shorter test, which uses no induction above $n=23$. Imports `coarse4` and `check` from `cert643d.py` | [expected/verify643e.txt](expected/verify643e.txt) | 10 to 20 s |
| [stress643d.py](stress643d.py) | additional falsification tests of the counting steps of Part I: the degree and moment estimates, the exact off-diagonal identity with random weights, the trace restriction and the orientation counts, on all 1024 choices of one triple per opposite pair on six points, on random intersecting systems and on greedy admissible families. Partly floating point | [expected/stress643d.txt](expected/stress643d.txt) | 90 to 100 s |
| [audit643d.py](audit643d.py) | additional tests of the rank-four refinements of Part I on the same triple systems and on random subfamilies, and of the rational estimates at consecutive and exponentially spaced $n$ | [expected/audit643d.txt](expected/audit643d.txt) | under 1 s |
| [audit643e.py](audit643e.py) | a second exact check of the arithmetic of Part II: it recomputes the spectral test with integer centred degrees, the reciprocal charges by direct summation, all pairwise intersections of the boundary lines of (13) in the original coordinates, the inequalities (14) at those points and the endpoint comparisons, and it rechecks every matching exclusion behind the local caps for $24\le n\le125$ | [expected/audit643e.txt](expected/audit643e.txt) | 8 to 15 s |
| [stress643e.py](stress643e.py) | additional tests of Part II: maximal intersecting systems of triples on seven points, the graph inequality (8), the graph loss near its breakpoints, and on small admissible families the weighted groups, the matching charges and selected pair counts. The loss probes are floating point | [expected/stress643e.txt](expected/stress643e.txt) | 2 s |
| [search643e.py](search643e.py) | **not part of the proof.** It proposes the coefficients of `cert643e.txt` by floating-point linear programming. Needs NumPy and SciPy. No decision depends on it, since `verify643e.py` checks the saved rows in exact arithmetic | its output is `cert643e.txt` itself | 25 s |

How to read the output. In `verify643d.txt` the columns are $k$, the first and the last $n$ of a
row, and the smallest surplus of the weighted low-degree contradiction in that row, multiplied by
$10^6$ and rounded down. In `verify643e.txt` the first 21 lines give $n$, the number of integer
degrees that survive the spectral and the local tests, the number of certificate rows used, and the
smallest endpoint surplus, multiplied by $10^6$ and rounded down. The last three lines give the first
and the last $n$ of a block, then the largest near-star threshold rounded up and the smallest margins
of the low-degree and of the centred test rounded down, all three multiplied by $10^6$.

## Running them

    cd scripts/k4
    python3 -B verify643d.py
    python3 -B verify643e.py
    python3 -B stress643d.py
    python3 -B audit643d.py
    python3 -B audit643e.py
    python3 -B stress643e.py

The programs import each other, so they are run without `-I`, which keeps this folder on the import
path. Each run can be compared with its expected output, for example

    python3 -B verify643e.py | diff expected/verify643e.txt -

The optional search is run with NumPy and SciPy installed, and its output can be compared with the
certificate:

    python3 -B search643e.py 24 44 | diff cert643e.txt -

All six expected outputs were reproduced exactly, from this folder, with CPython 3.9.6 and with
CPython 3.13.15 on macOS. The times in the table cover both, the faster one being 3.13. The search
was run with CPython 3.13.15, NumPy 2.5.5 and SciPy 1.18.1, and its 68 rows were identical to
`cert643e.txt`. The referees' own reruns are described in
[referees/review_D.md](../../referees/review_D.md) and
[referees/review_E2.md](../../referees/review_E2.md).

**Where Part I stops.** The parameters of Part I fail just below $n=126$ for $k=4$. To see this,
run from this folder

```
python3 -B -c "from quart643d import finite4; finite4(125, verbose=True)"
```

It prints the low-degree intervals at $n=125$ and stops with an `ArithmeticError` on the last one,
$[0.68,0.69]$, whose surplus is $-0.005056$. This failure says nothing about whether a
counterexample exists. It is why Part II treats $24\le n\le125$ by a different argument.

**What was changed.** Only docstrings, so that they name the files of this repository: in
`verify643d.py` and `verify643e.py` the internal names of the reviewed texts were replaced by
"Part I (or Part II) of EXTENSION_K4.md", the instruction "Run from the report directory" became
"Run from scripts/k4", and "Python 3.10+" became "Python 3.9+" in `verify643e.py` and
`stress643e.py`, because the programs run unchanged on 3.9.6. No line of code was changed.

## What the programs do not do

`verify643d.py` and `verify643e.py` are the certificates. They check finitely many inequalities
between explicit rational numbers, and rows ending in `inf` by bounds that are frozen at the start
of the row. They cannot test the derivation of those inequalities, which is the text of
[EXTENSION_K4.md](../../EXTENSION_K4.md) and was read by the referees.

The four programs `stress643d.py`, `audit643d.py`, `audit643e.py` and `stress643e.py` are additional
checks and not part of the proof. The stress tests run on small families, far below the sizes where
the new claims start, so they test individual inequalities and not the final contradictions.
`audit643e.py` is exact, but it shares the local caps, the bound from (5) and the column losses
(the routines `local`, `bounds`, `cost` and `flex`) with `verify643e.py`, so it is an independent
check of the arithmetic and not of the derivation. `search643e.py` only proposes certificate rows.
