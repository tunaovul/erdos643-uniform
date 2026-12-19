# Referee report on EXTENSION_K4.md

*Edited for publication: the path of the repository and the name of the referee's own scratch folder were removed. The document under review is [EXTENSION_K4.md](../EXTENSION_K4.md) at commit 39de5c5, before the fixes of the Issues table were worked in, as listed in [README.md](README.md). The referee's own test programs and their output files are not kept in this repository. Nothing else was changed.*

This repository, commit 39de5c5. Independent session, 19 December 2026. I did not write the document or any of the reviewed texts. I did not browse. Nothing in the release repository was changed, and `git status` there is clean after my runs.

## Verdict

**Ready after listed fixes.** Two fixes are minor (one wrong word in a repair sentence, one imprecise citation). The rest are cosmetic. None of them touches a range, an inequality, a constant or a program.

| Question | My estimate |
|---|---|
| The restructuring changed no mathematics relative to reviewed_text_E.md | 99% |
| The repaired passages (those no referee had read) are correct and complete as written | 95% |
| Both together: the mathematics of EXTENSION_K4.md is unchanged and correct as written, given that the reviewed parts are as the four reports found them | 95% |

This is not a new referee report on the whole proof. Passages that are word for word those of E and were re-derived by reviews D, E, E2 and E3 were compared, not re-derived, except where listed below.

## Task 1. Was any mathematics changed?

No. I compared the two files word by word after undoing the notation changes that referees/README.md announces (`\[ \]` to `$$`, `\lbrace`, `\ast`, `\lt`, semicolons). About 10600 words of E reappear in the same order. Every remaining difference is one of the following.

* Headings, section numbers, the removal of the labels PROVED and COMPUTED, `\tag{n}` written as `\qquad(n)`.
* Citations: "B's" became "of B" with the section named, and PROOF.md Lemmas 1 to 5 or EXTENSION.md Lemma 17 where they exist.
* The new header, Section 1, the notation paragraph, Section 8 (the two reproduction sections of E merged) and Section 9 (sensitivity, dependences, sources).
* The inserted sentences that referees/README.md lists for reviews E, E2 and E3.

Checked one by one and found identical to E, to the programs or to scripts/k4/expected:

* All claimed ranges. Section 1 joins without holes: k = 5 to 9 start at 56, 129, 290, 642, 1404, k = 4 at 9 to 23 (B), 24 to 125 (Part II, 102 sizes), 126 on (Part I).
* The table of Section 6 (10 rows) against `ranges()` in cert643d.py, and the rank 5 and rank 4 parameters against `verify643d.py` and `finite4`.
* The parameters of Sections 7.5 and 7.7 against verify643e.py (z_1 = .33, a = 1.8 and 1.6, c = .98, J = .91, beta = 2.86, the cap .63, the split points, the three blocks).
* Both output tables of Section 8 against expected/verify643d.txt and expected/verify643e.txt, line by line.
* The margins of Section 9 against the outputs (854, 116902, 2238, 4200, 11698).

I also compared reviewed_text_D.md with Part I of E to isolate the passages written in answer to review D. No range changed between D and E.

## Task 2. The repairs

All re-derived by hand. "Correct" means the statement and its proof hold as written.

