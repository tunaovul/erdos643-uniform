# The referee reports, and the texts they read

These four reports were written by AI models on 18 December 2026. Each was written in a session that
had not written the argument under review, and each re-derived the argument from the beginning. They
do not replace a reading by a human expert.

The proof was found by GPT-6.3 Astra (OpenAI) in three texts, one per range. They are here as the
referees read them.

| Text | Range | Its reports |
|---|---|---|
| [reviewed_text_base_range.md](reviewed_text_base_range.md) ("A") | $2k+1\le n\le3k$, for $k\ge6$ | [review_A.md](review_A.md) |
| [reviewed_text.md](reviewed_text.md) ("B") | all $n\ge2k+1$ for $k\ge32$; $n$ up to a table entry for $4\le k\le31$ | [review_B1.md](review_B1.md), [review_B2.md](review_B2.md) |
| [reviewed_text_extension.md](reviewed_text_extension.md) ("C") | all $n$ from $k=10$ on, and a proof with no computation from $k=10^4$ on | [review_C.md](review_C.md) |

| Report | Written by | What it reviews | Outcome |
|---|---|---|---|
| [review_A.md](review_A.md) | Claude | text A | accepted, no fatal and no fixable item, seven cosmetic items. About 98% |
| [review_B1.md](review_B1.md) | Claude, another session | text B, adversarially | accepted, no fatal item, one fixable item (a wrong derivation of a true inequality), five cosmetic items |
| [review_B2.md](review_B2.md) | Claude, a third session, which read no other report | text B, with its own rewrite of the whole proof | accepted, no fatal item, three fixable items, five cosmetic items. About 95% for $k\ge32$ |
| [review_C.md](review_C.md) | Claude, a fourth session | text C, adversarially | accepted, no fatal item, one fixable item (a missing reason for a true bound), seven cosmetic items. About 91% for the combined statement from $k=10$ on |

The percentages are the sessions' own estimates. All four sessions also ran the author's programs
unchanged and rewrote parts of them independently; `../scripts/referee/small_k.py` is one such
rewrite, kept in the repository. Each report says in its own last section what it did not cover; none
of them covered novelty.

What was edited for publication is stated at the top of every file in this directory. In short: file
names were changed to the ones used here, links to programs that this repository does not carry were
turned into plain names, and the referees' own scratch paths were removed. The statements about the
literature inside the three texts are their author's own at the time of writing;
[README.md](../README.md) says what we found and what is known. The instructions for running the
programs inside the three texts are superseded by [scripts/README.md](../scripts/README.md).

## From the reviewed texts to PROOF.md

[PROOF.md](../PROOF.md) is a rewrite of A and B by a further Claude session, which checked every step
again while writing. It differs from the reviewed texts in the following points. **The rewritten
text has not been reviewed again.**

- *The three fixable items are repaired.* The derivation of the centre bound (C) of text B, which
  both B1 and B2 found to prove less than it claimed, is replaced by Lemma 9 and the bound
  $q\le\frac2G\binom n{2k}+n-1$, which is the repair B2 proposed; it is stronger than what the
  programs use, so no computation changed. Füredi's external bound for the edges inside the set of
  heavy singletons is gone: Step 2 of Section 8 bounds them by $2\binom u{k-1}$ from the induction
  hypothesis instead, so the proof uses no external theorem. And the range $2k+1\le n\le3k$ is no
  longer imported from text A but proved in Section 5 for $k\ge32$, which is what B2 asked for.
- *Everything that serves only $k\le31$ was dropped*, following the observation in B2 that for
  $k\ge32$ the proof is much shorter than the text: the bipartite spectral inequality and its
  strengthening, the refinement by the star indicator, the padding bounds, the integer variants, the
  extra degree tests and one of the three regimes of the local argument are not in PROOF.md. Its
  Section 12 states the ranges for $k\le31$ without proof and points here.
- *The cosmetic items are worked in*: the order of the argument in Section 5.1, so that $t<\frac13$
  is available where it is used; the remarks that $q\ge2$ and that $|b_i-b_j|\le1$; the explicit
  chain for the four inequalities (5.1); the rounding of $\lfloor3k/10\rfloor$ in (5.5); the
  uniqueness argument in Lemma 3; and a statement of which constants are tight, in Section 12.
- *The finite verification was rewritten* as `scripts/check.py`, in one file, covering only what
  PROOF.md needs. The author's programs are kept unchanged under `scripts/astra/`.
- Some letters were changed, and the sections were renumbered.

## From the reviewed text to EXTENSION.md

[EXTENSION.md](../EXTENSION.md) is a rewrite of C by a Claude session. **It has not been reviewed
again.** It differs from C as follows.

- *The fixable item is repaired.* Review C found that the bound on the records of one point pair,
  in the case where the common completions have a two-point cover, was asserted without a reason
  that works: counting as the text does gives $pq_1$ and not $pq_2$. The replacement argument of the
  report is used verbatim in substance in Section 2.6, and it is also what Section 3 refers to: a
  sampled row carries at most $k-2$ record points, because two record points with the same row force
  one of them into the other's second row. The bound improves from $p$ to $k-2$ per row, so no
  number and no program changed.
- *The seven cosmetic items are worked in*: the mean of $nd(yz)$ is stated as an upper bound and not
  as an identity; the letters are fixed once and no longer change meaning between sections; the
  remark that each mixed edge has at least one incidence at the heavy singletons; the remark that a
  heavy set of $k-i$ points lies in at most one outside edge when $k-i>h$; the missing line
  $(2q-r)^2n/N<1$ in the case $c=1$; a sentence saying that the threshold $10^4$ is set by the two
  constants of the dense-triple step; and a sentence saying that Füredi's bound is quoted from a
  secondary source and is needed only for $k=7,8,9$.
- *The order was changed* so that the proof with no computation comes first, as Section 2, and the
  sharpenings for smaller $k$ follow it.
- Some letters were changed to agree with PROOF.md and to stop reusing one letter for two things:
  $A_i\to\eta_i$, $D'_i\to\beta_i$, $q_i\to\mu_i$, $h_i\to\varphi_i$, $D_1,D_2\to\rho_1,\rho_2$,
  $s_i\to\varsigma_i$, $X+C_*\to X_0+C_1$, and the local $Y$, $J$ and $u$ of the last two sections
  became $\mathcal R$, $j_1$ and $N_2$; the two uses of $L$ became $\binom{n-2}{k-2}$ and
  $\varepsilon_0$; the two uses of $t$ became the number of layers, which is always $k-2$, and
  $\tau=n/k$; the cover points $a,b',c$ became $g_1,g_2,g_3$, so that they no longer collide with
  $b=k-2$ and $c=n-2k$; the cover number $\tau$ became $\zeta$; the survivor threshold became
  $\sigma$; and the size constant of the last section became $\Phi$.
- The sections of C that only repeat the earlier texts, and its own reproduction instructions, were
  left out. The programs are kept unchanged under `scripts/astra/`.
