# The programs

Python 3.9 or later, standard library only, no packages. Run them from the root of the repository.
Every program prints a fixed text and raises an error instead of printing it if any inequality fails.
All decisions are made in integer or exact rational arithmetic. Floating point appears only in the
numbers that are printed.

| Program | What it establishes | Expected output | Time |
|---|---|---|---|
| [check.py](check.py) | the finite part of [PROOF.md](../PROOF.md), Section 11: parts A to D, needed for Theorem 1 ($k\ge32$, all $n\ge2k+1$). Part E is a control | [expected/check.txt](expected/check.txt) | 1.5 to 3 min |
| [astra/verify643.py](astra/verify643.py) | the range $2k+1\le n\le3k$ for $6\le k < 200$ in [referees/reviewed_text_base_range.md](../referees/reviewed_text_base_range.md). PROOF.md does not need it: it proves this range for $k\ge32$ in its own Section 5. It is needed for $6\le k\le31$ in the table of [EXTENSION.md](../EXTENSION.md) | [expected/astra_base.txt](expected/astra_base.txt) | 1 s |
| [astra/verify643b.py](astra/verify643b.py) | the finite checks of [referees/reviewed_text.md](../referees/reviewed_text.md). It prints the last $n$ covered for $k\le12$, which is where the table of EXTENSION.md comes from, and verifies $4\le k\le299$. Imports `astra/ranges643b.py`, which drives the interval checks | [expected/astra_main.txt](expected/astra_main.txt) | 25 s |
| [astra/verify643c.py](astra/verify643c.py) | [EXTENSION.md](../EXTENSION.md), Sections 3 and 4: all $n$ for $10\le k\le31$, and the ends $55,128,289,641$ for $k=5,6,7,8$. Imports `astra/verify643b.py` | [expected/astra_extension.txt](expected/astra_extension.txt) | 1 s |
| [astra/ends643c.py](astra/ends643c.py) | [EXTENSION.md](../EXTENSION.md), Section 5: the restarts without induction, $k=7$ from $n=10^6$, $k=8$ from $60000$, $k=9$ from $20000$. Imports `astra/verify643c.py` | [expected/astra_restart.txt](expected/astra_restart.txt) | 1 s |
| [referee/small_k.py](referee/small_k.py) | a second, independently written check of the ranges that `astra/verify643b.py` covers for $k\le31$, and of the base range for $6\le k\le31$ | [expected/referee_small_k.txt](expected/referee_small_k.txt) | 1 min |

Nothing in [EXTENSION.md](../EXTENSION.md), Section 2 (the proof for $k\ge10^4$) needs a program.

The programs for the completion from $k=10$ down to $k=4$, which is
[EXTENSION_K4.md](../EXTENSION_K4.md), are in [k4/](k4/), with their own table, expected output and
run commands in [k4/README.md](k4/README.md). They are run from inside that folder.

    python3 -B -I scripts/check.py
    python3 -B -I scripts/referee/small_k.py
    python3 -B scripts/astra/verify643.py
    python3 -B scripts/astra/verify643b.py
    python3 -B scripts/astra/verify643c.py
    python3 -B scripts/astra/ends643c.py

The programs under `astra/` import each other, so they are run without `-I`, which keeps their own
directory on the import path. Each run can be compared with its expected output, for example

    python3 -B scripts/astra/verify643c.py | diff scripts/expected/astra_extension.txt -

The output was produced with CPython 3.9.6 and 3.13.15 on macOS, and the two agree. The programs use
`math.comb`, which needs Python 3.8 or later.

## What the programs do not do

They settle finitely many $(k,n)$, by intervals of $n$ where one argument covers a whole interval at
once. They cannot test the analytic parts, which are the estimates for $k\ge200$ in Section 5.4 of
PROOF.md, for $k\ge300$ in Sections 6 to 8, the whole of Section 9, and Section 2 of EXTENSION.md.
Those were derived by hand and read by the referees. Part E of `check.py` evaluates some of them at
sampled values of $k$ as a control only.
