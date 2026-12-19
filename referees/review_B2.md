# Second independent referee report on reviewed_text.md

*Edited for publication: file names of the reviewed texts and of the programs were changed to those used in this repository, and the paths of the referee's own scratch files were removed. Semicolons were replaced by full stops or commas, so that the text passes the lint of this repository. Nothing else was changed.*

Text refereed: `reviewed_text.md`, together with the result it depends on, `reviewed_text_base_range.md` (range 2k+1 <= n <= 3k).
No other review was read. Programs: in a scratch directory that is not kept.

## Verdict

**The theorem is correct as stated for every k >= 32 and every n >= 2k+1. I found no fatal gap.**
I rewrote the proof (section "My proof" below), proved every step, and re-ran all finite parts with my own code.
The finite rows 4 <= k <= 31 also check out with my own code.

| Part | Confidence |
|---|---|
| k >= 32, all n, size bound and both extremal types | about 95% |
| 9 <= k <= 31 up to floor(k sqrt(C(2k,k)/2)), and k = 4..8 up to 23, 38, 81, 160, 278 | about 93% |

Novelty was not part of this review.

One thing that matters for later use: **for k >= 32 the proof is much shorter than the text.** The bipartite spectral inequality (D) with its strengthening, the star-indicator refinement, the padding bounds (`shadow`), the integer variants, the extra degree tests (`possible`) and regime 3 serve only k <= 31 (in my runs all of them except (D) only k <= 19). For k >= 32 one spectral estimate, one union count, the incidence test and the pair count (E)+(F)+(G) suffice, before the local argument and the random matching part.

## Findings

### FATAL

None.

### FIXABLE

1. **Inequality (C), second half.** The text derives q <= E + n + k from "B(V-E)/T >= V0 - kr - E". That derivation gives q <= E + kr + (1-k/n) r, which is at most E + n + k only while r is at most about k+1, that is n up to about k^2+k. For larger n the stated reason is not enough (108 of my 1212 test pairs). The inequality itself is true. Short repair: E contains the term -DMr/(SG) <= -r, so the same computation gives
   q <= 2C(n,2k)/G + n - 1 for all n > 2k (Lemma 6 below). This is stronger than what the code uses (`ratio` has (b+k)/D), so no computation changes.
2. **External theorem used for the large range.** "Edges wholly in U number at most 3.5 C(u,k-1)" is Füredi's 1984 theorem, quoted from a secondary source. It is used twice (after (A), and for the loss at U in regimes 1 and 2). It is a genuine theorem for all n and r >= 3, so nothing is wrong, but the proof is then not self-contained. It can be removed: the edges inside U form an admissible family on u < n points, so by induction on n their number is at most C(u-1,k-1) + floor((u-1)/k) <= 3.5 C(u,k-1) when u >= 2k (at u = 2k the bound is the trivial one for complementary pairs), and at most C(u,k) <= C(u,k-1) when u < 2k. I recommend doing this. The large range then uses the induction hypothesis too, which should be said.
3. **The role of the dependence on the base-range text.** For k >= 6 the whole interval 2k < n <= 3k, including equality cases, is imported. I re-proved it and re-checked its arithmetic (all 19885 pairs 6 <= k < 200, 1 <= c <= k, own code. For k >= 11 only one pair, (11,11), needs its "local" test). It is correct. A published version must contain it.

### COSMETIC

1. "Averaged over point pairs this is M/C(n,k)": it is M/C(n,k) times C(n-k+2,2)/C(n,2), so "at most", not "is". Only the upper bound is used.
2. At k = 32 regime 2 is tight: the right side of (B) is 0.9740 against 1 - 3/31^2 = 0.9969, and 0.12(alpha-0.06) = 0.05268 against eps = 0.05156. Correct, but a reader should be warned that the constants 1.65, 2.3, 0.499, 0.12 cannot be rounded.
3. Letters are reused heavily: L (degree bound, number of rows, maximum intersection, logarithm), P (C(n,2) and C(v,k)/F0), p, b, T, Y, y. This is the main obstacle to reading.
4. The reason for 32 should be stated: the spectral range reaches n of order k sqrt(C(2k,k)/2), the random matching range starts at 4k^7/5, and 4k^7/5 <= k sqrt(C(2k,k)/2) holds exactly from k = 32 on.
5. In the endgame say explicitly that v - kr <= k-1, so for k not dividing n even m = 1 is impossible.

### Answers to the specific questions

