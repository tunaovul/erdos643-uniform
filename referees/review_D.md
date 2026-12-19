# Referee report on reviewed_text_D.md (Erdős #643, ranks 4 to 9)

*Edited for publication: the names of the reviewed texts and of the programs were changed to those used in this repository (the text under review is [reviewed_text_D.md](reviewed_text_D.md), and B and C are [reviewed_text.md](reviewed_text.md) and [reviewed_text_extension.md](reviewed_text_extension.md)), and the path of the referee's own scratch folder was removed. The referee's own test programs are not kept in this repository. Nothing else was changed.*

Referee: independent session, 18 December 2026. I did not write the text. Inputs taken as accepted: [reviewed_text.md](reviewed_text.md) and [reviewed_text_extension.md](reviewed_text_extension.md) with their reports (review_B1.md, review_B2.md, review_C.md). There is no Lean proof. Everything below rests on the text, on exact rational programs, and on my reading of both.

## Verdict

| Claim | Verdict | My confidence that the claim is correctly proved (given B and C) |
|---|---|---|
| k >= 5, every n >= 2k+1, formula and both extremal types | **accept with repairs** (all repairs minor and routine) | 85% |
| k = 9, n >= 1404 | accept with minor repairs | 88% |
| k = 8, n >= 642 | accept with minor repairs | 88% |
| k = 7, n >= 290 | accept with minor repairs | 88% |
| k = 6, n >= 129 | accept with minor repairs | 88% |
| k = 5, n >= 56 | accept with minor repairs | 85% |
| k = 4, 9 <= n <= 23 | nothing new here, this is B | as in B |
| k = 4, n >= 126 | accept with minor repairs, margins are thin | 80% |
| k = 4, 24 <= n <= 125 | correctly stated as open | not claimed |

I found no fatal and no major gap. Every displayed inequality I re-derived came out as stated or slightly stronger. The programs compute what the text needs. The percentages are below 90 because the argument is long, has many cases, has no formal check, and I am one reader with about one hour.

## What I checked line by line

All of the following were re-derived by hand and found correct.

1. **Weighted count.** The Cauchy step over ordered disjoint row pairs, the factor n^2/P, the exact factor 2K with K = n C(n-b,b) / ((n-1) C(n,b)) <= 1, and the off diagonal term (two different common columns of two disjoint rows must share a point).
2. **Upper bound Y.** Common point case. Cover number at least four (p^4 four sets). Cover number three (3p^2 triples). Two point cover with its three sub cases, including the count 4B/(ta) + 4(B/a)^2. The rank four replacement of the third entry (one or two members avoiding i, cost 6/t^2 <= 1 because 2.45^2 = 6.0025).
3. **First moment.** x^2 <= u_C x + lambda (b^2 d - x). D_C >= d^2 - d x. The bound x <= u_C + h + V d (I proved it with the arithmetic and geometric mean inequality in all cases). The loss L, the inequality L >= H/c, convexity and monotonicity on both pieces and at the switch, the chord. The identity E d_C = I |F| / S.
4. **Keeping the diagonal.** The bound K/J + JY, both losses, their convexity, the clipping of the chord coefficient.
5. **Coarse rank four bound (coarse4).** Valid for every admissible 4-graph. The code uses A where the text writes a in the first loss. This is valid and slightly better because u_C is constant there.
6. **Extension counts.** The bound on the sum of e_i over T, concavity of the exact f (beta binomial argument), the lower bound ff, the chord (2), densities of triples and four sets, the values u, e', u_top, lambda used in match and sharp.
7. **Middle degrees.** The test in deg and why end points suffice. The use of B's strengthened (D) in cross with the weaker baseline C(v-1,k-2). The code matches B's formula term by term.
8. **Inequality (5).** Incidences at U, the triple degree D_3, lost incidences, good links, the bound p^2 D_3 without a common point, groups, the two orientation argument (star and triangle), the refinement of Q, the maximum (4), both rank four refinements (7 w D_3 and the extra (w D_3)^2), the uniform tail estimates including the binomial comparison and the closed form sum of y^i.
9. **Tests of (5).** At k = 5 the quantities Y, L_B, E and the averaging argument (6). At k = 4 the bound E, the column bound for small degrees, the outside degree refinement, r_1, the cost 24/v, the allowance (2/n)(u_0 - u).
10. **Finishing near a star.** With induction (k >= 5): outside degree at least missing degree, the marking argument and G(t), the second test giving u = 0, localfinite, the exclusion of h < k/2, C's degree recursion and (L) for the remaining h. Without induction (k = 4): the case h = 3 with X, A, D, T, the case h <= 2 with m >= 4v and with m <= 4v.
11. **Assembly.** The ranges join without holes: k = 5 from 56, k = 6 from 129, k = 7 from 290, k = 8 from 642, k = 9 from 1404, each exactly one above the last size proved in C. Within each rank the degree intervals of the three tests overlap or touch.

## Hypotheses from B and C, and where they are used

