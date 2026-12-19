# Referee report on reviewed_text_E.md (Erdős #643, k = 4, 24 <= n <= 125)

*Edited for publication: the names of the reviewed text and of the programs were changed to those used in this repository (the text under review is [reviewed_text_E.md](reviewed_text_E.md), and B, C and D are [reviewed_text.md](reviewed_text.md), [reviewed_text_extension.md](reviewed_text_extension.md) and [reviewed_text_D.md](reviewed_text_D.md)), the path of the referee's own scratch folder was removed, and two references to the instructions of the session that commissioned the review were reworded. The referee's own test program is not kept in this repository. Nothing else was changed.*

Referee: independent Fable session, 18 December 2026. I did not write the text. Time budget about 20 minutes, so this is a fast review, not a full one. Inputs taken as accepted: B, C, D with review_D.md. No Lean proof exists.

**Final version (minute 19).**

## Verdict for Part II

**Accept with repairs, 70%.** I found no error in what I read. The percentage is low because of how much I could not read in 20 minutes (see "Not checked"), not because of a found defect.

## What I checked by hand and found correct

1. **Coverage of n.** verify() loops n = 24..44 through small() and the blocks (45,63), (64,124), (125,125) through large(). Every n from 24 to 125 is visited. No gap.
2. **Coverage of degrees, 24 <= n <= 44.** survives(n) lists every integer d_x from ceil(4M/n) to S-1 that passes neither the spectral exclusion nor z > z_*. small() removes the integers of each certificate row and then demands the set is empty (check "uncovered"). So a hole between rows (for example 1539..1633 at n = 31) is allowed only when those degrees were already excluded. d_x = S is the full star, m = 0, not a case.
3. **Coverage of degrees, 45 <= n <= 125.** low() handles max degree <= .33 S. local() gives z <= z_* and the code checks z_* <= .63. centered() covers [.33, .63] in pieces that touch. A piece is skipped only when no d has z_d >= l, which makes the piece impossible. Complete.
4. **Induction, 24 <= n <= 44.** The hypothesis used at size n is the formula at sizes n-1 (baseline L in survives, and e_i >= 0), n-2 (g_0 in constraints) and N-h <= n-3 (ext). All are below n. ext uses the formula only for u >= 8, and at u = 8 it gives 36, which is the complementary pair bound. coarse4 uses the formula only for u <= 23. So the base from B is used only inside 9..23, and the sizes 24..n-1 come from earlier steps of the same loop. The steps go upward. No circularity.
5. **45 <= n <= 125 uses no induction above 23.** low() and centered() call only coarse4, rhs, flex, local. None uses a bound at a size between 24 and n-1.
6. **Constants.** I = E d_C / mu and K re-derived. The code's K is n C(n-2,2) / (v C(n,2)) = (n-2)(n-3)/v^2, equal to the text. Mean of b_C, mean of w/N = z, and the split (12) (star edges in 3 columns through x, outside edges in 6 columns off x, weights 2/n and (n-2)/n) re-derived.
7. **Inequality (8).** Re-derived line by line, including g, h, H as coded in flex. The correction +2d(u - 2 lambda) for columns off x is right (an outside edge meets at most two graph edges through x) and matches shift = 4 lam - 2u in the code.
8. **New Y.** Each of the five entries matches Part I's Y at p = 3, b = 2 with the stated changes. The bound 16 for cover number three is safe (the true maximum is 10 by Erdős and Lovász). B(1) = 7, B(2) = 13 and B(d) = max(16, 3d+1) re-derived case by case.
9. **Low degree test.** b_C >= (M + w - R(w))/S - z_1 re-derived. R(w) re-derived with the reciprocal charge. The averaging step with beta > 0 is sound.
10. **Centered test.** The chord through (0, L_0) with the largest slope bounds L_w for every w. Both sides are affine in z, so the two end points suffice. U = d_* lambda bounds the degrees of the column graph off x because such a degree is an outside triple degree.
11. **Parameters named in the review instructions** (u_C = 2, lambda = 2/v, a = 3.6, t = 2.45, J = 0.9, D = 2, K <= 1). These are the parameters of coarse4 in [cert643d.py](../scripts/k4/cert643d.py), accepted in review_D. Part II itself uses a = 1.8 or 1.6, c = .98, J = .91, t from the formula, z_1 = .33, beta = 2.86. Units agree: s = v/2, lambda = 2/v, normalized point degree < 2.

