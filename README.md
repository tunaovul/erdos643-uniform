# Distinct unions of disjoint pairs, for all n at once

December 2026. Not peer reviewed. **No human expert has checked these results.** The formula itself,
the size of the largest family for every $k\ge4$ and $n\ge2k+1$, is also proved in Lean 4 against the
formal-conjectures definitions, see [lean/](lean/). The uniqueness of the extremal families is not.

**This does not solve Erdős problem [#643](https://www.erdosproblems.com/643).** The problem as it is
posed there asks for each fixed $k$ and large $n$, and that question was settled before this work, by
Huang, Ma and Yang and, independently, by Yilin Liu, for every $k\ge4$. The case $k=3$ was treated by
L. Zhang and by Liu, and there the formula fails for infinitely many $n$. What is here is a different regime of the same formula:
the answer for **every** $n\ge2k+1$ at once, for every $k\ge4$, with no "sufficiently large"
anywhere. See [what was known](#what-was-known) and
[what is new, as far as we found](#what-is-new-as-far-as-we-found).

The proofs were found by an AI model, GPT-6.3 Astra, and refereed by AI models of a different family,
Claude. **No human expert has read them.**

## The problem

Fix $k$ and take a family of $k$-element subsets of $\lbrace1,\dots,n\rbrace$. Call it *admissible*
if no set of $2k$ points can be split into two members of the family in two different ways. In other
words, all the unions of disjoint pairs of members are distinct.

A small example with $k=3$ and $n=7$. The triples $\lbrace1,2,3\rbrace$ and $\lbrace4,5,6\rbrace$ are
disjoint, and so are $\lbrace1,2,4\rbrace$ and $\lbrace3,5,6\rbrace$. Both pairs have the union
$\lbrace1,2,3,4,5,6\rbrace$, so a family that contains all four triples is not admissible. How large
can an admissible family be? Take all $\binom62=15$ triples through the point $1$ — no two of them
are disjoint, so they create no union at all — and add two disjoint triples that avoid the point $1$,
say $\lbrace2,3,4\rbrace$ and $\lbrace5,6,7\rbrace$. That family has $17$ members, and $17$ is the
true maximum for $k=3$, $n=7$.

The general guess is the same construction, and this is Erdős problem #643, a conjecture of Füredi:
a **full star** at a point $x$, meaning all $\binom{n-1}{k-1}$ of the $k$-sets through $x$, together
with a **maximum matching** of $\lfloor(n-1)/k\rfloor$ pairwise disjoint $k$-sets that avoid $x$.
There is a second construction of the same size when $k$ divides $n$: take the first one, let $Y$ be
the $k-1$ points off $x$ that the matching misses, and exchange the star edge
$\lbrace x\rbrace\cup Y$ for the set $Y\cup\lbrace a\rbrace$, where $a$ is a matched point.

> **Theorem.** Let $k\ge4$ and $n\ge2k+1$. Every admissible family of $k$-element subsets of
> $\lbrace1,\dots,n\rbrace$ has at most
>
> $$\binom{n-1}{k-1}+\left\lfloor\frac{n-1}k\right\rfloor$$
>
> members, and equality holds exactly for those two constructions.

The theorem was reached in three steps, and the three are checked to different depths.
**Theorem 1** is the statement for $k\ge32$, proved in [PROOF.md](PROOF.md). **Theorem 2** lowers
this to $k\ge10$, in [EXTENSION.md](EXTENSION.md). **Theorem 3** is the statement above, for every
$k\ge4$, in [EXTENSION_K4.md](EXTENSION_K4.md). The bound $k\ge4$ cannot be lowered: for $k=3$ the
formula is false for infinitely many $n$, see [what was known](#what-was-known).

On the page of the problem the quantity is the *forcing threshold* $f(n;k)$, the least size that
forces two disjoint pairs with the same union. It is this maximum plus one.

## The results, and how far each one was checked

Each row of the table is proved in the document named there and was read by the referees named
there. The percentages are the referees' own estimates of the probability that the result is
correct. They are not ours. A referee's percentage covers what that referee read, with the earlier
ranges taken as given, so the whole theorem is less certain than any one row.

| $k$ | $n$ | Proof | Referees | Confidence |
|---|---|---|---|---|
| $\ge32$ | all $n\ge2k+1$ (**Theorem 1**) | [PROOF.md](PROOF.md), complete and self-contained | **two**, B1 and B2, independent of each other and of the author. Each re-derived every step, and one of them rewrote the whole proof in its own way | **about 95%** |
| $\ge10^4$ | all $n\ge2k+1$, by a second proof with no computation at all | [EXTENSION.md](EXTENSION.md), Section 2 | one, C | about 95% |
| $10$ to $31$ | all $n\ge2k+1$ (with the rows above, **Theorem 2**) | [EXTENSION.md](EXTENSION.md), Section 3, resting on two earlier texts for small $n$ | one, C, for the new part | **about 91%** for Theorem 2 |
| $\ge6$ | $2k+1$ to $3k$ | [referees/reviewed_text_base_range.md](referees/reviewed_text_base_range.md). PROOF.md reproves this range for $k\ge32$ | one, A | about 98% |
| $4$ to $31$ | from $2k+1$ up to a table entry ($23$ for $k=4$, $1403$ for $k=9$) | [referees/reviewed_text.md](referees/reviewed_text.md), with the programs checked twice | B1 and B2 | not estimated separately |
| $5$ to $8$ | up to $55,128,289,641$ | [EXTENSION.md](EXTENSION.md), Section 4 | one, C | 92% to 94% |
| $5$ to $9$ | from $56,129,290,642,1404$ on | [EXTENSION_K4.md](EXTENSION_K4.md), Part I (Sections 2 to 6) | one, D | **85%** for every $k\ge5$, 88% for each of $k=6,7,8,9$ and 85% for $k=5$ |
| $4$ | from $126$ on | [EXTENSION_K4.md](EXTENSION_K4.md), Part I | one, D | 80%, with thin margins at $n=126$ |
| $4$ | $24$ to $125$ | [EXTENSION_K4.md](EXTENSION_K4.md), Part II (Section 7) | **three**, E, E2 and E3. E read all of it in 20 minutes and left three steps unchecked (70%), E2 checked two of them and E3 the third | **90%** after all three |

The letters are the reports in [referees/](referees/), listed in
[referees/README.md](referees/README.md). So: Theorem 1 is the result with two referees. Theorem 2
lowers the threshold to $k\ge10$ with one. Theorem 3 lowers it to $k\ge4$, again with one referee for
each new range, except the last row, which three referees read in parts. The referees of Theorem 3
read texts D and E as their author wrote them. EXTENSION_K4.md is a rewrite of them that works in
every repair they asked for, and it has not been reviewed again.

No range with $k\ge4$ and $n\ge2k+1$ is left open.

## What was known

- **Z. Füredi (1984)** introduced the problem and proved bounds of the right order. The conjecture
  that the two constructions above are optimal is his.
- **D. Mubayi and J. Verstraëte (2004)** and **O. Pikhurko and J. Verstraëte (2009)** sharpened the
  bounds for families without generalized 4-cycles, which is the same condition.
- **H. Huang, J. Ma and T. Yang** ([arXiv:2609.37744](https://arxiv.org/abs/2609.37744), 29 September
  2026) and, independently, **Yilin Liu** (manuscript of 27 September 2026, with a Lean package)
  proved the conjecture: for each **fixed** $k\ge4$ and all sufficiently large $n$, the maximum is
  the value above, with the two extremal families. Neither states an explicit threshold on $n$.
- For $k=3$, **L. Zhang** ([arXiv:2610.34038](https://arxiv.org/abs/2610.34038), 25 October 2026) and
  Liu prove that the maximum is at most $\binom n2$ for every $n$. Zhang shows that this is attained
  for all $n\ge5$ with $n\equiv1,5\pmod{20}$, which is more than the formula above, so the formula
  fails for infinitely many $n$ when $k=3$.

## What is new, as far as we found

One thing only: **the statement for all $n\ge2k+1$ at once, now for every $k\ge4$.** The earlier work
needs $n$ large for each fixed $k$ and gives no threshold. Reading a threshold out of the written proof of
Huang, Ma and Yang gives something like $n\ge k^{70k}$, and Liu's quantitative version does not reach
$n$ of order $2^k$ either. Theorems 1, 2 and 3 have no upper limit on $n$ and no unspecified
constant, and they include the classification of the extremal families in that whole range. For $k\ge10^4$ the
proof also needs no computer.

The formula, the two constructions and much of the machinery are **not** new, and several steps of
our proof exist in the literature. What must be credited:

- **Liu's inequality (IV.2.2)** is our Lemma 2(1): if two outside edges meet in $h$ points then at
  least $\binom{c+h-1}c$ star edges are missing. His *bad sets* are our *heavy sets*, and his local
  theorem near a star is the same idea with unspecified constants.
- **The deficient links of Huang, Ma and Yang** play the role of our heavy sets, and the strategy of
  Section 8 of PROOF.md follows their argument near a star. The block-and-point structure and the
  deletion procedure of Section 9.2 are theirs, and our Lemma 16 is a version of one of their lemmas with
  explicit costs.
- **Das and Tran** ([arXiv:1412.7885](https://arxiv.org/abs/1412.7885)) prove that a family with few
  disjoint pairs is close to a star, which is what Sections 4 to 6 of PROOF.md do with explicit
  constants, and **Balogh, Das, Liu, Sharifzadeh and Tran**
  ([arXiv:1802.08018](https://arxiv.org/abs/1802.08018)) prove the corresponding supersaturation
  statement. Supersaturation alone cannot give the exact value here: at $n=2k+2$ it allows two more
  sets than the truth.
- The spectrum used in Section 4 of PROOF.md is the standard spectrum of the Kneser graph.

The search behind this section was made on 18 December 2026. It covered arXiv, Google Scholar,
MathOverflow, zbMATH, Zenodo, GitHub and the forum of erdosproblems.com, with searches phrased in
several ways, and the lists of papers citing Füredi, Pikhurko–Verstraëte, Mubayi–Verstraëte and
Huang–Ma–Yang. It has real limits: MathSciNet was not used, most papers were read only where they
state results, Füredi's 1984 paper and Pikhurko–Verstraëte were consulted through secondary sources,
and Liu's manuscript was read for its statements and the relevant sections, not line by line. The
results may be known to experts or follow quickly from something we missed. Earlier references are
welcome. The search was made for Theorems 1 and 2. For Theorem 3 the only additional search was one
of GitHub on the evening of 18 December, which found nothing that states it.

## How it was checked

- **The theorems and their proofs** were found by GPT-6.3 Astra, in five texts, A to E. They are in
  [referees/](referees/) as the referees read them, with the edits for publication stated at the
  top of each.
- **Theorem 1 has two referees.** [referees/review_B1.md](referees/review_B1.md) and
  [referees/review_B2.md](referees/review_B2.md) are two Claude sessions that did not write the
  argument and did not read each other. Both re-derived every step, rewrote parts of the finite
  verification in their own code, and accepted the result. Between them they found one wrong
  derivation of a true inequality and one avoidable use of an external theorem. Both are repaired in
  PROOF.md, which also makes the argument self-contained by proving its own base range.
  [referees/review_A.md](referees/review_A.md) is a third session on the range $2k+1\le n\le3k$.
- **PROOF.md** is a rewrite of the first two texts by a further Claude session, with all the repairs
  worked in and every step checked again while writing. **That rewritten text has not been reviewed
  again as a whole.**
- **Theorem 2 has one referee**, [referees/review_C.md](referees/review_C.md). It accepted the
  extension, supplied one missing reason — why a sampled row carries at most $k-2$ record points —
  and asked for seven corrections of the text. All of them are worked into
  [EXTENSION.md](EXTENSION.md), which was written afterwards by a Claude session and **has not been
  reviewed again**.
- **Theorem 3 has one referee for each new range, and three for the last one.**
  [referees/review_D.md](referees/review_D.md) read text D, which covers every $k\ge5$ and $k=4$ from
  $n=126$ on, accepted it with minor repairs, all of them exposition, and gave 85% for $k\ge5$ and
  80% for $k=4$. Text E repeats D in repaired form and adds the range $k=4$, $24\le n\le125$.
  [referees/review_E.md](referees/review_E.md) read E in about 20 minutes, found no error, and left
  three steps unchecked (70%). [referees/review_E2.md](referees/review_E2.md) and
  [referees/review_E3.md](referees/review_E3.md) checked those three steps by hand and with their own
  programs, found no error, and raised the estimate for that range to 85% and then 90%. The repaired
  passages of E's Part I were located by review E but read for correctness by none of the referees.
  [EXTENSION_K4.md](EXTENSION_K4.md) is a rewrite of D and E by a Claude session with every repair
  and missing sentence of the four reports worked in. **It has not been reviewed again.**
- **The programs** in [scripts/](scripts/) settle the finitely many $(k,n)$ that the proofs leave to
  computation, in exact integer and rational arithmetic, by intervals of $n$ that are each settled at
  once, and by bounds frozen at the start of each infinite row. They cover their stated ranges
  completely, and nothing is sampled. The ranges for $k\le31$ are checked a second time by a program
  written independently by a referee, and the referees of Theorem 3 recomputed large parts of its
  certificates with their own code.
  [scripts/README.md](scripts/README.md) maps each program to the claim it supports.
- The programs cannot test the analytic parts, which are Sections 6 to 9 of PROOF.md for large $k$,
  Section 2 of EXTENSION.md, and the derivations of the inequalities in EXTENSION_K4.md that its
  programs evaluate. Those were derived by hand and read by the referees.

All authors and referees here are AI models. The referees are Claude models, a different family from
the author, GPT-6.3 Astra, but the two families have seen each other's arguments. The formula, the
number and not the uniqueness of the extremal families, is also proved in Lean 4 in [lean/](lean/),
with only the standard axioms, so the upper bound and the constructions behind it are machine-checked.
**A reading by a human expert would be very welcome.** If you have time for a part
only, Section 9 of PROOF.md, Section 2 of EXTENSION.md and Sections 3 to 5 of EXTENSION_K4.md, whose
repaired passages no referee has read in their present form, are where a check helps most.

## Running the programs

Python 3.9 or later, standard library only. From the root of the repository:

    python3 -B -I scripts/check.py

This is the finite part of PROOF.md and takes about two minutes. The output should be identical to
[scripts/expected/check.txt](scripts/expected/check.txt). The other five programs, their expected
output and what each of them supports are in [scripts/README.md](scripts/README.md). Together they
run in about two more minutes. The two certificates of Theorem 3 run from their own folder:

    cd scripts/k4
    python3 -B verify643d.py
    python3 -B verify643e.py

They take about half a minute each, and [scripts/k4/README.md](scripts/k4/README.md) lists them with
their expected output and the four additional test programs.

## Files

| File | Content |
|---|---|
| [PROOF.md](PROOF.md) | Theorem 1 and its complete proof, self-contained |
| [EXTENSION.md](EXTENSION.md) | the proof with no computation for $k\ge10^4$, Theorem 2, and the ranges for $k\le9$ that the earlier texts reach |
| [EXTENSION_K4.md](EXTENSION_K4.md) | Theorem 3: the remaining ranges for $4\le k\le9$, so every $k\ge4$ and every $n\ge2k+1$ |
| [referees/](referees/) | the eight referee reports and the five texts they read, with a note on each saying what was edited |
| [scripts/](scripts/) | the finite verifications, with expected output and a table of what each supports, those of Theorem 3 in [scripts/k4/](scripts/k4/) |
| [lean/](lean/) | a Lean 4 proof of the formula for every $k\ge4$ and $n\ge2k+1$, against the formal-conjectures definitions, see [lean/README.md](lean/README.md) |
| [LICENSE](LICENSE) | Apache-2.0, for the code |

## Credits

- **GPT-6.3 Astra (OpenAI)** found the theorems and wrote the proofs, in the five texts in
  [referees/](referees/), including the finite verifications under `scripts/astra/` and
  `scripts/k4/`.
- **Claude (Anthropic)** refereed all five texts in eight independent sessions, wrote the independent
  second verification `scripts/referee/small_k.py`, and wrote the text of this repository:
  [PROOF.md](PROOF.md), [EXTENSION.md](EXTENSION.md), [EXTENSION_K4.md](EXTENSION_K4.md),
  `scripts/check.py` and this file.
- **GPT-6.3 Astra** also wrote the Lean proof in [lean/](lean/). Claude connected it to the
  formal-conjectures statement and rebuilt and checked it, including a replay of every module in the
  Lean kernel.
- **I** chose the direction and decided on publication.

## References

- J. Balogh, S. Das, H. Liu, M. Sharifzadeh, T. Tran, *Structure and supersaturation for intersecting
  families*, Electron. J. Combin. 26 (2019) #P2.34.
  [arXiv:1802.08018](https://arxiv.org/abs/1802.08018).
- S. Das, T. Tran, *Removal and stability for Erdős–Ko–Rado*, SIAM J. Discrete Math. 30 (2016)
  1102–1114. [arXiv:1412.7885](https://arxiv.org/abs/1412.7885).
- P. Erdős, problem 643. [erdosproblems.com/643](https://www.erdosproblems.com/643).
- Z. Füredi, *Hypergraphs in which all disjoint pairs have distinct unions*, Combinatorica 4 (1984)
  161–168.
- H. Huang, J. Ma, T. Yang, *Extremal hypergraphs without generalized 4-cycles*, 2026.
  [arXiv:2609.37744](https://arxiv.org/abs/2609.37744).
- Y. Liu, *Extremal uniform hypergraphs with distinct unions of disjoint edges*, manuscript,
  27 September 2026, with a Lean package.
  [github.com/icekylinx/jsp-000523-proof](https://github.com/icekylinx/jsp-000523-proof).
- D. Mubayi, J. Verstraëte, *A hypergraph extension of the bipartite Turán problem*, J. Combin.
  Theory Ser. A 106 (2004) 237–253.
- O. Pikhurko, J. Verstraëte, *The maximum size of hypergraphs without generalized 4-cycles*,
  J. Combin. Theory Ser. A 116 (2009) 637–649.
- L. Zhang, *Extremal 3-uniform hypergraphs without generalized 4-cycles*, 2026.
  [arXiv:2610.34038](https://arxiv.org/abs/2610.34038).

## License

Code (`scripts/`): Apache-2.0, see [LICENSE](LICENSE). Text (this file, [PROOF.md](PROOF.md),
[EXTENSION.md](EXTENSION.md), [EXTENSION_K4.md](EXTENSION_K4.md) and `referees/`):
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
