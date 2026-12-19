# Third referee report on reviewed_text_E.md, Part II: the polygon bounds (13) and (14)

*Edited for publication: the names of the reviewed text and of the programs were changed to those used in this repository (the text under review is [reviewed_text_E.md](reviewed_text_E.md), and B, C and D are [reviewed_text.md](reviewed_text.md), [reviewed_text_extension.md](reviewed_text_extension.md) and [reviewed_text_D.md](reviewed_text_D.md)), and the name of the referee's own scratch folder was removed. The referee's own test programs and their output files are not kept in this repository. Nothing else was changed.*

Referee: independent Fable session, 18 December 2026. I did not write the text. I formed my view before reading review_E.md and review_E2.md. Scope: the derivation of (13) and (14), every place they are used in Part II, the code that implements them in [verify643e.py](../scripts/k4/verify643e.py), and numerical tests on real admissible families. Inputs taken as accepted: B, C, D (D at 85%). No Lean proof exists.

**Final version.** The first version was written at about minute 12. The later runs (n = 12, 13, the full polygon scan) changed no verdict.

## Verdicts

| Item | Verdict | Confidence |
|---|---|---|
| (13), all five lines | **correct** | 96% |
| (14), the loss L_wh, the two extra means, the vertex check, the averaging | **correct** | 95% |
| Part II as a whole, three reviews combined | **accept** | 90% |

I found no error. Every line of (13) and every step of (14) was re-derived by hand from the definitions. The code matches the text line by line. An independent scan of all 68 certificate rows reproduces every margin.

The 90% for Part II is the product of three things. The first review left three blocks unchecked. The second review closed two of them (local bound 93%, spectral step 95%). This review closes the third. What remains is the shared risk of a misreading that three readers all made, and the fact that the certificate is a program and not a formal proof. Part II also inherits B, C and coarse4 from D. That inherited risk is not inside the 90%.

## (13) line by line

Notation. x is the centre, B a pair off x, w the number of present traces containing B, h the largest full column degree of B at a point other than x, P the present traces hitting B, Q' the outside edges hitting B, b = P + Q', T_0 the number of triples off x hitting B, N = v - 2.