- **For which n does the argument change?** 2k < n <= 3k (complement counting, no induction), 3k < n <= k^3 (centre by induction and spectrum, then pair counting), k^3 < n < 4k^7/5 (same centre, then the local argument with m/S <= 0.001), n >= 4k^7/5 (random matchings, no maximum-degree choice, then the local argument with m/S <= 1.65/k). The ranges overlap or touch. I checked the joints n = 3k+1, v = k^3, n = ceil(4k^7/5), and n <= 100k^7 for k >= 300.
- **Hidden assumption "n at most exponential in k"?** The spectral part does need it (roughly 2n^2 < k^2 C(2k,k)). The text says so through R < 1 and the table for k <= 31. For k >= 32 the random matching part has no upper limit on n. I looked specifically for a hidden limit there and found none: every error term decreases in n, and the binomial tail does not involve n.
- **Is the centre unique?** Yes. Two points each missing at most one star edge would force |F| >= S + B - 2 > M + 1, since B >= n-2 > r+3.
- **Does "at most" use exact size?** The structural part treats families of size exactly M. Larger families are excluded by deleting edges from a family of size M+1 (Lemma 3). The induction hypothesis at n-1 is the size bound for all families, which is what is proved. No circularity.
- **Divisibility.** k | n-1: then (k-1)m <= v - kr = 0 in the endgame, so only type 1. The excess T in the centre step is B-1 > 0. k | n: v - kr = k-1 and type 2 appears. n = 3k is in the base range (r = 2, type 2 allowed). n = 3k+1 has r = 3, and the induction step from 3k uses M(3k) = S+2. The degree bound then includes the extra +1. All consistent.
- **Finite verification.** Coverage is exhaustive: intervals are bisected down to single n, failures are reported, nothing is sampled. For k >= 32: 32 <= k < 300, 3k+1 <= n <= ceil(4k^7/5), plus the base range for k < 200. See the table in the section "Computations".
- **Inequalities for infinitely many (n,k).** There are four families: base range k >= 200. Tail k >= 300, 3k < n <= 100k^7. Local argument for all large v. Random matching for k >= 32, n >= 4k^7/5. I checked the monotonicity reasons one by one. They are in the proof below.

## My proof (k >= 32)

### 0. Notation

Sets are k-subsets of [n], n >= 2k+1. *Admissible*: distinct unordered disjoint pairs have distinct unions. A subfamily of an admissible family is admissible.
v = n-1, c = n-2k, r = floor(v/k), S = C(v,k-1), M = S+r, N = C(n,k), B = C(n-2,k-1), D = C(v-k,k-1), K = C(v,k), F0 = C(2k-1,k), P = K/F0, G = D - C(v-k-2,k-3).
w(h) = C(c+h-1,h-1) for h >= 1, w(0) = 0. So w(1) = 1, w(2) = c+1, w(k) = D.

Fix a point x and an admissible F with |F| = M. H = edges avoiding x, q = |H|. A *trace* is a (k-1)-set Y not containing x. It is *missing* if Y+x is not in F. m = number of missing traces = q - r.

Claim to prove, for every n >= 2k+1:
**(*) every admissible family of size M has a point x with m <= 1.**

### 1. Elementary lemmas

**Lemma 1 (missing traces).** Let A, B in H, |A∩B| = h, 1 <= h < k. Then for every (h-1)-set Z off A∪B∪{x} one of (A\B)∪Z, (B\A)∪Z is missing. These 2w(h) traces are distinct, so m >= w(h). Call a (k-h)-set *heavy* if it lies in at least w(h)/2 missing traces. Then A\B or B\A is heavy, and there are at most 2m C(k-1,h-1)/w(h) heavy (k-h)-sets. For h = 1 heavy means missing.
*Proof.* U = A∪B∪Z∪{x} has 2k points. If both U\A and U\B were in F then {A,U\A} and {B,U\B} would be two disjoint pairs with union U. The number of Z is C(n-1-(2k-h),h-1) = w(h). A trace of the first kind contains A\B, one of the second kind is disjoint from it. Count incidences (heavy set, missing trace). QED

**Lemma 2 (endgame).** If m <= 1 then F is the full star at x plus a maximum matching off x (type 1), or k | n and F is type 2.
*Proof.* If two outside edges meet in h points then w(h) <= m <= 1, so h = 1 (w(2) = c+1 >= 2) and m = 1. If m = 0 the q = r outside edges are disjoint. If m = 1 there are r+1 outside edges, not all disjoint since k(r+1) > v. Let Y be the missing trace. Each meeting pair A,B has |A∩B| = 1 and Y is A\B or B\A. Two outside edges containing Y would share k-1 > 1 points, so exactly one edge A0 = Y+a contains Y, and every meeting pair is {A0,B} with A0∩B = {a}. Two such B would meet in a, so there is exactly one. Hence the outside edges cover k(r+1)-1 <= v points, so v = k(r+1)-1, k | n, and Y is exactly the set of points off x unused by the r disjoint edges. QED

Both types are admissible: a union containing x with two representations needs two outside edges A ≠ B in a (2k-1)-set, so A∩B nonempty. In type 2 that is only {A0,B}, and the complement of B in A0∪B∪x is Y+x, absent. A union avoiding x with two representations needs four outside edges, where C meets both A and B. At most one meeting pair exists.

**Lemma 3 (nothing larger).** If (*) holds at n then the maximum is M, with equality only for types 1, 2.
*Proof.* Suppose |F| = M+1. Each F-e has size M, so has a centre x_e missing at most one star edge. If two centres differ, |F| >= S + B - 2. But B >= n-2 > r+3, so this exceeds M+1. So there is one centre x. Delete an edge through x: that edge itself is missing from the star of F-e, so all other star edges are present, so the star is full in F. By Lemma 1 the r+1 outside edges are disjoint, impossible. A family larger than M+1 contains one of size M+1. QED

