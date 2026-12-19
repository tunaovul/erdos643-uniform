# The referee reports, and the texts they read

These reports were written by AI models, Claude sessions, on 18 and 19 December 2026. Each was written
in a session that had not written the argument under review, and each re-derived the argument, or the
part of it under review, from the beginning. They do not replace a reading by a human expert.

The proof was found by GPT-6.3 Astra (OpenAI) in five texts. They are here as the referees read them.

| Text | Range | Its reports |
|---|---|---|
| [reviewed_text_base_range.md](reviewed_text_base_range.md) ("A") | $2k+1\le n\le3k$, for $k\ge6$ | [review_A.md](review_A.md) |
| [reviewed_text.md](reviewed_text.md) ("B") | all $n\ge2k+1$ for $k\ge32$, and $n$ up to a table entry for $4\le k\le31$ | [review_B1.md](review_B1.md), [review_B2.md](review_B2.md) |
| [reviewed_text_extension.md](reviewed_text_extension.md) ("C") | all $n$ from $k=10$ on, and a proof with no computation from $k=10^4$ on | [review_C.md](review_C.md) |
| [reviewed_text_D.md](reviewed_text_D.md) ("D") | every $k\ge5$ from the first $n$ after C, and $k=4$ from $n=126$ on | [review_D.md](review_D.md) |
| [reviewed_text_E.md](reviewed_text_E.md) ("E") | Part I repeats D with its repairs, Part II adds $k=4$, $24\le n\le125$ | [review_E.md](review_E.md), [review_E2.md](review_E2.md), [review_E3.md](review_E3.md) |

| Report | Written by | What it reviews | Outcome |
|---|---|---|---|
| [review_A.md](review_A.md) | Claude | text A | accepted, no fatal and no fixable item, seven cosmetic items. About 98% |
| [review_B1.md](review_B1.md) | Claude, another session | text B, adversarially | accepted, no fatal item, one fixable item (a wrong derivation of a true inequality), five cosmetic items |
| [review_B2.md](review_B2.md) | Claude, a third session, which read no other report | text B, with its own rewrite of the whole proof | accepted, no fatal item, three fixable items, five cosmetic items. About 95% for $k\ge32$ |
| [review_C.md](review_C.md) | Claude, a fourth session | text C, adversarially | accepted, no fatal item, one fixable item (a missing reason for a true bound), seven cosmetic items. About 91% for the combined statement from $k=10$ on |
| [review_D.md](review_D.md) | Claude Fable, a fifth session | text D, with B and C taken as given | accepted with minor repairs, no fatal and no major item, twelve minor or cosmetic items, all of them exposition, thin margins or status. 85% for every $k\ge5$, 88% for each of $k=6,\dots,9$, 85% for $k=5$, 80% for $k=4$ from $n=126$ |
| [review_E.md](review_E.md) | Claude Fable, a sixth session, in about 20 minutes | Part II of text E, with B, C and D taken as given | accepted with repairs, no error found, three steps left unchecked: the local bound, the spectral step and the polygon bounds (13), (14). 70% |
| [review_E2.md](review_E2.md) | Claude Fable, a seventh session, which formed its view before reading review E | the local bound and the spectral step of Part II | both correct (93% and 95%), one cosmetic item. Part II 85% |
| [review_E3.md](review_E3.md) | Claude Fable, an eighth session, which formed its view before reading reviews E and E2 | the polygon bounds (13) and (14) of Part II | both correct (96% and 95%), four cosmetic items. Part II 90% |

The percentages are the sessions' own estimates. All eight sessions ran the author's programs, or
relied on another session's run of them, and rewrote parts of them independently.
`../scripts/referee/small_k.py` is one such rewrite, kept in the repository. The others are
described in the reports and not kept. Each report says in its own last section what it did not
cover, and none of them covered novelty. Part I of text E was written to answer review D, and review
E only located those answers in the text. So the repaired passages of Part I have been read for
correctness by no referee.