1. **w <= P <= T_0 - N + w.** The w present traces through B hit B. Exactly N triples off x contain B, so N - w of the T_0 triples hitting B are missing. Correct.
2. **P >= T_0 + M_{(h-1)+} - (1-l)S.** Take a point i attaining h. The triple iB has at least h - 1 outside extensions (one neighbour may be x). Apply (9) to any h - 1 of them. I re-derived (9): for a pair R off xiB, two extensions a, a' with xRa and xRa' present would give iBa ∪ xRa' = iBa' ∪ xRa with both pairs disjoint. The reciprocal charge then bounds the present traces that hit the extension set, and the closed form equals (C(v-2,3) - C(v-3-d,3))/(d+1). All traces counted by (9) lie off iB, so they avoid B and are disjoint from the T_0 - P missing traces that hit B. Hence m >= T_0 - P + M_{h-1}, and m <= (1-l)S. The convention M_0 = 0 is needed, because the formula is negative at 0, and the text and the code both have it. Correct.
3. **Q' >= max(0, h-1, M - r_0 S - R(w)).** The h - 1 outside edges iBa contain B. Outside edges missing B are the edges avoiding the triple xB, which has w extensions. On the N points off xB each triple has at most one extension in the extension set, so at most floor((C(N+1,4) - C(N-w,4))/(w+1)) such edges hit the set, and at most F_{N-w} avoid it. So at most R(w) outside edges miss B, and q = M - d_x >= M - r_0 S. Correct.
4. **b >= M + i - r_0 S - R(i), i = max(w,h).** Let y be the point attaining i (y = x when w >= h). At most R(i) edges avoid yB. An edge that hits yB and misses B contains y and is not one of the i extensions of yB, so there are at most d_y - i of them. And d_y <= d_x <= r_0 S because x has maximum degree. Correct. The text says only "exactly as in low" and leaves the use of maximality of x implicit.
5. **b >= M - C(v-2,3) - floor((v-2)/4).** The edges missing B form an admissible family on n - 2 points. Induction at n - 2 >= 22. Correct.
6. **b <= 2 r_0 S - w - (h-1)+.** b = d_j + d_l - d_{jl} for B = {j,l}. The number d_{jl} is the number of edges of the column graph. It has w edges at x and h edges at i, and at most one edge joins x and i. Correct.
7. **4Q' + P >= T_0 + S P_w when P_w > 0.** This is (5) with p = 3, k = 4, H_B = Q', m_B = T_0 - P and z <= r_0. I re-derived (5) from the three incidence counts: 4(q - Q') <= C_U + (m - m_B) + G. The bound G is evaluated at (1-l)S >= m, which is safe because G increases with m. The cap d = min(d_*, N-w+1) is a valid bound for triple degrees in H_0 (one extension in W at most, plus the u other points). Correct. This line inherits the bound G from the second review.
8. **0 <= h <= d_* + 1.** An outside triple degree is at most d_*, and x adds at most one. Correct. Pairs (w,h) that cannot occur together (for example w > 0 and h = 0) are enumerated as well. That only adds constraints to check and is harmless.

## (14) step by step

1. **The loss L_wh is valid for a column with these w and h.** The weight uses u_C = lambda max(w,h), which is the exact maximum normalized degree of the column graph, so the hypotheses of the Y bound hold. First entry: the graph off x has maximum degree at most h, (8) applies with any upper bound U, and U = lambda max(h,2) keeps g > 0. Each edge off x is disjoint from at least w - 2 edges through x, which gives the shift 4 lambda - 2 w lambda. Second entry: the whole graph has normalized size larger by w lambda, so its loss minus c w lambda is a loss against the size off x. The minimum of two valid losses is valid. Empty columns have w = h = 0 and loss at least 0.
2. **Exact means.** E w/N = z, E P/S = z T_0/S, E Q'/S = (1 - C(v-4,2)/C(v,2))(mu - z). Re-derived by double counting. So A_1, A_2, A_3 may have any sign.
3. **E X.** d_i >= 3S/v by induction at n - 1, and d_i <= d_x <= r_0 S. With u = r_0 - 3/v, X <= (e_i + e_j - u)+ <= e_i e_j/u on [0,u]^2. The mean of products over distinct pairs is at most (sum e/v)^2, and sum e = 4 mu - z - 3 <= 4 mu - l - 3. Correct. Needs r_0 > 3/v, which the code checks.
4. **E Z'.** P + w = a_i + a_j, sum over B through i of w is 2 a_i, sum a_i = 3zS. So -E Z' = 2 sum a_i^2/(N S C(v,2)) >= 6 z^2/v >= 6 l^2/v. Correct.
5. **Signs.** A_4, A_5 >= 0 is required and the code checks it. 32 of the 68 rows use A_5 > 0. No row has a negative A_4 or A_5.
6. **Polygon and vertices.** In the variables (b,P) the region (13) is b in [max(p_0+q_0, g_0, (m_1+3p_0)/4), U_1] and P in [p_0, min(p_1, b-q_0, (4b-m_1)/3)]. Re-derived. The right side of (14) is affine in P and convex piecewise affine in b with one kink. A convex function need not take its minimum at a vertex, so the kink line must be added as a cut. The verifier does add it. On each side the function is affine, and the candidate list (two ends of b, the kink, the three switches of the upper bound of P, each with both ends of P) contains every vertex of both pieces. Correct.
7. **Averaging.** L-bar and T(z) are both affine in z on [l, r_0] because the bounds for E X and E Z' are constants. Two end points suffice. Rows cover integer degrees i..j inclusive, and the code removes exactly range(i, j+1).

## Code against text

constraints(), obj(), cost(), bounds(), ext(), missed(), inside(), target() and small() were read in full. Each of p0, p1, q0, g0, U, L, m1, the kink, the six candidate values of b, the sign of the A_5 term (+ f x (p + w/S) on the left equals - A_5 Z' on the right) and the two extra mean bounds matches the text. No mismatch found.

## Gaps

| # | Place | Gap | Severity |
|---|---|---|---|
| 1 | (13) line for b, lower bound | The text does not say that the point attaining i has degree at most r_0 S because x has maximum degree, nor that the point is x itself when w >= h. One sentence. | cosmetic |
| 2 | (14) vertex check | The text says "piecewise affine in b". It should say convex, and that the kink line cuts the polygon in two pieces on which vertices suffice. The verifier does the right thing. | cosmetic |
| 3 | L_wh | The reason for max(h,2) (to keep g > 0 in flex) is not stated. | cosmetic |
| 4 | Induction | (13) and (14) use the formula at n - 1 (e_i >= 0), n - 2 (g_0) and at most n - 3 (R). Same remark as gap 4 of the first review. | cosmetic |
| 5 | Line 7 of (13) | Depends on G and on (5). I re-derived the assembly of (5) and tested it, but the group bound behind G is the second referee's check (93%). | inherited |
| 6 | Test power | No family on 9 to 13 points has |F| = M and l <= z <= r_0 < 1 except near the extremal ones. So (13) was tested in its hypothesis-free form (each line with the true |F|, m, d_x, d_i in place of M, (1-l)S, r_0 S). The hand derivation carries the step from that form to (13). | note |
| 7 | My scan | The integer scan of the polygons uses floating point. The smallest slack is 1.9e-6 and the float error is below 1e-11. The authors' verifier is exact. | note |
| 8 | Status | No formal proof. The programs are the certificate. | status |

## What I tested

* `fam.py`: my own generator of admissible 4-uniform families (random greedy, partial star then greedy, outside edges first, two heavy points, outside edges sharing a triple, local search, plus the two extremal constructions). For every family, every centre x and every pair B off x it checks each line of (13) in hypothesis-free form, (9) directly by counting missing traces, the two extension counts behind R, the three incidence counts of (5), the good count against G, (5) itself, the three exact means, and the identity and bound for E Z'. For the centre of maximum degree it checks the two entries of L_wh and L_x against the true value of D_C g_C (1 - J g_C/2) for 7 parameter triples, and the diagonal inequality itself.
* Runs with the corrected table, zero violations: n = 9 (927 families), n = 10 (678), n = 11 (951), n = 12 (611), n = 13 (449). Two earlier runs (out_11_2.txt, out_12_3.txt) show only the false alarm described in the next item. Line 2 of (13) was checked 4 to 9 million times per run, with equality attained. Each entry of L_wh was checked about 0.5 million times per run, smallest slack .0004. L_x has smallest slack 7e-9, so it is tight. The test of (5) and of G is weak at these sizes (smallest slack 39 and 8.5), as the second referee also found. The lines of (13) that do not pass through G are tested sharply (slack 0, 1 or 2).
* One false alarm, my own error. My first table had F_8 = 35. The right value is 36 (one complementary pair may be present), which is what the text uses. The test flagged families with 36 edges on 8 points. This shows the tests have teeth.
* `xmean.py`: on families that meet the degree hypothesis 3S/v <= d_i <= d_x (sizes M - 2 to M), the pointwise bound X <= e_i e_j/u and the mean bound for E X with r_0 = z. n = 9 to 12: 125 families, 4960 pairs, no violation, smallest slack 9e-6.
* `poly.py`: my own code for p_0, p_1, q_0, g_0, U_1, m_1, M_d (by direct summation), C_U, the means and T(z), written from the text. It imports only flex, weighted, local and coarse4, which earlier reviews covered. It does not trust a vertex list. For every (w,h) it scans every integer b in the range plus the real end points and the kink, with both ends of P. All 68 rows pass. The largest value of L_wh minus the right side of (14) is -1.9e-6. The minimum end surplus per n equals the verifier's output at every n from 24 to 44 (for example .067718 at n = 24, .011720 at n = 28). 44990 nonempty polygons, the same count as the authors' audit, and 327 million scanned points.

## Update log

* n = 12 and n = 13 family runs finished with zero violations. Numbers are in the list above.
* Full polygon scan finished for all 68 rows. Largest L_wh minus right side is -1.9e-6. End surplus per n: .067718, .077108, .038838, .018296, .011720, .019623, .028063, .044895, .054361, .011699, .047178, .011804, .022125, .013332, .015279, .035049, .057826, .098171, .096385, .127854, .016981 for n = 24..44. These agree with the [saved output](../scripts/k4/expected/) of [verify643e.py](../scripts/k4/verify643e.py) up to the last rounded digit.
* For about 20 seconds three test processes ran at once instead of two. No effect on results.

## Not done

I did not re-derive the group bound G, the spectral step, flex or the new Y. The first two reviews cover them. I did not rerun the authors' verifier or audit (the second referee did).