| Input | Where D uses it | Used outside its proved range? |
|---|---|---|
| Formula at all smaller n (induction) | f, F_u at k = 5, e_i >= 0, outside degree >= missing degree | No. D goes in increasing n from the first missing size. Sizes below come from A, B, C. |
| C's weighted count for extensions | f and ff | No. It is a general statement under induction. |
| B's (A) | near a star | No. General. |
| B's strengthened (D) | cross, for k = 5, 6, 7 at finite sizes | It is applied at larger n than in B. It is a pointwise spectral inequality valid for every v >= 2k-1. Both B referees re-derived it. |
| B's missing trace rule | near a star | No. General. |
| C's degree recursion and (L) | near a star for k >= 5 | In C it was applied only up to n = 55, 128, 289, 641 because C needed B's program to exclude intersections of size k-1. D excludes them by its own heavy point test. The rest of C's argument does not depend on n. I re-derived it. |
| B's small intersection program | not used | D replaces it by B's incidence inequality with m >= w_h. Correct. |
| B and C at k = 4, n <= 23 | only inside coarse4 as the value of F_u for u <= 23 | No. |
| B's equality and non extension argument | every rank | No. It needs only m <= 1 at the current size. |

Rank four from 126 on uses no induction at all. I checked that no step there quietly uses e_i >= 0 or a bound at n-1.

## Boundary cases

* n = 2k+1 and all small n are not touched by D. They stay with A, B, C.
* k | n. The second extremal type comes only from B's assembly (m = 1). D uses r = floor(v/k) only through kr <= v and kr >= v - (k-1). Both hold when k | n.
* u = 2k inside F_u. The code uses C(2k-1,k-1) + 1, which equals the complementary pair bound. Correct.
* Rank four in (5): D_3 = u + 1, b = 2, pair degrees at most one. Correct.

## Programs

I read [cert643d.py](../scripts/k4/cert643d.py), [quart643d.py](../scripts/k4/quart643d.py) and [verify643d.py](../scripts/k4/verify643d.py) fully, and skimmed [stress643d.py](../scripts/k4/stress643d.py) and [audit643d.py](../scripts/k4/audit643d.py).

* verify643d.py reproduces all 14 printed lines exactly (18 seconds).
* stress643d.py reproduces its saved output (86 seconds). audit643d.py reproduces its saved output (under 1 second).
* The reported failure at n = 125 reproduces (surplus -0.005056 on the interval .68 to .69).
* With python3 -I the script directory is not on the path. I added it by hand. This is not a defect of the programs.
* The arithmetic is exact (Fraction). Square roots are floored by integer square root and 10^-6 is added where an upper bound is needed. I checked each use for the right direction.
* The programs test what the text needs. In every place where the code differs from the text it is on the safe side (see the table).

## My own tests

| Test | What it does | Result |
|---|---|---|
| recomp.py | Recomputes from the text, with my own code, the rows k = 4 tail and k = 6 at n = 129 | 0.148417 and 0.772411 against the author's 0.148412 and 0.772364. Agreement up to the author's safe rounding. |
| recomp2.py | Recomputes from the text the rank four finite test at n = 126, 127, 150, 200, 339 and the rank five test at n = 124, 125, 160, 249 | Agreement to 5 or 6 digits. Thinnest margin 0.000860 (mine) against 0.000855 (author) at n = 126. |
| recomp3.py | Recomputes test (6) with my own code: rank four at n = 126, 127, 131, 180, 339 on [.69, .88]. Rank five at n = 56, 57, 70, 100, 123, 124, 200, 249 between the reach of cross and the near star threshold. Rank five tail at n = 250 on [.43, .79] | Passes everywhere (62 pieces after bisection at n = 126, 9 pieces for the rank five tail). My rank five low degree margin at n = 123 is 0.1169, equal to the author's minimum. |
| mono.py | Evaluates match, near, cap, f(1), deg directly at every n of every finite row for k = 6, 7 and at 47 sizes per tail up to 3^7 times the start | Every direct margin positive. The smallest is always at the left end. near and deg pass everywhere. The 4 lines marked NONMONO in mono.out are an artefact of my unsorted list of sizes, not a failure. |
| t5.py | On 1223 random and star biased admissible families (k = 4, n = 9 to 18. k = 5, n = 11 to 14. k = 6, n = 13) checks every combinatorial claim behind (5): uniqueness of W extensions, C_U, D_3, intersecting good links, the bound without common point, the group inequality, lost incidences, the two orientation count with the worst choice of j, the list overlap in the Q refinement, the bound G, and (5) itself | 14676 cases, 0 violations. |
| mom.py | On admissible families checks the weighted inequality with exact K, the bound Y for every point pair, the rank four Y, and both losses column by column with random parameters | about 47000 pair sums, 0 violations. |
| ytest.py | 352000 tests of Y on random intersecting systems of triples and 4-sets, and 1460 tests of the first moment loss on arbitrary families of pairs and triples | 0 violations. These tests are far from tight (largest ratio 0.29). |
| near.py | Missing trace rule at every level on near star families | 1419 intersecting outside pairs, 0 violations. |
| search.py | Local search for a family larger than the formula. k = 4 with n = 9, 10, 11 and k = 5 with n = 11, 50 seconds each | Best sizes 58, 86, 122, 212. These equal the formula. Nothing larger. |