What was edited for publication is stated at the top of every file in this directory. In short: file
names were changed to the ones used here, links to programs that this repository does not carry were
turned into plain names, and the referees' own scratch paths were removed. Semicolons were replaced
by full stops or commas, and a few LaTeX commands were respelled, so that the files pass the
repository's lint and render on GitHub. The statements about the literature inside the five texts
are their author's own at the time of writing, and [README.md](../README.md) says what we found and
what is known. The instructions for running the programs inside the texts are superseded by
[scripts/README.md](../scripts/README.md) and [scripts/k4/README.md](../scripts/k4/README.md).

## From the reviewed texts to PROOF.md

[PROOF.md](../PROOF.md) is a rewrite of A and B by a further Claude session, which checked every step
again while writing. It differs from the reviewed texts in the following points. **The rewritten
text has not been reviewed again.**

- *The three fixable items are repaired.* The derivation of the centre bound (C) of text B, which
  both B1 and B2 found to prove less than it claimed, is replaced by Lemma 9 and the bound
  $q\le\frac2G\binom n{2k}+n-1$, which is the repair B2 proposed. It is stronger than what the
  programs use, so no computation changed. Füredi's external bound for the edges inside the set of
  heavy singletons is gone: Step 2 of Section 8 bounds them by $2\binom u{k-1}$ from the induction
  hypothesis instead, so the proof uses no external theorem. And the range $2k+1\le n\le3k$ is no
  longer imported from text A but proved in Section 5 for $k\ge32$, which is what B2 asked for.
- *Everything that serves only* $k\le31$ *was dropped*, following the observation in B2 that for
  $k\ge32$ the proof is much shorter than the text: the bipartite spectral inequality and its
  strengthening, the refinement by the star indicator, the padding bounds, the integer variants, the
  extra degree tests and one of the three regimes of the local argument are not in PROOF.md. Its
  Section 12 states the ranges for $k\le31$ without proof and points here.
- *The cosmetic items are worked in*. They are the order of the argument in Section 5.1, so that
  $t<\frac13$ is available where it is used, the remarks that $q\ge2$ and that $|b_i-b_j|\le1$, the
  explicit chain for the four inequalities (5.1), the rounding of $\lfloor3k/10\rfloor$ in (5.5),
  the uniqueness argument in Lemma 3, and a statement of which constants are tight, in Section 12.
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
- *The seven cosmetic items are worked in*. The mean of $nd(yz)$ is stated as an upper bound and not
  as an identity. The letters are fixed once and no longer change meaning between sections. Added
  are the remark that each mixed edge has at least one incidence at the heavy singletons, the remark
  that a heavy set of $k-i$ points lies in at most one outside edge when $k-i>h$, the missing line
  $(2q-r)^2n/N<1$ in the case $c=1$, a sentence saying that the threshold $10^4$ is set by the two
  constants of the dense-triple step, and a sentence saying that Füredi's bound is quoted from a
  secondary source and is needed only for $k=7,8,9$.
- *The order was changed* so that the proof with no computation comes first, as Section 2, and the
  sharpenings for smaller $k$ follow it.
- Some letters were changed to agree with PROOF.md and to stop reusing one letter for two things:
  $A_i\to\eta_i$, $D'_i\to\beta_i$, $q_i\to\mu_i$, $h_i\to\varphi_i$, $D_1,D_2\to\rho_1,\rho_2$,
  $s_i\to\varsigma_i$, $X+C_*\to X_0+C_1$, and the local $Y$, $J$ and $u$ of the last two sections
  became $\mathcal R$, $j_1$ and $N_2$. The two uses of $L$ became $\binom{n-2}{k-2}$ and
  $\varepsilon_0$. The two uses of $t$ became the number of layers, which is always $k-2$, and
  $\tau=n/k$. The cover points $a,b',c$ became $g_1,g_2,g_3$, so that they no longer collide with
  $b=k-2$ and $c=n-2k$. The cover number $\tau$ became $\zeta$, the survivor threshold became
  $\sigma$, and the size constant of the last section became $\Phi$.
- The sections of C that only repeat the earlier texts, and its own reproduction instructions, were
  left out. The programs are kept unchanged under `scripts/astra/`.

## From the reviewed texts D and E to EXTENSION_K4.md

[EXTENSION_K4.md](../EXTENSION_K4.md) is a rewrite of E, whose Part I already contains D in
repaired form, by a Claude session. **It has not been reviewed again.** The mathematics, the claimed
ranges and the programs are those of E. It differs from E as follows.

