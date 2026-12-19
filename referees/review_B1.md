# Review B1 of reviewed_text.md (independent adversarial referee)

*Edited for publication: file names of the reviewed texts and of the programs were changed to those used in this repository, and the paths of the referee's own scratch files were removed. Semicolons were replaced by full stops or commas, so that the text passes the lint of this repository. Nothing else was changed.*

Date: 2026-12-18. Text reviewed: `reviewed_text.md` with `verify643b.py`, `ranges643b.py`, `tails643b.py`, `audit643b.py`, `pivot643b.py`, `search643b.py`. My own code and logs are in a scratch directory that is not kept. I imported none of the author's code into my programs. I ran the author's programs separately, unchanged, to reproduce their output.

Claim: the maximum number of k-subsets of [n] whose disjoint pairs have distinct unions is M = C(n-1,k-1) + floor((n-1)/k) for all k >= 32 and n >= 2k+1, for 9 <= k <= 31 up to n = floor(k sqrt(C(2k,k)/2)), for k = 4..8 up to n = 23, 38, 81, 160, 278, each time with the two extremal types.

## Verdict

**No FATAL item found. One FIXABLE item (a wrong derivation of a true inequality). Five COSMETIC items.**

What this verdict rests on, and what it does not:

- I checked every step of the text by hand, in the order of suspicion I was given.
- I rewrote the finite check for k = 4 and k = 5 from the text alone and listed every q. It confirms the claimed ranges exactly and fails at the next n, as the author's does.
- For k = 6, 7, 8 my program covers every q only for k = 6, n <= 48. Beyond that I tested a sample of q. For 9 <= k <= 299 I did not rewrite the interval checks. I read the code line by line against the text and reran it.
- I did not check novelty or the wording of the cited papers. Two external results are used as black boxes: Furedi's bound f < 3.5 C(n,k-1) (as quoted in Pikhurko and Verstraete) and the base-range text for k >= 6, n <= 3k (accepted in review_A.md).
- No counterexample found, but my searches are small (see the last section).

### Verdict per claimed range