Limits of my tests. The new claims of D start at n = 56 (k = 5) and n = 126 (k = 4). No search can reach these sizes. My searches only confirm the formula where it was already accepted. My tests of (5) and of the moment bounds check the individual inequalities, not the final numerical contradiction, which only bites at large n.

## Gaps

| # | Place | Gap | Severity | Repair routine? |
|---|---|---|---|---|
| 1 | Rows of the table for k = 6 to 9, and all tails | The low degree test (match), the near star test (near) and cap are evaluated only at the left end of each row. The text justifies this in a few sentences ("freeze", "persist at larger sizes"). The full argument is not written: one keeps u, lambda, e', A(e) and T_1 frozen as valid upper or lower bounds, then only I (increasing) and the right side (decreasing) move. I checked that this works, including that (2) stays valid when A(d) is replaced by a larger value and T_1 by a smaller one. For the finite rows I also evaluated everything directly at each n. | minor | yes |
| 2 | "Positive tests persist at larger sizes" | The claim that 1 - p^2/v - H is increasing needs p (v-p+1)^2 > b v^2. The text says "in the ranges used" without proof. It holds for v above about 2p^2. | minor | yes |
| 3 | Upper bound Y, two point cover | Degenerate situations (an empty side, a side with one member) are not mentioned. They fall under the common point case or the stated cases. | cosmetic | yes |
| 4 | Refinement of Q | The displayed bound silently uses 2Q <= 2R'^2 for the counted pairs. Correct, one line missing. | cosmetic | yes |
| 5 | coarse4 | The code uses A = t u_C in the first loss where the text has a. Valid because u_C is constant there. The text should say so. | cosmetic | yes |
| 6 | finite5, case h = 2 | The code checks 3(c+1) - 16 > 4. The text needs only 4(c+1) - 16 > 4. Safe side. | cosmetic | yes |
| 7 | Test (6) | The averaging step (average of w/N over B equals z, average of L_B at most E) is stated in one line. The strictness and the sign cases in Wcheck and high4 are right. The early stop in high4 is right but not explained. | minor | yes |
| 8 | Rank four, small degrees | The text does not say explicitly that (5) is applied with every point i as centre and needs only |F| = M. It also needs u <= u_0, which the code checks. | minor | yes |
| 9 | Near a star, k >= 5 | The text points to C's section for the last step. That section was written for n <= 641. A reader must see that only the exclusion of size k-1 intersections depended on n. A self contained statement of the lemma is missing. | minor | yes |
| 10 | Thin margins | Rank four, n = 126: surplus 0.000855 in the low degree test and G(t) = 0.1202 against the needed 0.12 in the near star test. Rank five: 0.1169. These are exact rational checks, so thin is still valid. But any later correction that weakens an estimate by one part in a thousand moves the rank four start above 126. | minor (fragility, not an error) | not applicable |
| 11 | Whole text | No formal proof, about fifteen parameter choices, programs are the only certificate. A Lean check of the rational certificate is not available. | minor (status) | no, this is work |
| 12 | Dependence | Everything for k = 5 to 9 is conditional on B and C at the smaller sizes, and cross relies on B's strengthened spectral inequality. I checked that the code matches B's formula but did not re-derive the spectrum here. Both B referees did. | minor | not applicable |

Nothing in this list changes a claimed range.

## Things I looked for and did not find

* A use of induction in rank four. None.
* A use of e_i >= 0 where the point is not covered by induction. None.
* A place where a grid value of a density is assumed for the family. None. Grids are only used as upper bounds per bin.
* A rounding in the wrong direction. None.
* A hole between degree intervals. None. Low degree test up to e + p/v, then cross or deg or (6) up to z_0, then the near star test from z_0.
* A wrong normalisation between s, S, N, R. None.

## Summary

1. No fatal or major error found. Verdict for k >= 5 and all n >= 2k+1: accept with minor repairs, confidence 85%.
2. Ranks 6 to 9: accept, 88% each. Rank 5: accept, 85%. Rank 4 for n >= 126: accept, 80%, with very thin margins at n = 126.
3. Rank 4 for 24 <= n <= 125 stays open, as the text says. Rank 4 for 9 <= n <= 23 is B's result, not D's.
4. All three programs reproduce their saved outputs. My own recomputation from the text agrees to 5 digits on the low degree tests and passes test (6) at every size I tried.
5. My independent tests of every combinatorial claim behind (5) and of the moment bounds found 0 violations in about 400000 cases. They are not tight.
6. Local search at k = 4 (n = 9, 10, 11) and k = 5 (n = 11) found nothing above the formula. The new ranges are out of reach of search.
7. The repairs are all exposition: write out the freezing argument for rows and tails, and state C's near star lemma without reference to its old range.
8. Main remaining risk: length and number of cases with no formal check, and the dependence on B and C.
