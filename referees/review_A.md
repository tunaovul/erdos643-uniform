# Review A of reviewed_text_base_range.md (independent referee)

*Edited for publication: file names of the reviewed texts and of the programs were changed to those used in this repository, and the paths of the referee's own scratch files were removed. Semicolons were replaced by full stops or commas, so that the text passes the lint of this repository. Nothing else was changed.*

Date: 2026-12-18. Text reviewed: `reviewed_text_base_range.md` with `scripts/astra/verify643.py`.

Claim: for k >= 6 and 2k+1 <= n <= 3k, a family of k-subsets of [n] whose disjoint pairs have distinct unions has at most C(n-1,k-1) + 2 members, and the extremal families are exactly the two listed types.

## Verdict

**The proof is correct as far as I can check. No FATAL and no FIXABLE item. Seven COSMETIC items.**

I re-derived every step by hand, rewrote the finite check with a different algorithm, checked every estimate of the tail in exact arithmetic, and searched for counterexamples. Nothing failed. This review does not cover novelty or the wording of the cited literature.

Notation: c = n-2k, S = C(n-1,k-1), B = C(n-2,k-1), W = C(n,2k), D = C(n-k-1,k-1), M = S+2.

## Line by line

### Section 1, spectral estimate: correct

- `A u_J = C(n-k-j,k-j) * 1[J disjoint from X]`, and inclusion-exclusion gives the stated expansion. So A preserves each U_j and acts on U_j minus U_{j-1} as (-1)^j C(n-k-j,k-j). I also confirmed the full spectrum with multiplicities numerically for (n,k) = (7,3), (8,3), (9,3), (9,4), (10,4), (11,5).
- The magnitudes are C(k+c-j,c), strictly decreasing in j. After j = 1 the most negative eigenvalue is the one at j = 3. Eigenvalues at even j are positive, so bounding them below by the j = 3 value is valid.
- f^T A f is twice the number of disjoint pairs, so at most 2W. Splitting f into its constant part, its j = 1 part and f-g gives (D_0+D)M^2/N - DM + G||f-g||^2 with G = D - C(n-k-3,k-3). With D_0+D = ND/S this is DM(M-S)/S + G||f-g||^2 = 2DM/S + G||f-g||^2, because M-S = 2. Since 2DM/S >= 2D, E = (2W-2D)/G is right.

### Section 2, the centre: correct

- Gram matrix B*I + (S-B)*J: correct and nonsingular. Solving <g,u_i> = d_i with sum b_i = 0 gives b_i = (d_i - kM/n)/B, and ||g||^2 = M^2/N + B sum b_i^2, so V = B sum b_i^2 + ||f-g||^2 exactly.
- Pairing: for fixed i, j the B pairs (Z+i, Z+j) use 2B different inputs, so the sum of squared deviations is at most 2||f-g||^2 <= 2E. The bound 2E is right. The mean is (d_i-d_j)/B = b_i-b_j, since edges containing both or neither do not contribute. So B delta(1-delta) <= 2E, that is delta(1-delta) <= t/2, and t < delta < 1-t would give delta(1-delta) > t(1-t) >= t/2. Correct for t <= 1/2.
- Classes: transitivity uses 2t < 1-t. Three classes would need spread 2(1-t) > 1. One class contradicts the second inequality of (1), two classes of size at least 2 contradict the third. If one class is a single low point, every other degree is at least B(1-t), so kM >= (n-1)B(1-t), against the fourth. All correct.
- Bound on q: n q <= (n-k)M - (n-1)B(1-t) = 2(n-k) + 4(n-1)E. Correct.
- q >= 2 is automatic, because q = M - d_x >= S+2-S. So q = 0 or 1 cannot occur at size S+2.
- Reduction by projection: f minus the star has q + (q-2) entries of absolute value 1, the star lies in U_1, each projected coordinate vector has norm sqrt(n/N). Correct, and the version with H is valid for every q <= Q when H > 0.
- Reduction by counting: q(D-m) <= W with m = q-2. Correct, also as an iteration.

### Section 3: correct

- w(h) = C(c+h-1,h-1) is the number of 2k-sets containing the two edges and x. If both complements U\A_1, U\A_2 were present, two different pairs would have union U. The lists are disjoint because U\A_1 contains A_2\A_1 and U'\A_2 avoids it. Brute force for k = 3, 4, 5 agrees.
- J and h_z: correct. Any z of the q outside edges may be used, so q >= z does give q >= 2 + w(h_z).