**Lemma 4 (small intersections).** Let i < k/2 and let all pairs in H meet in at most i points. Put L(1) = 1, L(i) = 1 + sum_{j=2..i} 2j C(k-1,j-1)/w(j). Then (k - L(i)) m <= v - kr <= k-1. Hence, if m >= 2, the maximum intersection is at least 2, and it is not i whenever (k-L(i)) w(i) > k-1.
*Proof.* A heavy (k-h)-set with h <= i lies in at most one edge of H, since k-h > k/2 > i. If it does, delete the h incidences of that edge with its points off the heavy set. For A, B meeting in h points one of A\B, B\A is heavy, so that edge lost all incidences at A∩B. Now each point is in at most one remaining incidence: kq <= v + sum_h h a_h with a_1 = m. Insert q = m+r. QED

### 2. Base range 2k < n <= 3k (r = 2)

**Lemma 5 (Kneser form).** Let f be the indicator of any family of size s, and let delta be the squared distance from f to the span U1 of the n point indicators (counting measure). Then
2 #(disjoint pairs) >= D s(s-S)/S + G delta, and sum_i (d_i - ks/n)^2 = B (s - s^2/N - delta).
*Proof.* Let A be the disjointness matrix and, for |J| = j, u_J(X) = 1 if J is in X. Then A u_J = C(n-k-j,k-j) * 1[X∩J = empty] = C(n-k-j,k-j) sum_{I in J} (-1)^|I| u_I. Spans U_0 < U_1 < ... < U_k are nested and A-invariant, A is symmetric, so on U_j orthogonal to U_{j-1} it acts as (-1)^j C(n-k-j,k-j). The value for j = 0 is ND/S - D, for j = 1 it is -D, and for j >= 2 it is at least -C(n-k-3,k-3) = -D+G. Split f accordingly. For the second claim the Gram matrix of the point indicators is S on the diagonal and S-B off it. QED

Since there are at most C(n,2k) unions, for s = M: delta <= E := (2C(n,2k) - DMr/S)/G.

*Locating x.* Put V = M - M^2/N, b_i = (d_i - kM/n)/B, t = 4E/B. For points i ≠ j compare f on Z+i and Z+j over the B sets Z. The differences are in {-1,0,1} with mean b_i-b_j, and their squared deviations from the mean sum to at most 2E. So with d = |b_i-b_j| we get B d(1-d) <= 2E, hence d <= t or d >= 1-t if t < 1/3. "d <= t" is an equivalence relation with at most two classes because d <= 1. With
 nBt^2/4 < V-E, 2(n-2)B(1-t)^2/n > V, kM < (n-1)B(1-t)
one class, two classes of size >= 2, and a single low point are all impossible. So one point x is higher than all others by 1-t, giving n d_x - kM >= (n-1)B(1-t) and
 q <= (2(n-k) + 4(n-1)E)/n.
Two reductions: f minus the star indicator has 2q-2 entries ±1 and its projection to U1 has norm at most (2q-2) sqrt(n/N), so E >= (2q-2)(1-(2q-2)n/N), and q(D-m) <= C(n-1,2k-1) by counting unions through x.
*Finish.* If q >= z >= 4, some two outside edges meet in h >= J(zk,n-1)/C(z,2) points, J(a,b) being the balanced value of sum C(deg,2), so q >= 2 + w(h). Iterate.