- *The items of review D* were already answered in Part I of E, and EXTENSION_K4.md keeps those
  answers: the argument that one evaluation per row suffices (Section 3.1, items 1 and 2), the empty
  and one-member sides of a two-point cover (item 3), the bound $2Q_c\le2(R')^2$ in the refinement
  of $Q$ (item 4), the use of $A$ in place of $a$ in **coarse4** (item 5), the stronger check in
  **finite5** (item 6), the averaging and the early stop in test (6) (item 7), the use of (5) with
  every point as centre (item 8), and the near-star lemma of C stated in full and with no upper
  limit on $n$ (Section 5.1, item 9). Section 5.1 now also says which part of C's argument depended
  on $n$. The thin margins (item 10) and the dependence on B and C (item 12) are stated in Section 9.
- *The items of the three reports on Part II* are worked in. The sizes at which Part II uses the
  induction hypothesis are listed ($n-1$, $n-2$ and at most $n-3$, all at least 8), and it is said
  that the parameters of **coarse4** belong to Part I (review E, items 4 and 5, review E3, item 4).
  The count for a maximum intersection of two now says why two missing complements cannot share two
  points (review E2, item 1). The lower bound for $b$ in (13) now says that the point attaining $i$
  is $x$ when $w\ge h$ and has degree at most $r_0S$ because $x$ has maximum degree (review E3,
  item 1). The vertex check of (14) now says that the right side is convex in $b$ and that the kink
  line cuts the polygon into two pieces on which vertices suffice (review E3, item 2). The reason
  for $\max(h,2)$ in $L_{wh}$ is given (review E3, item 3). The notes on margins and on which step
  carries the upper end (review E, item 6, review E2, items 2 and 3) are in Section 9.
- *References to B and C* point to the matching lemmas of PROOF.md and EXTENSION.md where these
  exist, and to the sections of B and C otherwise, since PROOF.md drops the strengthened spectral
  inequality (D) of B that Part I and Part II use.
- *The reproduction sections* of D and E were moved into Section 8, and the programs are in
  [scripts/k4/](../scripts/k4/) with their expected output. They are unchanged except for three
  docstrings.
- Display math was rewritten from `\[ \]` to `$$`, braces as `\lbrace` and `\rbrace`, the starred
  subscripts as `\ast`, and `<` before a letter as `\lt`, so that GitHub renders the formulas. The
  sections were numbered and the labels PROVED and COMPUTED removed. The labels (2) to (14) are kept.

## Fresh read of EXTENSION_K4.md

[review_K4.md](review_K4.md) is a further report, written on 19 December 2026 by a session that had
written neither the texts nor the rewrite. It compared EXTENSION_K4.md with E word by word and
re-derived the repaired passages of Part I. Its verdict is "ready after listed fixes", and its items
are worked in as follows. None of them changes a range, a constant, an inequality or a program.

- Section 7.3: two missing complements share at most one point, so their differences are triples or pairs and a common completion of the differences is a singleton or a pair. The text had called the differences singletons or pairs (item 1).
- Section 3: the bound with exact binomial counts is cited as the intermediate inequality in the proof of Lemma 17 of EXTENSION.md, and one sentence says that this proof does not use the assumption $k\ge10^4$ of its section (item 2).
- Section 3, persistence of positive tests: $249,128,289,641,1403$ are now said to be the smallest $v$ at which **ff** is used to certify larger sizes (item 3).
- Section 4.2: $M_0$ is defined as the current upper bound for $L$, at most the trial cap 10 (item 4).
- Section 2.2: the corresponding case in C now points to text C and to EXTENSION.md, Section 2.6 (item 5).
- Section 6: each step is finished by Lemmas 3 and 4 of PROOF.md, not by Lemma 3 alone (item 6).
- Section 3.2: the bold lead that repeated the heading was dropped (item 7).
- Section 7: size 8 is settled by the complementary-pair bound, and B covers the sizes 9 to 23 (item 8).
- Section 8: the definitions of the low and the centred margin, which E gave, are restored (item 9).
- Section 9: a parenthesis says that the induction of Part II for $24\le n\le44$ is separate from **coarse4** (item 10).
- Items 11 and 12 are notes and change nothing in the text.