### Section 4, test (3): every inequality holds

- Z: w is nondecreasing and convex on the integers h >= 0, so the minimum of the sum of w under a lower bound on the sum of intersections is the balanced value. The first difference at a is C(c+a-1,c-1). Correct.
- R(v): j edges inside v points force J(jk,v) <= L*C(j,2). j = 1 always qualifies since v >= k. R is nondecreasing in v, so using the complement of a union of size at least k+1 is fine (that complement has at most k+c-1 points and does not contain x).
- T: for each U at most one complement is present, so j(j-1) <= d * (missing complements in U). Each pair counted by T has exactly one U. So 2Z <= dT. Correct.
- (3): summing C(t_A,2) over outside edges counts pairs of missing edges with a common partner, at most C(m,2)*R(k+c-1). Correct, and J is monotone in its first argument.
- I also tested these inequalities on 499 random admissible configurations with free m (k = 3 to 6). No violation.
- Tightest case: k = 6, c = 6, q = 30, where I recomputed by hand J = 865, Z = 3015, L = 3, d = r = 11, T = 549, and (3) would need 4752 <= 4158. The margin is 14 percent, the smallest over all 516 values of q that my program had to test.

### Section 5, the program: it tests what the text needs

- The initial Q is the floor of the bound in Section 2, each reduction replaces Q by a valid smaller bound, the z loop uses only (2), and once y <= z every q from z to Q is tested against (3). There is no gap between "Q reduced" and "each q tested". If the loop leaves with z > Q, no q >= 4 exists.
- It runs here with the expected output (19885, 14, 558, OK).
- My own program (exact solution of the two quadratic conditions, every q listed, separate code for (3)) covers 6 <= k < 215, all c. All four parts of (1) hold, no q >= 4 survives. The same 14 pairs need the local test: (6,3..6), (7,5..7), (8,5..8), (10,10), (11,10), (11,11) as (k,c).
- The program is not vacuous: with k = 5 or k = 4 it raises an error, and doubling the right side of (3) makes it fail.

### Section 6, the tail k >= 200: correct

Each step is correct by hand. In addition I evaluated every displayed estimate in exact rational arithmetic for k = 200 to 209 with all c, and for k = 250, 333, 500, 777, 1000, 1500, 1999, 2000 with a spread of c including both ends. No failure. Points I looked at specially:

- E <= 4kP_c/c, t <= 144k(2k+1)2^{-k} (this uses 2^c <= 2^k and c >= 1), and (1), including (n-1)B - kM = cS - 2k.
- c = 1: E = k+1, then q(k-q+2) >= 3(k-1) > 2k+1. Correct.
- c >= 2: D/P_c increases, because (k+c)^2 - (c+1)(2k+c+1) = k^2 - 2k - 2c - 1 > 0. So 3kP_c/c <= 15D/k < D/2 and q <= 2P_c.
- The product for C(c+h-1,c)/P_c has factors that are first above 1 and then below 1, so its minimum is at an end. This uses h <= k-1, which holds.
- End c = k: h > 3k/10 strictly, so h-1 >= u and C(k+h-1,k) >= C(k+u,k). The mode claim is right for every k. The bound 2^k/(5(2k+1)) holds in all residue classes mod 10: the worst factor is 0.2746 at k = 3 mod 10, and 0.2746*5*(2k+1) > 1.3k+1.
- Smallest value of the ratio that must exceed 2: 30.4 (k = 200, c = 1).

### Section 7, equality and nonextension: correct

- q = 2 gives type 1. q = 3 gives m = 1, so w(h) <= 1 and h <= 1 (w(2) = c+1 >= 2). Every intersecting pair contains the one edge that contains Y, two other edges cannot both meet it, so there is exactly one intersecting pair, the union has 3k-1 points and n = 3k.
- Size S+3: two centres would force S+B-2 > S+3 edges. With one centre, deleting a present star edge e leaves a family in which only e can be missing, so the star is full, the three outside edges are pairwise disjoint and 3k <= n-1, a contradiction. Larger families contain an admissible family of size S+3.
- I checked by direct enumeration that both types are admissible for k = 3, 4, 5, 6 and all n in the range, and that type 2 without the removal is not.