- 32 <= k < 200: exact check of all pairs (k,c) with 1 <= c <= k. The three conditions hold and the iteration ends with q <= 3 in every case. No further test is needed for k >= 12 (author's extra local test is used only for k <= 11 in my version).
- k >= 200. Let Pc = C(n,2k)/D = prod_{i<=c} (2k+i)/(k+i-1) < 2^{c+1}. G/D >= c/(2k), so E <= 4k Pc/c. Also N >= 4^k/(2k+1), B >= 2N/9, 2N/9 <= V <= N/4. So t <= 144k(2k+1)2^{-k} < 1/(9k^2), and all conditions hold with huge room (the last one is cS - 2k > (n-1)Bt). Then q <= 1 + 5E/9.
 For c = 1: E = k+1 exactly, so q <= k-1, and q(k-q+2) <= 2k+1 fails for 3 <= q <= k-1 by concavity. So q = 2.
 For c >= 2: q <= 3kPc/c, and D/Pc >= k^2/10 at c = 2 and increases in c (ratio (k+c)^2/((c+1)(2k+c+1)) > 1), so q <= D/2, hence q <= 2Pc. Suppose q >= 4. Among four outside edges the sum of pair intersections is at least 4k-(n-1) > k, so some pair meets in more than k/6 points and q >= 2 + k/6 > 21. Then averaging gives h > (q-3)k/(3(q-1)) >= 3k/10. The function c -> w(h)/Pc is first increasing then decreasing on 1..k, so it is at least the smaller of its end values. At c = 1 that is hk/(2k+1) > 2. At c = k, with u = floor(3k/10) and mode u of Bin(k+u,3/13), w(h) >= C(k+u,u) > 2^k/(5(2k+1)) while P_k <= 2(2k+1)(27/16)^k. The quotient exceeds (32/27)^k/(10(2k+1)^2) > 2. So m >= w(h) > 2Pc >= q, a contradiction.

So q is 2 or 3, m <= 1.

### 3. Centre for n > 3k (induction on n)

**Lemma 6.** Let n >= 2k+2, assume the size bound at n-1, and let x have maximum degree in F, |F| = M. Then q <= 2C(n,2k)/G + n - 1.
*Proof.* Deleting a point i leaves at most C(n-2,k-1) + floor((n-2)/k) edges, so d_i >= L0 := C(n-2,k-2) + r - floor((n-2)/k). The total excess is T = kM - nL0 = B + kr - n e with e in {0,1}. e = 1 only if kr = n-1, so 0 < T <= B + kr. With z = d_x - L0 we have sum (d_i-L0)^2 <= Tz, so by Lemma 5 Tz >= T^2/n + B(V-E), i.e. q <= (1-k/n)M - B(V-E)/T. Put V0 = (1-k/n)S = (n-1)B/n. From 2S + r <= N we get V >= V0. If V >= E then B/T >= B/(B+kr) and
 q <= (1-k/n)r + V0 kr/(B+kr) + E <= r + kr + E <= r + (n-1) + 2C(n,2k)/G - r,
because DMr/(SG) >= r. If V < E, then q <= (1-k/n)M = V + Mr/N <= E + r. QED

**Lemma 7 (union count).** q(D-m) <= C(v,2k-1) = DP. So if R := (2C(n,2k)/G + n-1)/D < 1 then q <= P/(1-R).
*Proof.* Each A in H is disjoint from D traces, at most m missing. Present ones give distinct 2k-sets A∪Y∪x. And m <= q <= RD. QED
Note 2C(n,2k)/D = 2n(n-k)S/(k^2 C(2k,k) D).

**Lemma 8 (capacity).** If pairs in H meet in at most h points, at most d(h) := F0/C(2k-2-h,k-1-h) edges of H lie in a given (2k-1)-set.
*Proof.* The k-sets of that (2k-1)-set through h+1 fixed points pairwise meet in more than h points. Average over permutations. QED

**Lemma 9 (pair count).** Let Z = q^{-2} sum over ordered pairs A ≠ B in H of w(|A∩B|). Then
 sum_{s>=1} C(c-1,s-1) C(k,s) max(0, C(k,s)/C(v,s) - 1/q) <= Z <= d(h) m/q.
*Proof.* Upper bound: a (2k-1)-set off x with j outside edges has at least j-1 missing complements, and sum of j(j-1) over these sets is q^2 Z, because A∪B lies in w(|A∩B|) of them. So q^2 Z <= d sum(j-1) <= d q m. Lower bound: w(i) = sum_s C(c-1,s-1)C(i,s), sum over s-sets, Cauchy-Schwarz, subtract the diagonal. QED

**Proposition 10.** Let k >= 32, 3k < n <= k^3, and assume the size bound at n-1. Then m <= 1.
*For 32 <= k < 300*: exact computation with Lemmas 4, 6, 7, 8, 9 only. Suppose m >= 2. Lemma 4 gives a forced intersection h0, hence q >= w(h0)+r. Averaging point degrees can raise h0. Lemma 7 gives an upper bound Q. On each q-interval [l,t] the largest possible h has w(h) <= t-r, and Lemma 9 fails. This was done on exhaustive n-intervals.
*For k >= 300* write t = n/k, R* = K/D = (t-1)S/D. Facts, all from C(3k,k) <= (27/4)^k and C(2k,k) >= 4^k/(2k+1): S/D <= (2k+1)(27/16)^k, G/D >= 3/4, D >= F0 >= 4^k/(2(2k+1)). These give R < 1/2 for all n <= 100k^7 (degree 14 polynomial against (64/27)^k), so q <= 2P, and q/S <= 200k^6/F0 < 0.001. Suppose m >= 2, so q >= c+1+r > k.
 (a) 3 < t <= 3.12. Averaging gives an intersection h > 0.3k, so m >= w(h) >= C(k+floor(0.3k),k) > 2^k/(5(2k+1)) > 4(2k+1)(27/16)^k (3/2)^{0.12k} >= 2P >= q. Contradiction. (2 > 1.6875 * 1.5^{0.12} = 1.772.)
 (b) t >= 3.12. The multipliers of C(k-1,i-1)/w(i) are at most k/c <= 1/1.12, so L(i) < 174 and Lemma 4 excludes every i < k/2. So h >= ceil(k/2). Let j = floor((k-1)/2). Then q >= C(c+j,j) >= 3^{-j} C(v,j) and C(k,j) > 2*3^j, so q C(k,j) >= 2C(v,j). Hence in Lemma 9 the terms s <= j keep at least half of T_s = C(c-1,s-1)C(k,s)^2/C(v,s). Counting for the complete family shows sum_{all s} T_s = F0/R*. The ratio T_{s+1}/T_s = (c-s)(k-s)^2/((v-s)s(s+1)) is at most 1.2 at s = j and at most 1 later, so the terms s <= j carry at least 1/(k+1) of the sum. With Lemma 8 this contradicts
 C(2k-2-h,k-1-h) > 2(k+1)R*. (H)
 To prove (H), put d = k-h <= k/2. From w(h) <= 2P: (2t)^d >= D/w(h) = C(c+k-1,d)/C(k-1,d) >= F0/(2R*).
 For t <= 10, R* <= R0 = 9(2k+1)(27/16)^k and F0/(2R0) > 20^{k/4}, so d >= floor(k/4)+1 and the left side of (H) is at least C(k-1+floor(k/4),floor(k/4)) >= (5/4)^{k-1} 5^{k/4-1}/(2k) > 2(k+1)R0 (1.869 > 1.6875).
 For 10 <= t <= k^2, R* <= k^2 (1+1/(t-2))^k, F0/(2R*) > e^k, so d > k/log(2t). With s = min(floor(k/log 2t), floor((k-1)/3)) the left side is at least C(k-1+s,s) >= 4^s, and log 2(k+1)R* < s log 4 because, after multiplying by log(2t)/k, the two sides are below 0.8+0.375 and above 0.949*1.38.
 At k = 300 all inequalities were checked exactly. Both sides are (constant)^k times a polynomial of degree at most 14 and the growth per step of the exponential side beats (301/300)^14, so they persist. QED

**Proposition 11.** Let k >= 32, k^3 < n <= ceil(4k^7/5) (or n <= 100k^7 if k >= 300), size bound at n-1. Then m/S <= 0.001.
*Proof.* R < 1 and P/(1-R) <= 0.001 S. For k >= 300 shown above. For 32 <= k < 300 exact check on intervals. S/D, D/G decrease and D, P, n(n-k) increase with n, so end values suffice. The bipartite inequality (D) of the text is not needed here. The worst case is k = 32 at the top, where R = 0.81. QED

### 4. Local argument for large v

**Proposition 12.** Let p = k-1. Suppose one of
 (I) v >= k^3 and m/S <= eps = 0.001 (alpha = 0.46, C* = 2.5),
 (II) v >= 4k^7/5 - 1 and m/S <= eps = 1.65/k (alpha = 0.499, C* = 2.3).
Then m <= 1. (x is any point, and maximality of its degree is not used.)
*Proof.* Suppose m >= 2. Lemma 4 excludes maximum intersections 1..4, so m >= w(5).
*Step 1, exceptional points.* Let U be the set of heavy singletons (a in at least w(k-1)/2 missing traces), u = |U|, W the other points off x. By Lemma 1 with h = k-1, **each trace extends to an edge of H by at most one point of W.** Since w(k-1) = C(v-1-k,k-2) >= 2 alpha C(v-1,k-2), each point of U is in at least alpha C(v-1,k-2) missing traces. For a uniform trace let X = its number of points in U, y = E X = pu/v, and let delta = m/S. Then E X(X-1) <= y^2 and E[X 1_missing] >= alpha y. Cauchy-Schwarz: alpha^2 y <= delta(1+y), so y <= eps/(alpha^2-eps) < alpha. And X 1_missing <= 1_missing + C(X,2) gives delta >= (alpha - y/2) y, which is increasing for y < alpha. This bootstraps to alpha - y/2 >= 1/C*. So u/v <= C* delta/p <= t0 := C* eps/p.
*Step 2, good incidences.* Call (a,A), a in A in H, good if a is in W and A-a is present. Bad incidences: at most m with a in W and A-a missing. With a in U: in edges that meet W charge them to the W-incidences. Since a trace with j points in U has at most one W-extension, they number at most sum_j (j/(k-j)) C(u,j)C(v-u,k-1-j) <= uS/(v-u-k+2). Edges inside U contribute at most 3.5k C(u,k-1) (Füredi, or the induction hypothesis, since u < n). Together at most 3m/p. So the number of good incidences is at least kq - m - 3m/p >= (p - 3/p) m.
*Step 3, degrees of i-sets.* Let D_i be the maximum number of edges of H through an i-set, A_i = 2C(p,i-1)/w(i), D'_k = 0, D'_i = A_i + (k-i)D'_{i+1}. Then D_i - 1 <= m D'_i: through an i-set I at most mA_i edges E have E\I heavy. The others pairwise meet off I, so all of them meet one fixed one, giving at most 1 + (k-i)(D_{i+1}-1).
*Step 4, buckets.* Fix a in W. Good edges at a pairwise meet off a (level 1 rule). Fix one, and put each good (a,A) in a bucket (a,b), b a common point with the fixed edge. At most vp buckets. In a bucket consider the (k-2)-sets A\{a,b}. The light ones (not heavy at level 2) pairwise meet.
*Step 5, a counting inequality.* If a bucket part has j sets with e ordered disjoint pairs then j <= s + sqrt(2e), s = D_3 + (k-2)^2 D_4. Proof: some member meets all but e/j of them. Attach each set meeting it to one of its points g. At least j - D_3 sets avoid g and each meets at most (k-2)D_4 sets attached to g. So e >= (j-e/j)(j-D_3) - j(k-2)^2 D_4, i.e. j(j-s) <= 2e.
*Step 6, few disjoint heavy pairs.* For two disjoint heavy (k-2)-sets the pairs completing both in H pairwise meet (two disjoint ones give a repeated union), so they form a star or a triangle. By the W-rule a star has at most one leaf in W and a triangle at most one vertex in W. So at most u+2 ordered pairs (a,b) with a in W occur. Hence sum of e over all heavy parts <= (mA_2)^2 (u+2).
*Step 7.* Sum step 5 over light parts (e = 0) and heavy parts, use Cauchy-Schwarz, divide by pm, use 1/m <= z := 1/w(5):
 1 - 3/p^2 <= 2v[D'_3 + z + (k-2)^2(D'_4+z)] + sqrt((2v/p) A_2^2 (2 + t0 v)). (B)