## Gaps

| # | Place | Gap | Severity |
|---|---|---|---|
| 12. **flex (the graph loss).** Re-derived after the first version. Below the threshold each quadratic gives its own upper bound on [0, y_b] and the smaller one may be taken. The vertex (cB+b)/(2G) is right. Above the threshold the function c D' - sqrt(P) + J/2 is convex on each quadratic piece (second derivative of the root is -b^2/(4 q^1.5)) and nonincreasing on the last piece because c <= 1. So the first root and the crossing are the only candidates. Rounding goes the safe way in each place. The whole-graph variant minus c w lambda in cost() is right.

## Gaps

| # | Place | Gap | Severity |
|---|---|---|---|
| 1 | local, (9), (10), (11) | The matching and padding count (10), the weighted group bound G with nu = 2 and nu = 3, and the monotonicity "G/m nonincreasing" were read once and look plausible. I did not re-derive them. [audit643e.py](../scripts/k4/audit643e.py) shares local, bounds and cost with the verifier, so it is not independent here. z_* <= .63 rests entirely on this. | not checked, would be major if wrong |
| 2 | Spectral step (survives) | Not checked. It removes about half of the 112876 candidate degrees at 24..44. It applies B's strengthened (D) with a new operator split. | not checked, would be major if wrong |
| 3 | constraints (13), (14) | The polygon bounds p_0, p_1, q_0, g_0, U_1, m_1 and the two extra means (X and Z') were read, not re-derived. The audit enumerates vertices independently, which covers the vertex list but not the inequalities (13). | not checked, medium |
| 4 | Induction wording | The text says "using all smaller size bounds". It should list them: n-1 in survives and e_i >= 0, n-2 in g_0, at most n-3 in R(i). I confirmed each is below n and at least 8. | cosmetic |
| 5 | Review instructions versus text | The parameters a = 3.6, t = 2.45, J = 0.9, u_C = D = 2 belong to coarse4 (Part I), not to the Part II tests. No error, only a possible confusion in summaries. | cosmetic |
| 6 | Margins | .002238 (centered, 45..63), .0042 (low, 45..63), .0117 (n = 33). Exact arithmetic, so valid, but a later weakening of any estimate by a few parts in a thousand reopens some n. | note |
| 7 | Part I | Grep only. A passage exists for D gaps 1, 2 ("Why one evaluation per row works"), 3 (empty and one-member sides), 4, 5, 6, 8 and 9 ("Near-star lemma from C, independent of its old size range"). I found no sentence on the early stop in high4 (part of D gap 7). I did not read these passages for correctness. | not checked, minor |
| 8 | Status | No formal proof. The programs are the certificate. | status |

## What I ran

* Read [verify643e.py](../scripts/k4/verify643e.py) in full and coarse4 in [cert643d.py](../scripts/k4/cert643d.py). Did not rerun verify or audit (another session did).
* flexgrid.py: my own grid search for the true supremum of the loss, compared with flex on 864 calls of the three kinds used (low, centered, columns through x) at n = 24, 30, 44, 45, 63, 64, 100, 125. flex is never below the grid supremum (smallest difference 0, up to float error). This also shows flex is tight, so no slack hides there.

## Not done

Independent recomputation of local, of survives, and of one certificate row from the text. Any second referee should start with local (gap 1) and the spectral step (gap 2).