## Attempts to refute the statement

All code is my own.

- Annealing over all families (no centre assumed, several kinds of start) for k = 3 (n = 7, 8, 9), k = 4 (n = 9 to 12), k = 5 (n = 11 to 15) and k = 6 (n = 13, 14, 15). The best value found was exactly S+2 every time, never more. Values: 17, 23, 30, then 58, 86, 122, 167, then 212, 332, 497, 717, 1003, then 794, 1289, 2004. The best local optimum away from a star at (13,6) was 752, against 794.
- For all cases with k = 3, 4, for (11,5), (12,5), (14,6) and (15,6) I also classified the optima found: 0 missing star edges, or 1 missing only when n = 3k. So only the two types appeared, also for k = 3, 4, 5.
- Fixed centre and fixed q: annealed minimum number m of missing star edges for (7,3), (8,3), (9,3), (9,4), (10,4), (12,4), (11,5), (15,5), (13,6), with q up to 12 to 24. A larger family needs m < q-2. This never happened. At (13,6), q = 3, 4, 5, 6 gave m = 6, 10, 14, 16.
- Exact solver (HiGHS, with my own formulation): size S+3 is infeasible for (7,3), (8,3) and (9,4).
- Not decided by the exact solver within its time limit: (9,3) (540 s) and (11,5) (500 s). The exact solver was not run on the other small cases. For all of these only the heuristic searches support the value.

**Where the formula fails for small k:** nowhere that I could find inside 2k+1 <= n <= 3k. The condition k >= 6 comes from the method, not from a counterexample: for k = 3, 4 and for (k,c) = (5,1), (5,4), (5,5) some part of (1) is false, and for every k = 5 case some q >= 4 survives all tests. Outside the range the upper end n = 3k is sharp: at n = 3k+1 a full star with three disjoint outside edges has size S+3.

## Findings

**FATAL:** none.

**FIXABLE:** none.

**COSMETIC:**

1. Section 2, "Thus delta <= t or delta >= 1-t". This uses t < 1/2, which is stated only afterwards in (1). Replace by: "Hence delta(1-delta) <= 2E/B = t/2. Since t < 1/3 by (1) below, t < delta < 1-t would give delta(1-delta) > t(1-t) > t/2. Thus delta <= t or delta >= 1-t."
2. Section 2, "Precisely m=q-2 star edges are missing." Add: "In particular q >= 2, since d_x <= S."
3. Section 2, definition of the classes. Add: "All |b_i-b_j| <= 1, since at most B edges contain i and not j." The bound 1 is used three times and its reason is never given.
4. Section 6, "These bounds imply the first three inequalities in (1) directly." Add one line: "Indeed nBt^2/4 < B/(4n^3) and E = tB/4 < B/(4n^2), while V >= 2N/9 and B <= N/3, and 2(n-2)B(1-t)^2/n >= (4/9)(1-2/n)(1-t)^2 N > N/4 >= V."
5. Section 6, end c = k. Add: "Since h > 3k/10 is an integer, h-1 >= u." Also "2^k/(5(2k+1))" needs one line for the rounding of u: "Writing k = 10a+r, the ratio (13/10)^k(13/3)^u / 2^k is at least min over r of (13/20)^r (13/3)^{floor(3r/10)} > 0.27, and 0.27*5(2k+1) > k+u+1."
6. Section 7, "Both other edges cannot meet that special edge". The reason is clearer as: "Every intersecting pair contains the special edge Y+v, and its common point is v. If both other edges met it, both would contain v, so they would form an intersecting pair without the special edge, a contradiction."
7. Section 5, the line "Run python3 verify643.py" should state that the program reports an error for k = 5, so that the reader sees that k >= 6 is the limit of this method and not a proved failure of the formula. A remark could say that the formula was also confirmed for (7,3), (8,3) and (9,4) by an exact solver.

## Confidence

- Upper bound S+2 for k >= 6, 2k+1 <= n <= 3k: about 98 percent.
- Classification of the extremal families: about 97 percent.
- The finite check is short integer arithmetic and was reproduced by a different program. The remaining risk is a shared reading error, which the searches at small k make unlikely.

Scratch code, not kept: (ref1.py finite check, tail.py Section 6, small.py and sound.py Sections 1 to 4, ls.cpp, ls2.cpp and prof.cpp searches, milp.py exact solver, types.py constructions).