The right side decreases in v, since v/w(i) does for i >= 2. So for each k one check at the smallest v suffices.
 32 <= k < 300: exact check. Values at k = 32: regime I 0.210+0.188, regime II 0.000+0.974, against 0.997.
 k >= 300: A_2 <= 2.1k/v, D'_i <= 3(k/v)^{i-1}, z <= 30/v^4, t0 <= 0.015/p, so the first term is below 14/k and the root below 0.4. Contradiction. QED

### 5. Large n by random matchings

**Proposition 13.** Let k >= 32, n >= 4k^7/5, F admissible, |F| = M. Then some x has q <= 1.65 S/k, hence m/S <= 1.65/k.

Let b = k-2 and Q2 = C(n,2). *Common completions:* for disjoint nonempty equal-size sets X, X', the sets Z with X∪Z, X'∪Z in F pairwise intersect.

*Set-up.* Take b independent random partitions ("layers") of [n] into floor(n/b) blocks of size b plus a remainder. The l <= n labelled blocks are rows. Rows are compatible if they meet. A row has at most b^2 compatible rows, and pairwise compatible rows lie in different layers, so there are at most b of them. Keep (A,{y,z}) if A∪{y,z} is in F.

**Lemma 14 (link deletion).** Let a bipartite graph between rows and points be given, with some row pairs called incompatible. Let X be a set of incompatible pairs containing all those with at least two common neighbours, Y the point pairs having two incompatible common neighbours, and C the number of ordered triples (a,A,d) of distinct rows with {a,A}, {d,A} compatible and each having two common neighbours. One can delete at most |X|+|Y|+C edges so that no pair of X has a common neighbour.
*Proof.* Keep two invariants for the current graph: every incompatible pair with two common neighbours is still in X. Every point pair with incompatible common neighbours is still in Y. A pair of X with at most one common neighbour: delete one edge, retire it. Otherwise take {A,a0} in X with at least two common neighbours, y one of them. Let U = rows a at y with {a,A} in X, V = points z at A with {y,z} in Y. Delete ay (a in U) and Az (z in V). Let Gamma be the rows at y that form a compatible pair with A having two common neighbours. Also delete ay for each a in Gamma that is incompatible with some d in Gamma. Retire {a,A}, a in U, and {y,z}, z in V. Check: for a in U, any further common neighbour z of a and A has {y,z} in Y by the second invariant, so z is in V, so a, A have none left. If e, f are incompatible and still both joined to y and to some z in V, then before the step e and A shared y, z, so {e,A} was in X (then ey was deleted) or compatible, i.e. e in Gamma, likewise f, but then both lost y. So both invariants persist. The extra deletion of ay is charged to (a,A,d). It is charged once: afterwards a, A, d have no common neighbour, since any z ≠ y had {y,z} in Y. QED

