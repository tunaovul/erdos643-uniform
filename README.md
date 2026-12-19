# Distinct unions of disjoint pairs, for all n at once

December 2026. Not peer reviewed. **No human expert has checked these results.** Nothing here is
formalized in Lean.

**This does not solve Erdős problem [#643](https://www.erdosproblems.com/643).** The problem as it is
posed there asks for each fixed $k$ and large $n$, and that question was settled before this work, by
Huang, Ma and Yang and, independently, by Yilin Liu. What is here is a different regime of the same
formula: one explicit $k$ from which the answer is proved for **every** $n$ at once, with no
"sufficiently large" anywhere. See [what was known](#what-was-known) and
[what is new, as far as we found](#what-is-new-as-far-as-we-found).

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

> **Theorem 1.** Let $k\ge32$ and $n\ge2k+1$. Every admissible family of $k$-element subsets of
> $\lbrace1,\dots,n\rbrace$ has at most
>
> $$\binom{n-1}{k-1}+\left\lfloor\frac{n-1}k\right\rfloor$$
>
> members, and equality holds exactly for those two constructions.

> **Theorem 2.** The same holds for every $k\ge10$ and every $n\ge2k+1$.

On the page of the problem the quantity is the *forcing threshold* $f(n;k)$, the least size that
forces two disjoint pairs with the same union. It is this maximum plus one.

## The results, and how far each one was checked

The two theorems are not checked to the same depth, and the table keeps them apart. The percentages
are the referees' own estimates of the probability that the result is correct; they are not ours.

| Statement | Proof | Referees | Confidence |
|---|---|---|---|
| **Theorem 1**: $k\ge32$, every $n\ge2k+1$, the value and both extremal families | [PROOF.md](PROOF.md), complete and self-contained | **two**, independent of each other and of the author. Each re-derived every step; one of them rewrote the whole proof in its own way | **about 95%** |
| $k\ge10^4$, every $n$, by a second proof that uses no computation at all | [EXTENSION.md](EXTENSION.md), Section 2 | **one** | about 95% |
| **Theorem 2**: $k\ge10$, every $n\ge2k+1$ | [EXTENSION.md](EXTENSION.md), Sections 2 and 3, resting on Theorem 1 for $32\le k\le9999$ and on two earlier texts for the small $n$ of $10\le k\le31$ | **one** for the new part | **about 91%** |
| $2k+1\le n\le3k$ for $k\ge6$ | [referees/reviewed_text_base_range.md](referees/reviewed_text_base_range.md); PROOF.md reproves this range for $k\ge32$ | one | about 98% |
| $k=5,\dots,9$ on the longer ranges of the table below | [EXTENSION.md](EXTENSION.md), Sections 4 and 5 | one | 92% to 94% |

So: Theorem 1 is the result with two referees. Theorem 2 lowers the threshold but has one.

The ranges that are proved, with the gaps that remain:

| $k$ | Proved | Still open |
|---:|---|---|
| $\ge10$ | all $n\ge2k+1$ | none |
| 9 | $19$ to $1403$, and $n\ge20000$ | $1404$ to $19999$ |
| 8 | $17$ to $641$, and $n\ge60000$ | $642$ to $59999$ |
| 7 | $15$ to $289$, and $n\ge10^6$ | $290$ to $999999$ |
| 6 | $13$ to $128$ | $n\ge129$ |
| 5 | $11$ to $55$ | $n\ge56$ |
| 4 | $9$ to $23$ | $n\ge24$ |

For every fixed $k\ge4$ the formula is known for all sufficiently large $n$, so the open ranges are
limits of our method and not places where anything is known to fail. For $k=3$ the formula is false
for some $n$. [EXTENSION.md](EXTENSION.md), Section 6 says where the gaps come from.

## What was known

- **Z. Füredi (1984)** introduced the problem and proved bounds of the right order; the conjecture
  that the two constructions above are optimal is his.
- **D. Mubayi and J. Verstraëte (2004)** and **O. Pikhurko and J. Verstraëte (2009)** sharpened the
  bounds for families without generalized 4-cycles, which is the same condition.
- **H. Huang, J. Ma and T. Yang** ([arXiv:2609.37744](https://arxiv.org/abs/2609.37744), 29 September
  2026) and, independently, **Yilin Liu** (manuscript of 27 September 2026, with a Lean package)
  proved the conjecture: for each **fixed** $k\ge4$ and all sufficiently large $n$, the maximum is
  the value above, with the two extremal families. Neither states an explicit threshold on $n$.
- For $k=3$, **L. Zhang** ([arXiv:2610.34038](https://arxiv.org/abs/2610.34038), 25 October 2026) and
  Liu prove that the maximum is at most $\binom n2$ for every $n$, which is more than the formula
  above; the formula fails there for some $n$.

## What is new, as far as we found

One thing only: **the statement for all $n$ at once, from an explicit $k$.** The earlier work needs
$n$ large for each fixed $k$ and gives no threshold; reading a threshold out of the written proof of
Huang, Ma and Yang gives something like $n\ge k^{70k}$, and Liu's quantitative version does not reach
$n$ of order $2^k$ either. Theorems 1 and 2 have no upper limit on $n$ and no unspecified constant,
and they include the classification of the extremal families in that whole range. For $k\ge10^4$ the
proof also needs no computer.

The formula, the two constructions and much of the machinery are **not** new, and several steps of
our proof exist in the literature. What must be credited:

- **Liu's inequality (IV.2.2)** is our Lemma 2(1): if two outside edges meet in $h$ points then at
  least $\binom{c+h-1}c$ star edges are missing. His *bad sets* are our *heavy sets*, and his local
  theorem near a star is the same idea with unspecified constants.
- **The deficient links of Huang, Ma and Yang** play the role of our heavy sets, and the strategy of
  Section 8 of PROOF.md follows their argument near a star. The block-and-point structure and the
  deletion procedure of Section 9.2 are theirs; our Lemma 16 is a version of one of their lemmas with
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
welcome.

## How it was checked

- **The theorem and its proof** were found by GPT-6.3 Astra, in three texts, one per range. They are
  in [referees/](referees/) exactly as the referees read them.
- **Theorem 1 has two referees.** [referees/review_B1.md](referees/review_B1.md) and
  [referees/review_B2.md](referees/review_B2.md) are two Claude sessions that did not write the
  argument and did not read each other. Both re-derived every step, rewrote parts of the finite
  verification in their own code, and accepted the result. Between them they found one wrong
  derivation of a true inequality and one avoidable use of an external theorem; both are repaired in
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
- **The programs** in [scripts/](scripts/) settle the finitely many $(k,n)$ that the proofs leave to
  computation, in exact integer and rational arithmetic, by intervals of $n$ that are each settled at
  once. They cover their stated ranges completely; nothing is sampled. The ranges for $k\le31$ are
  checked a second time by a program written independently by a referee.
  [scripts/README.md](scripts/README.md) maps each program to the claim it supports.
- The programs cannot test the analytic parts, which are Sections 6 to 9 of PROOF.md for large $k$
  and Section 2 of EXTENSION.md. Those were derived by hand and read by the referees.

All authors and referees here are AI models, and the two model families have seen each other's
arguments. **A reading by a human expert would be very welcome.** If you have time for a part only,
Section 9 of PROOF.md and Section 2 of EXTENSION.md are where a check helps most.

## Running the programs

Python 3.9 or later, standard library only. From the root of the repository:

    python3 -B -I scripts/check.py

This is the finite part of PROOF.md and takes about two minutes. The output should be identical to
[scripts/expected/check.txt](scripts/expected/check.txt). The other five programs, their expected
output and what each of them supports are in [scripts/README.md](scripts/README.md); together they
run in about two more minutes.

## Files

| File | Content |
|---|---|
| [PROOF.md](PROOF.md) | Theorem 1 and its complete proof, self-contained |
| [EXTENSION.md](EXTENSION.md) | the proof with no computation for $k\ge10^4$, Theorem 2, the ranges for $k\le9$, and what is left open |
| [referees/](referees/) | the four referee reports and the three texts they read, with a note on each saying what was edited |
| [scripts/](scripts/) | the finite verifications, with expected output and a table of what each supports |
| [LICENSE](LICENSE) | Apache-2.0, for the code |

## Credits

- **GPT-6.3 Astra (OpenAI)** found the theorem and wrote the proof, in the three texts in
  [referees/](referees/), including the finite verifications under `scripts/astra/`.
- **Claude (Anthropic)** refereed all three texts in four independent sessions, wrote the independent
  second verification `scripts/referee/small_k.py`, and wrote the text of this repository:
  [PROOF.md](PROOF.md), [EXTENSION.md](EXTENSION.md), `scripts/check.py` and this file.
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
[EXTENSION.md](EXTENSION.md) and `referees/`):
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
