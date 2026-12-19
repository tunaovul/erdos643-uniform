# Second referee report on reviewed_text_E.md, Part II: the local bound and the spectral step

*Edited for publication: the names of the reviewed text and of the programs were changed to those used in this repository (the text under review is [reviewed_text_E.md](reviewed_text_E.md), and B, C and D are [reviewed_text.md](reviewed_text.md), [reviewed_text_extension.md](reviewed_text_extension.md) and [reviewed_text_D.md](reviewed_text_D.md)), and the name of the referee's own scratch folder was removed. The referee's own test programs are not kept in this repository. Nothing else was changed.*

Referee: independent Fable session, 18 December 2026. I did not write the text. I formed my view before reading review_E.md. Scope: only the two steps the first referee left unchecked. Inputs taken as accepted: B, C, D (coarse4 comes from D and is used here as data). No Lean proof exists.

**Final version.** The first draft was written at about minute 15. Later checks (sub-claims of G on real families, rerun of the authors' verifier) changed no verdict.

## Verdicts

| Step | Verdict | Confidence |
|---|---|---|
| 1. Local bound, (9), (10), (11), the bound G, and z_* <= .63 | **correct** | 93% |
| 2. Spectral step in `survives` | **correct** | 95% |
| Part II as a whole | **accept**, up from 70% | 85% |

I found no error in either step. Every inequality was re-derived by hand from the definitions. My own program reproduces every number of both steps exactly.

## Step 1: what I re-derived

* **(9).** Two extensions a, a' of the outside triple T cannot both make xRa and xRa' present, because T and xR would be disjoint common completions of the singletons a and a'. The reciprocal charge then gives at most sum_j C(d,j) C(V-d,2-j)/(j+1) present traces hitting D on the V = v-3 points off xT. This sum equals (C(V+1,3) - C(V-d,3))/(d+1) by the identity C(d,j)/(j+1) = C(d+1,j+1)/(d+1). The code `missed` is exactly this, with the floor on the correct side.
* **(10).** For a matching edge ij with witness triple tau, the completions tau and xR are disjoint, so one of iR, jR is missing for each padding pair R. A trace T is charged at most |T ∩ U'| times because its point in U' fixes the matching edge, each time with weight 1/|T ∩ U'|. So the charged traces are at least the weight sum. They avoid D, and the traces of (9) hit D, so the two counts add. Taking t = min(2a-2, V-5) is the worst case. The code matches.
* **(11).** An edge with i points in U and 4-i in W has 4 = (4-i) * 4/(4-i) incidences paid at its W points. W incidences of type i are at most C(u,i) C(w,3-i) because W is independent. Bad W incidences are at most m for the same reason. So 4q <= (1+j)(m+G) + 4F_u + sum_i (i/(4-i) - j)_+ C(u,i) C(w,3-i). Correct for every j >= 0. The code tests j = 0 and j = 1/3 with 4r dropped, and j = 0 with 4r kept only when the constant is at least 4r. Both are sound.
* **The bound G (`weighted`).** Group inequality (V-3)Z >= (V-4)l - (V-2)max(3,d), the bound e >= Z(Z-2d+1), the count of at most two oriented groups per disjoint pair (three when W is everything and d = 2), and the Cauchy step that turns them into Phi(wB(d), w(Pb + ...), nu w (3m/(V-4))^2 + (wPb)^2). All re-derived. The three arguments of `gain` match. `gain` itself is the right closed form of the maximum in (4), and the root is rounded up.
* **Monotonicity in m.** Each term of G/m is nonincreasing in m, and the constant divided by m is nonincreasing when the constant is nonnegative. So a strict contradiction at m_0 holds for all larger m. This is why the 4r version needs the side condition, and the code has it.
* **The two easy cases.** Maximum intersection one gives 4q <= v + m, so m <= 1. Maximum intersection two gives m >= v-6, d = 1, 4q <= S and the displayed count. I re-derived both sides of that count and the code loop covers all m from v-6 to S/4.
* **Use of the table.** z_d is not monotone in d. The code takes d_* as the largest d with z_d >= l, which is the right reading.

## Step 2: what I re-derived

* Disjoint pairs between outside edges and present traces are at most C(v,7) = D K_1/35, because unions are distinct.
* Squared singular values of the disjointness matrix by level: C(v-4-j,3-j) C(v-3-j,4-j). Levels 1 and 2 give D C(v-5,2) and (v-6) C(v-5,2). Their ratio is 6/((v-4)(v-5)) = g^2. Also sigma_1 = D sqrt(rho).
* Level one identity: D q z - count restricted to the point span equals D <a,b>/B_1. Sign and constant confirmed by hand and numerically.
* Split: keep fraction 1-g of the level one term as a scalar product, bound the rest by the operator norm g sigma_1 times the two centred norms sqrt(q(1-q/K_1)) and sqrt(mz). Valid for any g between the true value and 1. So rounding g up on both sides is sound.
* <a,b> = sum (f_i - b_i) b_i with b_i <= C_0 = 3m/v. First bound C_0 U uses d_i >= L (induction at n-1) and sum b_i = 0. Second bound maximizes each term and then uses convexity, with all excesses in [0, H] because x has maximum degree. Dropping the remainder correction only weakens the test.
* The code line by line: L, T, H, U, g, cap, fhi, B, diff and the squared comparison are the proved inequality with the right constants and the right direction. A degree is discarded only on a strict contradiction with a positive left side.
* [audit643e.py](../scripts/k4/audit643e.py) recomputes the same formula in integers scaled by v and compares the survivor sets. It is a check of the arithmetic, not of the derivation. It imports `local`, `bounds`, `cost`, `basis` and `flex` from the verifier.

## Gaps

| # | Place | Gap | Severity |
|---|---|---|---|
| 1 | Intersection-two count | The text says the differences of two missing complements are "singletons or pairs". The case of two complements sharing two points is not mentioned. It cannot occur, because the two edges would then share three points. One sentence fixes it. | cosmetic |
| 2 | Spectral step | The remainder entry is the only large one when U < H, and its correction is dropped. This is why survivors reappear at high degrees (1634..1668 at n = 31, 3359..3543 at n = 34). Sound, only weaker than it could be. Keeping the term removes 201 of the 56999 survivors. | note |
| 3 | Dependence | For n >= 36 the spectral step excludes nothing below z_* S, so the cap z_* carries the whole upper end there. For n <= 34 the spectral step carries it. Both steps are load-bearing. | note |
| 4 | Inputs | coarse4 (from D, accepted at 85%) enters `local` through 4F_u. B(d) enters through G. I did not re-derive B(d) (the first referee did). A random search found nothing above it and found equality at d = 5, 6. | inherited |
| 5 | Audit | Not independent for the derivation of either step. See above. | note |
| 6 | Status | No formal proof. | status |

## What I tested

* `mine.py`: my own implementation of `local` (direct summation for (9), exact comparisons with no rounded roots) and of the spectral screening. No import of the authors' modules. coarse4 values are read as data.
* `compare.py`: for every n from 24 to 125 my table z_d equals theirs for every d (0 differences in 102 tables). The intersection-two exclusion holds for every n. z_* <= .63 holds for 45 <= n <= 125, largest value .629087 at n = 60. For 24 <= n <= 44 my survivor list equals theirs at every n (56999 in total), every survivor lies in a certificate row, and for each of the 68 rows my cap d_* equals theirs, l > 3/v and r_0 <= z_*.
* `stress_local.py`: 5146 real admissible families on 9 to 12 points, every centre. (9) checked 4.5 million times, (10) 52104 times (38 with equality), (11) with j = 0, 1/3, 1/2, 1 and the true counts 52104 times, G against the true good count 52104 times (largest ratio .40, so this test of G is weak), the nu = 3 version 1139 times. No violation.
* `stress_groups.py`: the sub-claims behind G one by one, on 19043 real families and 212349 choices of centre and independent set. Links without a common point against B(d) (37333 cases, sizes up to 22), the group inequality and e >= Z(Z-2d+1) on 446468 groups, at most nu oriented groups per disjoint pair of remainders (the value 2 is attained), and the sum of e against nu (3m/(V-3))^2. No violation. This covers the weakness of the G test above.
* `stress_two.py`: 16023 families with maximum outside intersection two. Both sides of the count hold, the lower one with equality in some cases. Random search for intersecting triple systems against B(d).
* `stress_spec.py`, `spec_identity.py`: singular values at v = 9..12 match the formula. The level one identity holds to 1e-13. The split inequality holds on 40500 random pairs of families for three values of g. The bound B_* holds on 152387 random degree vectors, 20909 with equality.

* The authors' [verify643e.py](../scripts/k4/verify643e.py) rerun here in 9 seconds. Output identical to its [saved output](../scripts/k4/expected/).

## Not done

Inequalities (13), (14) and the polygon enumeration (gap 3 of the first report) are outside my scope and remain unchecked by hand.