*Use.* For a point w the link has A ~ y iff A∪{w,y} is in F. For incompatible (disjoint) rows A, B the common pairs form a star or a triangle. Put {A,B} into X for the link of the star centre, or of all three triangle vertices. Then every incompatible pair with two common neighbours in a link is in that X. After the deletions, for every point pair the remaining rows are pairwise compatible. Expected cost, in units of Q2:
- *X:* at most 3C(l,2) <= 3 Q2.
- *C:* at most 2b^2 times the number of compatible pairs with two common neighbours, summed over links. For rows from different layers with |A∩B| = j, 1 <= j < b, condition on A\B and B\A. J = A∩B is then uniform, and the common completions of the differences form an intersecting (j+2)-family. If it is a star the number of good w is at most 1 + nj/(n-2b) on average. If not, it is covered by (j+2)^2 point pairs and the average is at most (j+2)^2 C(j+2,2). Always at most (j+2)^4. At most nC(b,2) pairs meet at all, Pr(j >= 2) <= k^4/n^2, Pr(j = b) = 1/C(n,b). Total at most 81nC(b,2) + k^8 + n^3/C(n,b), times 2b^2 is below 0.01 Q2.
- *Y:* fix y, z. Let I be the intersecting family of common completions, of size k-1 =: g. A record in link w needs w∪A, w∪B in I with A∩B empty. If I is a star only its centre is possible. Otherwise call a point pair a core if it is in more than gC(n,g-3) members. Every member meets every core, and any two cores meet, so the cores form a triangle, a star or nothing. At most g^3 C(n,g-3) members contain no core. If w is in no core, at most g^2 C(n,g-3) members contain w, and one of w∪A, w∪B has no core. The expected number of such w is at most 4n^2 g^6 (C(n,g-3)/C(n,b))^2 <= 16k^10/n^2. If the cores cover at most 3 points, they give at most 3 records. Otherwise they form a star at z0 with at least 3 leaves. For a leaf w one of the two completions avoids z0, so contains all leaves. The expected number of such w is at most 2k^3/n, plus one for z0. Total below 3.01 per pair.
So at most 6.02 Q2 expected deletions.