| Repair | Place | Finding |
|---|---|---|
| Monotonicity condition p(v-p+1)^2 > b v^2 | Section 3, Persistence of positive tests | Correct. The identity p(v-p+1)^2 - b v^2 = v(v-2pb) + p b^2 holds with b = p-1. H = prod (1 - b/(v-i)), 0 < H' <= pb/(v-p+1)^2 < p^2/v^2, so 1 - p^2/v - H increases to zero from below. Where ff >= 0 the bracket multiplying H is positive and increases with N, so ff increases at a fixed argument. I also tested this numerically (see below). |
| Freezing argument | Section 3.1, items 1 to 3, and the chord (2) | Correct and complete. (2) stays valid for an enlarged inverse and a reduced end value above d, by concavity. u_0 <= b and lambda_0 <= b(b-1)/v hold. With the cap u_top the frozen column bound dominates in both cases of the slope j. I increases, n^2/P = 2n/(n-1) decreases, K <= 1, and every entry of Y is bounded by its starting value. |
| Infinite row of deg | Section 3.2 | Correct. j < y at the left end gives 1 - j > 0 on the piece, (1-y)/(1-j) is convex, so the test function is concave and endpoints suffice. Persistence follows from the paragraph above. |
| Centred sum of squares in cross | Section 3.2 | Correct: excesses in [0, zS-L] with sum T-zS+L give at most (T-zS+L)(n(zS-L)-T)/v. |
| Empty and one-member sides | Section 2.2 | Correct. |
| 2Q_c <= 2(R')^2 | Section 4, refinement of Q | Correct. I re-derived the displayed bound for Q from the Cauchy lower bound and the two-common-elements rule. |
| A in place of a in coarse4, and the freeze from n = 50 | Section 2.4 | Correct. |
| Averaging in (6) | Section 4.1 | Correct. The three means and the bound for E L_B check. |
| Early stop in high4 | Section 4.2 | Correct. L_B >= 0 gives l + L(L_B - E) >= l - M_0 E for 0 < L < M_0, and the scan in `wdata4` is in decreasing w/N. It matches the code line `if x<l-M*E:break`. Review E wrote that it found no such sentence. The sentence is in E and here. |
| Every point as centre | Section 4.2 | Correct, including e' = 32 u_0 L (1 + v/(4S))/n and the allowance (2/n)(u_0 - u). |
| Near-star lemma of C without its old range | Section 5.1 | Correct and self-contained. I re-derived the whole proof: the padding count w_i, the heavy sets, the erasure with Lambda_h, Delta_h <= m D_h, the optional D_3 for (5,3), the packing bound P_i, the recursion, Delta_3 <= mX/v, the good incidences, the groups, sum e <= 2(2pm/w_2)^2 and (L). It uses no induction and no upper limit on n. The statement matches the routine `near` term by term. The freezing paragraph is correct (alpha increases, v/w_i and sqrt(8v)/(c+1) decrease). |
| near4 through a row | Section 5.2 | Correct. |
| Sizes used by the induction of Part II, and the parameters of coarse4 | Section 7, first paragraph | Correct. See issue 8 for one clause. |
| Intersection-two count | Section 7.3 | The mathematics is right, the inserted sentence has a wrong word. See issue 1. |
| Lower bound for b in (13) | Section 7.7 | Correct: M <= R(i) + b + d_y - i and d_y <= d_x <= r_0 S. |
| Polygon convexity remark | Section 7.7, Checking the certificate | Correct and complete. The right side of (14) is affine in P and convex in b because A_4 >= 0, with one kink at b = (r_0 + 3/v)S. The three switch values p_1 + q_0, (3p_1 + m_1)/4 and m_1 - 3q_0 are the right ones. |
| max(h, 2) in L_wh | Section 7.7 | Correct: g = 1 - 4/(2 max(h,2) + 1) > 0, and enlarging U is allowed. |

## Task 3. Readability and citations

* All 50 links resolve to files in the repository. The nine table-of-contents anchors match the headings.
* Every cited lemma exists and says what is claimed: PROOF.md Lemmas 1 to 5 are stated for all k >= 4 and n >= 2k+1 (the line "From now on k >= 4" before Lemma 1), so they apply here. EXTENSION.md has Theorem 2, Lemma 17 and Sections 2, 3, 4, 6, 7. Text B has (A), (D), its strengthening and the section Additional finite tests where the document says.
* The body is the text of E almost verbatim, so it keeps E's very compressed style. It is logically complete, and the notation paragraph of Section 1 handles the reuse of letters. A combinatorialist can follow it, but slowly, and for Sections 2.2, 5 and 7.3 realistically with the programs open. The header says plainly that this is an unreviewed rewrite of a machine-found argument, so I do not count this as blocking.

## Issues

| # | Severity | Exact location | Issue | Suggested fix |
|---|---|---|---|---|
| 1 | minor | Section 7.3, second paragraph, the sentence beginning "Two such complements do not share two points" | It ends "so their differences are singletons or pairs". That is wrong. Two missing complements T_1, T_2 in one seven-point union share 0 or 1 points, so their differences have 3 or 2 points. The objects that are singletons or pairs are the common completions (the intersection of the two edges), which is what the next sentence uses. The insertion also separates "Two such completions" from its antecedent. The argument itself is right. | "Two such complements share at most one point, since otherwise the two outside edges would share three points. So their differences are triples or pairs, and a common completion of the differences is a singleton or a pair." |
| 2 | minor | Section 3, first paragraph, "the weighted count of C (EXTENSION.md, Lemma 17) gives" | The displayed bound with the exact binomial count is not the statement of Lemma 17. It is the intermediate inequality in its proof, before the smoothing by the integral. Lemma 17 also sits in a section that assumes k >= 10^4. Its proof does not use that, and I checked that the exact form follows, but the reader has to find this out. | "the proof of Lemma 17 of EXTENSION.md, before its last estimate, gives (that proof does not use k >= 10^4)". |
| 3 | cosmetic | Section 3, Persistence of positive tests, "the smallest such v is respectively 249, 128, 289, 641, 1403" | Reads as "the smallest v with v >= 2p^2", which is 32, 50, 72, 98, 128. Meant: the smallest v at which ff is used to certify larger sizes. | Reword. |
| 4 | cosmetic | Section 4.2, first paragraph, "if w/N < l - M_0 E at the current upper slope bound" | M_0 is not introduced as a symbol. Section 7.3 uses M_0 = 0 for something else. | "where M_0 is the current upper bound for L, at most the trial cap 10". |
| 5 | cosmetic | Section 2.2, second bullet, "in the corresponding case in C" | In this section C is a column. Here it means the earlier text C. | "in text C (EXTENSION.md, Section 2.6)". |
| 6 | cosmetic | Section 6, first paragraph, "The local argument and Lemma 3 of PROOF.md finish each step" | Sections 5.2 and 7.8 cite Lemmas 3 and 4. The upper bound at the current size, which the next induction step needs, is Lemma 4. | "Lemmas 3 and 4". |
| 7 | cosmetic | Section 3.2 | The heading "Middle degrees" is followed at once by the bold lead "Middle degrees." | Drop the bold lead. |
| 8 | cosmetic | Section 7, first paragraph, "they are settled by B for sizes up to 23" | Size 8 is not in B (B covers 9 to 23). At 8 the bound is the complementary-pair bound, as Sections 2.4 and 7.7 say. | Add "and by the complementary-pair bound at 8". |
| 9 | cosmetic | Section 8, description of the output of verify643e.py | E defined the two margins of the last three lines ("the right side minus the left side of the strict inequality in low", "T minus L-bar"). The rewrite dropped these two sentences. | Restore them. |
| 10 | note | Section 9, Dependences, "Rank four from n = 24 on uses coarse4 of Section 2.4, which uses the formula only for sizes up to 23" | True of coarse4, but a quick reader may take it to say that rank four from 24 on needs nothing above 23. For 24 <= n <= 44 the proof inducts through 24 to 43, as Sections 1 and 7 say correctly. | Add "(the induction of Part II for 24 <= n <= 44 is separate, see Section 7)". |
| 11 | note | Section 8, "Rerun with NumPy and SciPy, the search reproduces the 68 rows exactly" | Not rerun by me. It is not part of the proof. | None. |
| 12 | note | Whole file | I did not render the file on GitHub, so I cannot confirm that every formula displays. | Look at the rendered page once before release. |

## What I ran

All from `scripts/k4`, with `python3 -B`, CPython 3.9.6, at most two at a time.

| Command | Result | Time |
|---|---|---|
| `python3 -B verify643d.py` | identical to expected/verify643d.txt, exit 0 | 34 s |
| `python3 -B verify643e.py` | identical to expected/verify643e.txt, exit 0 | 18 s |
| `python3 -B audit643d.py`, `audit643e.py`, `stress643d.py`, `stress643e.py` | all four identical to their expected files, exit 0 | under 2 minutes together |
| `python3 -B -c "from quart643d import finite4; finite4(125, verbose=True)"` | stops with ArithmeticError on [0.68, 0.69], surplus -0.005056, as the README says | 2 s |
| `coarse4(125)` and the formula at n = 125 | 373366 and 310155, as Section 8 says | under 1 s |

My own files, not kept in this repository:

* `pdiff.py`: the word-level comparison. `diffE.txt` is E against EXTENSION_K4.md, `diffDE.txt` is D against Part I of E.
* `persist.py`: exact rational test of the persistence and freezing claims for k = 5 to 9, at 60 consecutive sizes from each row start and at sizes up to 128 times the start. It checks that ff does not decrease at a fixed argument once it is nonnegative, that v/w_i and 8v/(c+1)^2 decrease, and that both outputs of `loc` increase. 15956 comparisons, 0 violations.
* A link and anchor check, and a comparison of the Section 6 table with `ranges()`.

## Not done

* No new derivation of the parts of E that reviews D, E, E2 and E3 already re-derived (the bound Y, inequality (5), the local bound of Section 7.3 apart from the repaired sentence, the spectral step, the lines of (13) other than the one for b).
* No reading of B and C beyond locating the cited sections and lemmas.
* No novelty or literature check. No Lean.

## Summary

1. Verdict: ready after listed fixes. Mathematics unchanged from E at 99%, repaired passages correct at 95%, both together 95%.
2. The restructuring changed headings, citations and status text only. Every range, table row and parameter matches E, the programs and the expected outputs.
3. All repairs asked for by the four reports are present and correct, including the full proof of the near-star lemma, which I re-derived line by line.
4. Two minor fixes: the wrong word "differences are singletons or pairs" in Section 7.3, and the citation of Lemma 17 in Section 3, which points to a statement that differs from the bound used.
5. Seven cosmetic items and three notes, none touching a number.
6. Both main programs and the four additional ones reproduce scripts/k4/expected exactly.