| Range | Verdict | Confidence | Basis |
|---|---|---|---|
| k = 4, 9 <= n <= 23 | correct | high | own program, every q, exact arithmetic |
| k = 5, 11 <= n <= 38 | correct | high | own program, every q |
| k = 6, 13 <= n <= 81 | correct | high up to n = 48 (own program, every q, this also re-proves n <= 18), medium-high above (sample of q, plus reading and rerun of the author's code) | |
| k = 7, n <= 160 and k = 8, n <= 278 | correct | medium-high | sample of q with my program, reading and rerun of the author's code |
| 9 <= k <= 31, n <= floor(k sqrt(C(2k,k)/2)) | correct | medium-high | hand check of the lemmas, reading of `block`, `bridge`, `local_large`, rerun |
| 32 <= k <= 299, all n | correct | medium-high | as above, plus my own exact check of every constant of the large-n argument for k = 32..119 and several larger k |
| k >= 300, all n | correct | medium-high | hand check of the tail and of the large-n argument, exact spot checks |

"Medium-high" means: I found no error, the argument is long, and parts of it were checked by one reader only. A second referee on the large-n section and a Lean formalisation would be needed before any public claim.

## FIXABLE 1. The written derivation of (C) does not give E + n + k

Location: section "Locating a centre by induction and spectra", the three sentences after display (C), from "Indeed V >= V_0" to "the mean degree alone suffices".

Problem: the chain replaces V by V_0 and gets B(V-E)/T >= V_0 - kr - E. Substituting gives q <= E + kr + (1-k/n) r, and this is larger than E + n + k whenever r is larger than about k+1. Example: k = 5, n = 36 gives E + 41.03, not E + 41. On my grid (4 <= k <= 40) the written chain overshoots at 2275 pairs (k,n), the first being (4,25). The inequality (C) itself is true: I verified (1-k/n)M - B(V-E)/T <= E + n + k in exact arithmetic for all 4 <= k <= 40, 2k+1 <= n < 2k+400 and some larger n, at E = 0, V/3 and V (the left side minus E is linear in E, so the two ends suffice). The smallest gap found is 6.03, at (k,n) = (4,158). So `ratio` in the program is sound and nothing downstream changes.

Replacement text:

> Indeed, let theta = 1 - (2S+r)/N, so that V = V_0 + r theta with V_0 = (1-k/n)S = (n-1)B/n and 0 < theta < 1 (use 2S + r <= N). Put beta = B/(B+kr). If V - E >= 0 then, since 0 < T <= B + kr and E >= 0,
> q <= (1-k/n)(S+r) - beta(V-E) <= E + (1-beta)V_0 + r(1 - k/n - beta theta).
> Here (1-beta)V_0 <= kr(n-1)/n, and 1 - k/n - beta theta = k/n + (1-beta)(1-2k/n) + beta r/N <= k/n + kr/B + r/N. Hence q <= E + kr + kr^2/B + r^2/N <= E + (n-1) + 1 < E + n + k, because kr^2 <= B and r^2 <= N for k >= 4, n >= 2k+1. If V - E < 0 then q <= (1-k/n)M <= V_0 + r < E + n.

(One line to add for completeness: kr^2 <= B = C(n-2,k-1) holds because r <= (n-1)/k and C(n-2,k-1) >= C(n-2,3) >= (n-1)^2/k for n >= 2k+1 >= 9. The case T < B, which happens when k divides n-1, is covered because only T <= B + kr is used.)

## COSMETIC items

1. "Missing traces", last display. It would help to say that a_h counts heavy sets that actually occur as a difference, or simply that the bound uses "at most a_h deleted edges at level h, each losing h incidences". As written it is correct.
2. Section "Locating a centre", second refinement: "Thus if D > Q - r we may replace Q by the smaller of it and floor(DP/(D-Q+r))". Correct. Say once that this uses q <= Q, hence D - m >= D - Q + r.
3. "A shortcut for larger k": the remark "(here c >= k)" is not needed, since (c-s)/(v-s) < 1 always. The bound 1.2 at j needs k >= 34 for even k (s = k/2 - 1 >= 16), so k >= 42 is safe.
4. "Dense triples": the constant 0.157 holds with almost no room at k = 32 (exact value 0.15686), as do 0.383 (0.38238) and the final (B) in the second regime (0.94875 against 0.99377). These are correct, and they are the reason the threshold is 32: I confirmed that the same chain fails at k = 31 and at k = 32 with n four times smaller. A sentence saying which constants bind would save the reader time.
5. "Large ground sets", point records: "allow three records there" should read "at most three points w lie in a core, so they contribute at most three records". The case where the cores form a star with exactly two leaves is the "at most three points" case. Correct as is.

## Line by line

Notation as in the text: v = n-1, r = floor(v/k), S = C(v,k-1), M = S + r, c = n-2k, q outside edges, m = q - r missing traces.

### (1) The part that reaches all n for k >= 32

The spectral step is not used here at all. It is replaced by a probabilistic argument in the style of Huang, Ma and Yang: b = k-2 independent random partitions into blocks ("rows"), a deletion lemma on bipartite links, dense triples, and then a common point x with q <= 1.65 S/k. The local lemma (second regime, eps = 1.65/k) then gives m <= 1. No induction on n is used for n >= 4k^7/5. I found it valid uniformly. Steps checked:

- Rows: at most b^2 compatible neighbours. A pairwise compatible set has at most one row per layer. Correct.
- Common completions of two disjoint sets of equal size form an intersecting family. Correct (two disjoint completions give two decompositions of one union, and the two pairs are different because the two sets are different).
- Assignment of an incompatible row pair to the centre of its star, or to all three vertices of its triangle: every common pair is covered, and every incompatible pair with two common neighbours in a link is a target there. Correct.
- Deletion lemma. I checked the two invariants (every incompatible row pair with at least two common neighbours is a target. Every point pair with two incompatible common rows is recorded) through one step: for a in U every other common neighbour z of a and A is in V by the second invariant. After the step a retired pair (y,z) has only common rows that were compatible diagonals with A, and those that remain are pairwise compatible. A charge (a,A,d) cannot repeat because a, A, d have no common neighbour left. The cost |X| + |Y| + triples is right. The author's `pivot643b.py` reruns here with the stated output.
- Row targets: at most 3 C(L,2) <= 3P. Correct.
- Compatible diagonals: conditional on the two differences the intersection J is uniform. Star case 1 + nj/(n-2b), otherwise covered by (j+2)^2 pairs, at most (j+2)^2 C(j+2,2) expected edges. Number of vertices of degree at least two is at most the number of edges. Pr(j >= 2) <= k^4/n^2, at most n C(b,2) meeting pairs. Total 81 n C(b,2) + k^8 + n^3/C(n,b), times 2b^2, below 0.01P. Correct.
- Point records: cores, "every member meets every core", cores pairwise meet, at most l^3 C(n,l-3) members without a core, at most l^2 C(n,l-3) members through a point outside the cores, one of wA, wB has no core. Factor 2 for rows of one layer needs C(n-b,b) >= C(n,b)/2, true. Expected count at most 3.01 per pair. Correct.
- Expected kept triples per pair above k - 0.01. Expected deletions at most 6.02 per pair. A pair has at most b rows after deletion. Markov gives at least b-4 rows with probability at least 0.194. Correct.
- Witnesses for "no common point": both kinds, first moments over rows of distinct layers, division by s(s-1). Correct, total 0.00523 at k = 32.
- Binomial tail with p <= 0.62: monotone term by term. Sum of p over z_1 equals nd. Average d at most (k+1)/n. Correct, 0.15686 at k = 32.
- 0.194 - 0.006 - 0.157 = 0.031 >= 0.03. Correct.
- Variance of conditional densities: I recomputed rho(1-rho)(p-s)/(s(p-1)) from the Gram eigenvalue C(p-2,s-1). Adding three zeros gives at most 1/(4(k-3)) + 3/n. Cantelli with t = 0.118. Correct.
- Two points with a_T(u) + a_T(w) > 1.001: more than 0.0005 C(p-2,s-1) common extensions. A completion avoiding T meets a fraction below 0.0005 of them. Correct. Dense triples pairwise meet. One point x in at least 0.03P/9 dense triples, a matching of 2000k pairs, W, more than 2k triples with sum above 1.001 for two points of W, so every common completion of two points of W contains x. Correct.
- Counting: W-incidences at most S. Inequality (A) (I rederived it: j C(u,j) = u C(u-1,j-1) and C(v-u,k-1-j)/(k-j) = C(v-u,k-j)/(v-u-k+j+1)). Edges inside U at most 3.5 C(u,k-1) (Furedi, external). kq/S < 1.65. Correct.
- All constants: my own exact program confirms every inequality at n = ceil(4k^7/5), n+1, 10n+3 and n^2 for k = 32..119 and k = 150, 200, 299, 300, 301, 500, 1000. The author's `tails643b.py` covers k = 32..1500 at the minimum n. The monotonicity in n and k claimed in the last paragraph of that section is elementary and I agree with it term by term.

### (2) The spectral step

- Eigenvalues of the disjointness matrix, (-1)^j C(n-k-j,k-j): confirmed numerically for (n,k) = (8,3), (9,3), (9,4), (10,4), (11,4).
- E: I recomputed dist^2 <= (2C(n,2k) - D M r/S)/G from lambda_0 = ND/S - D, lambda_1 = -D and lambda_j >= -D + G. Correct.
- Degree identity sum (d_i - kM/n)^2 = B |f_1|^2 >= B(V-E), the inductive lower bound d_i >= L, T = kM - nL = B + kr - n(r - r'), and the cap inequality. Correct. The binary search returns the smallest admissible cap because the left side is monotone in z.
- (C): true, derivation FIXABLE (above).
- First refinement: (2q-r)(1 - kQ/B) <= E. Correct (the star indicator lies in the point span, the degree vector of the difference has squared norm at most k(q^2+m^2)).
- Second refinement and (D): the squared singular values C(v-k-j,k-1-j) C(v-k+1-j,k-j) of the rectangular disjointness matrix are confirmed numerically for (v,k) = (7,3), (8,3), (8,4), (9,4), (10,4), (11,5). (D) follows.
- Strengthened (D) with the maximum-degree point: sigma_2 <= rho sigma_1 needs v >= 2k-1, true. The level-one term is -(D/B_1)<a,b>. The bound (T-z)(nz-T)/v for the centred squares off x is correct and needs x of maximum degree and d_i >= L. I tested the resulting lower bound on cross pairs numerically on 1500 random and adversarially modified pairs (H, T) for (v,k) = (8,3), (9,3), (9,4), (10,4), (11,4): never violated. This step matters: without it my program fails for k = 4 at n = 19..23. With it the range closes exactly at 23. For k = 5 it is not needed.
- Block formulas: E/S identity, monotonicity of S/D and D/G in n, q <= P_b/(1-R), and the route q <= D/2 then q <= 2P. Correct. In `bridge`, H_0 = R D_a/S_a is a valid bound for q/S because it is obtained from E/S directly, not from q/D <= R (the latter would need D_b/S_b).

### (3) The local lemma

- w_h, the 2w_h distinct candidate traces, heavy sets, a_1 = m, a_h <= 2m C(k-1,h-1)/w_h. Correct.
- Deletion of incidences: for a point in several edges, every two of them lose an incidence on one side, so at most one survives. kq <= v + m + sum h a_h. Correct. L = 1 gives m <= 1.
- Large intersections: the recursion Delta_i - 1 <= m D'_i (non-heavy extensions of an i-set pairwise meet). Correct.
- Heavy singletons U: w_{k-1} = C(v-k-1,k-2), the three moment bounds, y <= eps/(alpha^2 - eps), delta >= (alpha - y/2) y (uses 1 >= J - C(J,2) for J >= 1). Correct, including 0.12 (alpha - 0.06) > 1.65/k for k >= 32 (0.05268 against 0.05156 at k = 32).
- Good incidences at least (p - 3/p) m. Correct.
- Buckets, light and heavy parts, the estimate j <= Delta_3 + (k-2)^2 Delta_4 + sqrt(2e) (I rederived it), the count of orientations u + 2 for a star and 2 for a triangle, and (B). Correct.
- The variant for k = 9..12 with R(R - X - Y') > 4vA_2^2/p. Correct.
- Monotonicity in v of every term of (B): v A_i decreases for i >= 2, so does v/w_5. Correct.
- k >= 300 by hand: correct.

### (4) From m <= 1 to the exact value

Correct. A family of size M has a point with m <= 1 (this is what all the sections above prove, by induction on n where the spectral step is used). m = 0 forces a matching, since any two meeting outside edges cost w_h >= 1 missing traces. m = 1 forces r + 1 outside edges, all meeting pairs meet in one point and contain the missing trace Y on one side, so there is one exceptional edge Y + a and a matching, counting points gives k | n. The induction needs only the size bound at n-1, and the base n = 2k is right (C(2k-1,k-1) + 1).

### (5) Equality cases and nonextension

Correct by hand. Also by machine: both types are admissible and have size M, and no single k-set can be added to either, for (n,k) = (9,4), (10,4), (11,4), (12,4), (13,4), (16,4), (11,5), (12,5), (15,5), (13,6), (18,6) (type 2 where k | n). The comparison B >= n-2 > r+3 holds for n >= 9.

### (6) Asymptotic and monotonicity claims

- Infinite tail, k >= 300, 3k < n <= 100k^7: every display rechecked by hand: S/D, G/D, F_0, R < 1/2, the case t <= 3.12 (mode of the binomial with p = 3/13), lambda_i < 174 for t >= 3.12, the prerequisite of (H), (2t)^d >= F_0/(2R_*), t <= 10 (mode with p = 1/5), 10 <= t <= k^2 with 0.8 + 0.375 < 1.3096. Two constants are tight but correct: log(20)/8 = 0.37447 < 0.375 and 19 * 12.2/300 = 0.7727 < 0.8.
- (H): I rederived it. Sum of T_s equals F_0/R_* (count for the complete family, diagonal included). The ratio bound 1.2.
- Spot check with my own single-n program (`tailchk.py`): for k = 300, 301, 302, 347, 500 and 115 to 128 values of n each between 3k+1 and 100k^7 (dense near 3k, 3.12k, 10k, k^2, k^3, then geometric), the chain of the text closes at every point: R < 1/2 always. q > 2P in about 50 points, (H) in about 47, the local regime in about 19. The author's `tails643b.py` reruns with the stated output (7 s).

### (7) Does the verifier test what the text needs

- `single`: matches the text (cap search, both refinements, (D) and its strengthening with exact squaring of positive sides only). The interval search discards an interval only when the worst case over the interval is excluded, and stops at the largest q it cannot exclude.
- `local`, `segment`, `shadow`, `possible`, `pack`: each line matches an inequality of the text that I checked. Worst-case substitutions over a block [a,b] (v = b-1 in denominators, c = a-2k, r = floor((a-1)/k), padding with a-1 points) all go in the safe direction. I rederived the padding test of `shadow` in full. The binary search there is sound even without monotonicity, because "j edges are impossible" is tested on j chosen edges.
- `block`, `middle`, `bridge`, `verify`: every n of each claimed range is reached: [2k+1 or 3k+1, v_0] by `block` or `middle`, [v_0+1, z] by `bridge` plus `local_large` at v_0 (monotone in v), and for k = 9..12 the singleton test at every n. Failures raise. No success is based on a sample.
- No floating point in any decision. sqrt(C(2k,k)/2) is handled as isqrt(k^2 C(2k,k)/2), exact. All comparisons with square roots are squared with the sign checked.
- Not vacuous: the author's `block` fails at n = 24 (k = 4), 39 (k = 5), 82 (k = 6), 161 (k = 7), 279 (k = 8), exactly the first n outside each range.
- My own program (`myver.py`, written from the text, every q listed, integer balancing instead of the author's interpolation): k = 4, n = 9..23: no q survives, n = 24: 161 values of q not excluded. k = 5, n = 11..38: none. n = 39: 671 not excluded. k = 6, n = 13..48: none. The largest q that passes the spectral screen agrees with the author's `single` wherever I compared (410 at (4,23), 3876 at (5,38), 1480 at (4,24)).
- Sampled q with my program (about 400 to 1100 values per n, log-spaced plus random, so evidence only): no value is left unexcluded at (k,n) = (6,70), (6,81), (7,22), (7,100), (7,160), (8,25), (8,150), (8,278). At (7,161) and (8,279), the first n outside the ranges, the largest sampled q is not excluded, as expected. At (6,82) the sample happened to contain no failing q. The author's program fails there.
- Reproduction of the author's programs, unchanged copies: `verify643b.py` prints the stated ten lines including "verified 4 through 299 middle blocks 3855" (33 s), `tails643b.py`, `pivot643b.py` (267144 tests, 15251 extra deletions) and `audit643b.py` (4 1288, 5 24247) print the stated output. I did not rerun `search643b.py`.

## Attempts to refute the statement

None succeeded. These are small experiments and prove nothing beyond the cases named.

- Local search (remove one or two edges, extend greedily, keep if not worse), random starts: best 58, 86, 122 for k = 4, n = 9, 10, 11 (three seeds each), equal to M. From a damaged star: 58 (n = 9), 167 (n = 12), 223 (n = 13) for k = 4 and 212 for (k,n) = (5,11), equal to M. From random starts at (4,12) and (5,11) the search stalls far below M (71 and 174).
- Families invariant under the cyclic group Z_n (randomized greedy over orbits, 30 to 300 restarts): best sizes 36, 40, 55, 63, 78 for k = 4, n = 9..13 against M = 58, 86, 122, 167, 223, and 132, 120, 143 for k = 5, n = 11, 12, 13 against 212, 332, 497, and 455 for (6,13) against 794. Far below M.
- Design-type families. For k = 3 the families that beat the formula put all triples inside the blocks of a Steiner system with block size 5. Any two blocks share at most one point, which is what makes them admissible. The analogue for k = 4 (all 4-subsets of 7-point blocks, every triple in at most one block) is not admissible when two blocks share two points a, b: A = a1 a2 a3 a, B = b1 b2 b3 b, C = a1 a2 a3 b, D = b1 b2 b3 a give A + B = C + D. If blocks share at most one point the family has at most 35 * C(n,2)/21 members, far below C(n-1,3) once n is moderately large. So this route gives nothing for k >= 4, in line with the theorem.
- Counting check just outside the range: at (k,n) = (4,24) the plain count of disjoint pairs against C(24,8) allows roughly 1796 members against M = 1776. This is why the method stops at n = 23 for k = 4 (the endpoint is floor(4 sqrt(35))). It is not evidence of a larger family. I could not search n = 24 in any meaningful way. The text is right to call the endpoints proof bounds.
- Exact search: not done by me beyond the proof itself. For (4,9) my program shows that no q >= r+2 passes the spectral screen, so 58 and uniqueness of type 1 there follow from the text without any solver.

## Summary of open risks

1. The large-n section (about 90 lines of dense probabilistic argument) has been checked by one referee. I found no gap, but it is the part most deserving of a second independent reading.
2. For k = 6, 7, 8 above the fully enumerated part, and for 9 <= k <= 299, correctness of the finite check rests on the author's interval code, which I read but did not rewrite.
3. External inputs: Furedi's 3.5 C(n,k-1) bound and the base-range text.