*Dense triples.* The expected number of kept triples is l M C(k,2)/C(n,b) >= (k-0.01) Q2. So for a random point pair the expected number of surviving rows is at least k - 6.03 = b - 4.03, and it never exceeds b. So with probability at least 1 - 4.03/5 = 0.194 at least b-4 rows survive. Call a point triple dense if it is in more than 0.62 C(n-3,k-3) edges. Claim: at least 0.03 Q2 pairs lie in dense triples. Let d(yz) be the fraction of b-sets completing yz. Its average is at most M/N <= (k+1)/n.
 (i) The b-4 surviving rows have no common point: then two of them share two points, or every ordered pair of them extends to a triple of rows whose third row meets the first two in two different points. First moments, divided by (b-4)(b-5) in the second case: below 0.006.
 (ii) They have a common point z1 and yz is in no dense triple: with p(z1) the fraction of completing rows among b-sets through z1 we have p <= 0.62 and sum over z1 of p = n d. Layers are independent and each gives at most one such row. So the probability is at most sum over z1 of sum_{i<=4} C(b,i) p^{b-i}(1-p)^i, and this divided by p is increasing for p <= 0.62 < (b-5)/(b-1). Averaging: at most (k+1) sum_{i<=4} C(b,i) 0.62^{b-i-1} 0.38^i < 0.157 at k = 32, and it decreases by a factor at most (34/33)(31/27)0.62 per step.
 0.194 - 0.163 > 0.03.

*Common point.* For a dense triple T let a_T(u) be the density of F among k-sets containing T+u (0 for u in T). The mean over [n] exceeds 0.619 and the variance is at most 1/(4(k-3)) + 3/n. Both survive averaging over a set of triples. By the one-sided Chebyshev inequality at most 0.383 of the points have value <= 0.501. If a_T(u)+a_T(w) > 1.001, the common completions of u, w contain T∪Z' for more than 0.0005 of all Z'. A common completion avoiding T would have to meet all these Z', impossible. So every common completion of u, w meets T.
 Two dense triples T, T' meet: otherwise choose u, w good for both, extend T avoiding T'. Hence some x is in at least Q2/300 dense triples, whose pairs off x contain a matching of size 2000k. Let W be the points where the average of a_T over these 2000k triples exceeds 0.501. x is not in W and |[n]\W| <= 0.383n. For u, w in W more than 2k of these triples have a_T(u)+a_T(w) > 1.001, so a common completion (k-1 points) avoiding x would meet more than 2k disjoint pairs. So every common completion of two points of W contains x: **each trace extends to an outside edge by at most one point of W.**
 Counting incidences as in Proposition 12, step 2, with u <= 0.39v points off W: kq/S <= 1 + u/(v-u-k+2) + 3.5k (u/v)^{k-1} < 1.65. QED

### 6. Assembly

Induction on n. n <= 3k: section 2. 3k < n <= k^3: Proposition 10. k^3 < n <= ceil(4k^7/5) (or 100k^7 for k >= 300): Propositions 11 and 12(I). n >= 4k^7/5: Propositions 13 and 12(II). In each case (*) holds, and Lemmas 2, 3 give the size bound and the extremal families at n. QED

## Comparison with the text

Same strategy and the same key lemmas. Differences: Lemma 6 repairs (C), Proposition 11 avoids (D) and `bridge`, Proposition 10 avoids (H) and all extra tests for k < 300, and Füredi's bound can be replaced by the induction hypothesis. Everything else in the text that concerns k >= 32 I could prove as written. For the parts used only for k <= 31 (star-indicator refinement, (D) and its strengthening, padding bounds, T_* deduction, the h = 2 count, the degree test, regime 3) I also re-derived every inequality and found them correct, including the interval rules in "How intervals are checked".

## Computations

All exact integers or rationals, own code unless marked.

| Check | Range | Result |
|---|---|---|
| Author's `ranges643b.py` | k = 4..299 | reproduced, 3855 middle blocks |
| Author's `verify643.py`, `tails643b.py`, `audit643b.py`, `pivot643b.py` | as documented | reproduced |
| `own_base.py` | all 19885 pairs, 6 <= k < 200, n <= 3k | ok. Pairs needing the extra test: 10, all with k <= 11 |
| `own_finite.py` (Lemmas 4,6,7,8,9 only) | 32 <= k < 300, 3k < n <= k^3, and k^3 < n <= ceil(4k^7/5) | no failure |
| `t_scale.py` (Proposition 11 without (D)) | 32 <= k < 300, k^3 < n <= ceil(4k^7/5) | ok |
| `own_local_large.py` | regime I k = 13..300, regime II and all constants of section 5 for k = 32..300 (and up to 399, 500, 1000, 3000) | ok, monotone in k and v |
| `own_tail.py` | every inequality of the k >= 300 tail at k = 300..329, 400, 500, 777, about 35 values of n each | ok |
| `own_small.py`, `own_mid.py` | k = 4..31, whole table | ok. My code stops at exactly the same endpoints 23, 38, 81, 160, 278 |
| `t_spectral.py` | Lemma 5 and both forms of (D), brute force for 8 pairs (n,k) up to (11,5) | ok |
| `t_comb.py` | Lemma 14 (20000 random graphs, random pivots), step 5 (20000), two-step cover, Lemma 1 and the upper bound in Lemma 9 on random admissible families | ok |
| `t_types.py` | types 1 and 2 admissible, type 1 not extendable, small cases | ok |

Not done: the analytic statements for all k >= 300 were proved by hand and only sampled by machine. No exhaustive search for a counterexample beyond small random families.

## Lean 4 formalization

### Minimal set of lemmas for k >= 32

| Lemma | Status | Lean difficulty |
|---|---|---|
| 1, 2, 3 (missing traces, endgame, nothing larger) | elementary, in the style of Huang-Ma-Yang | easy to medium, 300-500 lines |
| 4 (incidence deletion) | elementary | medium, 150 |
| 5 (Kneser eigenvalues as a quadratic form, Hoffman-type) | **standard** (Johnson scheme) | medium, 400-700, not in Mathlib |
| 6, 7 (centre) | new arithmetic on standard ideas | medium, 250 |
| 8, 9 (capacity, pair count) | elementary double counting, Vandermonde, Cauchy-Schwarz | medium, 300 |
| 12 (local argument) | new | hard, 800-1200 |
| 14 (link deletion) | specialises Huang-Ma-Yang | medium to hard, 300-400 (terminating algorithm with invariants) |
| 13 (random layers, expectations, dense triples, common point) | new combination | **hardest part**, 1500-2500. Everything is finite averaging, so use sums over permutations, not measure theory |
| section 2 (base range) | standard spectrum plus a two-class argument | medium, 500, or drop it, see below |
| numerics for k >= 300 | elementary | tedious, 500-800 |
| finite checks 32 <= k < 300 | computation | see below |

Overall: feasible but large, about 5000 to 7000 lines, several weeks. The line counts are my estimates, not measurements. The risk is in section 5, not in the spectral part.

### The spectral part

Mathlib has no Kneser graph or Johnson scheme spectrum (I searched the local copy). It is not a serious obstacle. Only Lemma 5 is needed, and its proof uses just: A u_J = C(n-k-j,k-j) sum (-1)^|I| u_I (a cardinality count), nested subspaces, symmetry of A, and orthogonal projection in a finite-dimensional inner product space. No general spectral theorem. The bipartite version (D) is not needed for k >= 32. The variance bound in section 5 needs only one Cauchy-Schwarz step, no spectrum.

### An elementary replacement (sketch, not part of the claimed proof)

For larger k the centre can be found without any spectrum, with Katona's circle. I checked the steps below by hand and tested step 3 on 34008 random cases.
1. Put [n] on a circle uniformly at random, n >= 2k+1. The expected number of disjoint pairs of arcs of length k that are both in F is at most n(n-2k+1)/C(2k,k), because F has at most C(n,2k) disjoint pairs.
2. The expected number of arcs in F is nM/N >= k. An intersecting set of arcs has at most k members, with equality only for the k arcs through one position (n > 2k). So the order is *bad* (the arcs in F are not such a star) with probability at most beta = (n-k+1) n(n-2k+1)/C(2k,k).
3. If two orders differ by swapping neighbours, neither of which is the centre, and both are good, they have the same centre point. (Only two arcs change, and the centre position can move by at most one, and then only if the swap touches it.)
4. Fix x at a position and sort the other n-1 points by at most C(n-1,2) adjacent swaps. Each intermediate order is uniform. So a_x = Pr(centre = x) satisfies 2a_x(1-a_x) <= n^2 beta/2. As the a_x sum to at least 1-beta, if n^3 beta < 1 some a_x >= 1 - n^2 beta/2.
5. Then q <= N n^2 beta/2, which is S times a polynomial in n divided by C(2k,k).
This replaces Lemmas 5 and 6, needs no induction on n and no maximum degree, and gives q < D/2, hence q <= 2P, for k = 200, 250, 300, 400, 600 at every n = 2k+c with 8 <= c <= k and at the sampled n up to 100k^7 (`elementary.py`). For c = 2..7 the Kruskal-Katona theorem, which is in Mathlib (`kruskal_katona_lovasz_form`), closes the gap arithmetically at k = 300, 400. c = 1 still needs a separate small argument (the integer form in Mathlib is not enough there). It loses polynomial factors, so it suits "k >= 300", not "k >= 32".

### Finite checks

32 <= k < 300 needs of the order of 10^4 intervals with binomials of up to several thousand digits. With `native_decide` forbidden this must go through kernel arithmetic on Nat (a product formula for binomials, since `Nat.choose` by recursion is too slow). Probably feasible but slow. The sensible order of work:
1. Lemmas 1-4 and Proposition 12 (no spectrum, no probability). This gives "a centre with m/S <= 0.001 implies the exact result", already a clean theorem.
2. The centre lemma (Lemma 5, or the circle argument) and Lemmas 7-9: the exact result for k >= 300 and 2k < n <= k^7.
3. Section 5, which removes the upper limit on n. The threshold 4k^7/5 may be raised to any power of k if k is large, which leaves generous slack in all constants.
4. Only then, if wanted, the range 32 <= k < 300 by computation.
