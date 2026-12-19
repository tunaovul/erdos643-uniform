# Review C of reviewed_text_extension.md (independent adversarial referee)

*Edited for publication: file names of the reviewed texts and of the programs were changed to those used in this repository, and the paths of the referee's own scratch files were removed. Semicolons were replaced by full stops or commas, so that the text passes the lint of this repository. Nothing else was changed.*

Date: 2026-12-18. Text: `reviewed_text_extension.md` with its programs. My own code is in a scratch directory that is not kept. It imports none of the author's code.

Notation as in the text: v = n-1, p = k-1, b = k-2, c = n-2k, S = C(v,p), r = floor(v/k), M = S+r, x the centre, q = number of edges avoiding x, m = q-r = number of missing star traces, w_i = C(c+i-1,i-1), A_i = 2C(p,i-1)/w_i.

## Verdict

**No FATAL item. One FIXABLE item (a missing reason for a true bound, used twice). Seven COSMETIC items.**

| Claim | Verdict | Confidence | Basis |
|---|---|---|---|
| Short proof, k >= 10000, all n >= 2k+1, both extremal types | correct after FIXABLE 1 | 95% | every line re-derived by hand, numerical walk through the chain at k = 10^4 and 10^6, exact or brute-force tests of the lemmas |
| It uses no computation and nothing from A or B | true | high | see section 1 |
| 10 <= k <= 31, all n from B's first missing n on | correct, given B below that n | 94% | hand check, own program for every k in 10..31 |
| k = 5,6,7,8 up to 55, 128, 289, 641 | correct, given B | 94% | hand check, own program, every n and every admissible h |
| k = 9 for n >= 20000, k = 8 for n >= 60000, k = 7 for n >= 10^6 | correct, using Füredi's 3.5 C(u,k-1) (removable, see section 2) | 92% | hand check, own program |
| k = 4 up to 23 | unchanged from B, nothing new | as in B1, B2 | not redone |
| Combined statement "every k >= 10, all n >= 2k+1" | correct if B is | about 91% | for 32 <= k <= 9999 it rests entirely on the main text |

Not covered: novelty, the cited papers, a fresh review of A and B.

## FIXABLE 1. The choice of the record point is not justified in the case "common point c"

Locations:
- Short proof, "Finding a centre for n >= k^7", sentence "This costs at most p q_2 by counting members through b',c and choosing that point."
- "Bounding the records", case tau = 2, sentence "Elsewhere a witness avoiding a uses both b',c, giving at most b possible other choices of w per member."

Problem. There are up to C(n,p-2) = C(n,b-1) members through b' and c, and p choices of w in each. Counting literally as written gives p q_1, about k^2, not p q_2. Counting rows through b',c does give q_2, but then one must say why a sampled row A has at most b record points w. With the condition "wA is a common completion" alone this is false: a row can have about n such w.

The bound itself is true. Replacement text:

> Let w be a record point outside {a,b',c}, with witnesses wA, wB, where wA avoids a. Then A contains b' and c, so the expected number of such rows A is at most q_2. Fix A. If w and w' are two record points with the same row A, and w'B' is the second witness for w', then wA and w'B' are common completions, so they meet. Since A and B' are disjoint and w' is not in A, this forces w in B'. Also B' avoids b', hence contains a, and w is not a. So all record points with row A lie in {w'} together with B' minus a, which has b elements. The cost is at most b q_2.

A brute-force test over 3000 intersecting families found the maximum exactly b, so the constant is right and attained. No number in the text or the programs changes.

## COSMETIC

1. "E_yz nd = n|F|/C(n,k) by double counting": it is "at most" (missing factor C(n-b,2)/C(n,2)). Only the upper bound is used.
2. The short proof uses L for the degree baseline and for the error in (1), and p, b, b', P, P_c, W, B, d, h, K also change meaning between sections. This is the main obstacle to reading, and it must be cleaned up before formalizing.
3. "Those using both parts number at most sum i/(k-i)...": the left side counts incidences at U. Say that each mixed edge has at least one.
4. "kq <= v + m(1+...)" uses that a heavy set of size k-i lies in at most one edge because k-i > h. Say so.
5. Short proof, c = 1: "2q-r <= k+2" needs the line (2q-r)^2 n/K < 1, true because 2q-r <= 12k and K = C(2k+1,k).
6. The threshold 10^4 is set by the constants 0.05 and 0.003 of the dense-triple step. At k = 500, 700 and 1000 all other displays I evaluated still hold on my grid (n up to k^7). This is an observation, not a proof.
7. Füredi's bound is quoted from a secondary source and is needed only for k = 7, 8, 9 as written.

## 1. The short proof for k >= 10000

### Line by line

**Inequality (1).** Deleting a point and the size bound at n-1 give d_i >= C(n-2,k-2) = (p/v)S. Sum e_i = 1 - p/v + kr/S <= 1. Each p-set off T has at most one extension in W. The weighted sum equals (C(N+1,k) - C(u,k))/(w+1). The comparison with the integral holds because C(N-i,p)/C(v,p) <= (1-i/N)^p (N <= v) and x^p has slope at most p. The remainder C(u,p)+r is right for u < 2k (there C(u,k) <= C(u,p)) and for u >= 2k. Correct.

**Rows.** Three pairwise meeting, non-concurrent lines lie in a plane, so their directions (1,a,a^2) would be dependent. Correct, also in characteristic 2. The expected count I is exact for |F| = S.

**Deletion.** Checked: both lists stay supersets of what is needed. A retired target has no common neighbour left. A retired record needs no further action. A charge (A,{a,d}) cannot recur in the same link (no common neighbour left) nor in another (a and d have at most one common pair left anywhere). An incompatible pair is targeted at most once. Cost: at most 2 per incompatible pair, plus records, plus n C(b,2)(b-1)^2 charges. My own implementation passed 6000 random systems with all invariants asserted (1063 extra charges seen).

**Local rules.** The two lists of missing traces are disjoint, m >= w_i, at most m A_i heavy sets. If h <= 1 then (k-1)m <= k-1. For c >= 1.1k the bracket is at most 241, so (k-242)m <= k-1, impossible for m >= 2. Correct.

**Spectral part.** The scalars (-1)^j C(n-k-j,k-j), the bound dist^2 <= E, the degree identity and q <= E+kr+r are correct. This derivation does not have the defect both referees found in (C) of 643B: an exact check on 44548 cases has smallest slack 2.

**c = 1, and 2 <= c <= 1.1k.** Correct. For fixed h the ratio w_h/P_c is unimodal, so its minimum is at an end. The closest end is c = 2, where the ratio exceeds 10k by a factor about 30 at k = 10^4. The mode of Bin(k+a,3/13) is a = floor(0.3k).

**3.1k <= n <= 101k^3.** q <= 2DR/F_0, the diagonal costs at most half up to j, sum T_s = F_0/R (checked exactly for 12 <= k < 90), the first j terms carry at least 1/(k+3) of it, the packing bound d, inequality (3), and both cases of its contradiction are correct. Smallest logarithmic slack in (3) at k = 10^4: 2264.

**n >= k^7.** Expected count at least 0.98k, cost at most 3 plus records, records at most 4 (after FIXABLE 1), survivors at most 0.51b per pair when no triple is dense. Then a dense triple, a trace with extension density 0.05, excess above 0.997, a point above 0.3S, and by the same step d_x > 0.99S. Correct. Every error term decreases in n, so there is no hidden upper limit on n.

**Finishing for v >= 100k^3.** The bound u/v <= 3 delta/p, the loss of mixed edges, the recursion for Delta_i, the grouping at (a,b'), "at most one common completing pair" from uniqueness of W-extensions, and Cauchy are correct. At k = 10^4 the right side is about 0.04km against 0.9km.

**Equality and induction.** Correct: m = 0 gives a matching, m = 1 forces one exceptional edge, (r+1)k-1 covered points and k | n. Both types are admissible. A family of size M+1 would give a matching of r+1 edges off x.

**Complete and self-contained?** Yes, with FIXABLE 1 repaired. Inputs: induction on n from n = 2k, a field of order s with b <= s < 2b, linear algebra for nested spans, Cauchy-Schwarz, binomial estimates, and (21/20)^k > k^20 for k >= 10^4. No program and no statement of A or B is used.

### Minimal list of lemmas (the version to formalize)

F is a family of k-subsets of [n] and is *admissible* if distinct unordered disjoint pairs have distinct unions. Write M(n) = C(n-1,k-1) + floor((n-1)/k), D = C(v-k,p), K = C(n,k), B = C(n-2,k-1), F_0 = C(2k-1,k). Unless stated otherwise k >= 10^4, n >= 2k+1, F is admissible, |F| = M(n), and every admissible family on u points has at most M(u) edges for 2k <= u < n.

A. Combinatorics valid for every k >= 4.
1. *Completions.* E, E' disjoint, nonempty, of equal size, F admissible. Any two sets Z, Z' disjoint from E and E' with E+Z, E'+Z, E+Z', E'+Z' in F satisfy Z∩Z' nonempty.
2. *Base.* On 2k points an admissible family has at most C(2k-1,k-1)+1 edges.
3. *Degrees.* d_i = S(p/v+e_i) with e_i >= 0 and sum e_i <= 1.
4. *Trace count.* V' = W ∪ U disjoint, |W| = w, |U| = u, G a family of k-subsets of V' such that each p-set has at most one extension in G by a point of W. Then #{A in G : A∩W nonempty} <= (C(w+u+1,k) - C(u,k))/(w+1).
5. *Inequality (1).* For a p-set T with w extensions and a = w/(n-p): sum_{i in T} e_i >= 1 - (1/k) sum_{j<k} (1-a)^j - (1-a)^p - p^2/v - p/(n-p).
6. *Missing traces.* A, B edges off x, |A∩B| = i, 1 <= i < k: at least w_i missing traces contain A\B or B\A, so m >= w_i, and one difference lies in at least w_i/2 of them ("heavy"). There are at most m A_i heavy (k-i)-sets for i >= 2, and at most m for i = 1.
7. *Small intersections.* If m >= 2 and h is the largest intersection off x, then h >= 2. If h < k/2 then kq <= v + m(1 + sum_{i=2}^h i A_i).
8. *Endgame.* If some x has m <= 1 then F is of type 1 or type 2. Both types are admissible. If this holds for every admissible family of size M(n), no admissible family has M(n)+1 edges.

B. Spectral part.
9. *Disjointness form.* For any family of size s, with G = D - C(v-k-2,p-2) and delta the squared distance of its indicator to the span of the point indicators: 2 #(disjoint pairs) >= D s(s-S)/S + G delta, and sum_i (d_i - ks/n)^2 = B(s - s^2/K - delta).
10. *Centre.* If x has maximum degree then q <= (2C(n,2k) - DMr/S)/G + kr + r.
11. *Case c = 1.* m <= 1. (Uses 9, 10 and the diagonal n/K of the projection.)
12. *Case 2 <= c <= 1.1k.* m <= 1. (Uses 6, 10, the average intersection, the endpoint argument.)
13. *Union count.* For 3.1k <= n <= k^7: q <= k^14 S/F_0 and q <= 2C(v,k)/F_0.

C. Intermediate n.
14. *Inside unions.* sum over ordered pairs A != B off x of w_{|A∩B|} <= q m F_0/C(2k-2-h,k-1-h).
15. *Lower bound.* If q C(k,j) >= 2C(v,j), j = floor((k-1)/2), that sum is at least q^2 F_0 D/(6k C(v,k)).
16. *Case 3.1k <= n <= 101k^3.* m <= 1. (Uses 6, 7, 13, 14, 15 and the two estimates t <= 10, t >= 10.)

D. Large n.
17. *Rows.* For a prime s with b <= s < 2b there are b s^2 points with b partitions into b-sets ("rows"), distinct rows sharing at most one point, pairwise meeting rows having a common point, also for disjoint copies.
18. *Deletion.* Deterministic. Given rows on at most n points and kept pairs (A,yz) such that for disjoint rows the common pairs meet pairwise, one can delete at most n^2 + n C(b,2)(b-1)^2 + (number of records) kept pairs so that for each yz the remaining rows meet pairwise. A record is (w,yz) with two disjoint rows A, B for which (A,wy), (A,wz), (B,wy), (B,wz) are all kept.
19. *Records.* Under a uniform random injection of the points, for n >= k^7 and each yz the expected number of records is at most 4.
20. *No dense triple.* If every triple has conditional density at most 1/10, the expected number of remaining rows, averaged over yz, is at most 0.51b. With 18, 19 and the initial count 0.98k this is a contradiction.
21. *Centre for n >= k^7.* Some x has d_x > 0.99S. (Uses 5 twice.)
22. *Near a star.* If v >= 100k^3 and m <= 0.01S then m <= 1. Sub-steps: (a) u <= 3mv/(pS) for the number u of heavy singletons, (b) at least 0.99m edges avoid them, (c) Delta_3 <= 1 + 3m(k/v)^2, (d) 0.9km < 2vpk Delta_3 + sqrt(2vp) m A_2.

Assembly: 11, 12, 16 for n <= 101k^3, 13 with 22 for 101k^3 < n <= k^7, 21 with 22 for n >= k^7, then 8.

Advice for Lean. (i) Use a prime s from Bertrand's postulate instead of a power of two. The loss stays below 4k^3. (ii) Replace conditional exposure by counting: for 20 only the probability that a fixed set of ceil(b/2) rows through i all succeed is needed. (iii) Items 9, 19 and 20 look like the heavy ones, and 18 is fiddly but finite. (iv) Items 1 to 8 are elementary and hold for all k >= 4. They are worth formalizing first, since the smaller-k results also use most of them.

## 2. The sharpening for small k

### 10 <= k <= 31

New against 643B: a row design in which meeting rows share exactly one point (instead of independent random partitions), a sharper deletion count, the trace inequality (1) as the source of large degrees, an expectation bound on surviving rows (instead of "at least b-4 rows with probability 0.194"), and discarding edges that meet the exceptional points. B's large-n section needs k >= 32.

Ranges join: B ends at floor(k sqrt(C(2k,k)/2)) and the new argument starts at the next integer and has no upper limit. I recomputed both numerical columns of the baseline table: no mismatch. The induction uses the size bound for all smaller sizes, which A and B supply.

I re-derived (2), every record case (tau <= 1, 2, 3, >= 4), the triangle entry, the tail bound by convexity, and (L). All correct, with FIXABLE 1 for the entry (2p+b)q_2.

Do the programs test what is needed? Yes. `locate` checks the two endpoint conditions on each segment, which suffices by concavity. `design` covers every n from the start on. `matching` and `local_check` contain each term of the displays. All decisions use fractions.

My own program (own design search, own subdivision of the degree gap, finer choice of A) at the first missing n, at n+1, 2n, 10n, 1000n, n^3:

| k | first n | n'/n at least | matching margin | local test: left, right |
|---:|---:|---:|---:|---|
| 10 | 3040 | 0.98469 | 0.087 | 0.0654 > 0.0516 |
| 11 | 6533 | 0.99358 | 1.283 | 0.285 > 0.035 |
| 15 | 132102 | 0.99990 | 3.203 | 0.662 > 0.008 |
| 31 | 14954541911 | 0.99999 | 11.10 | 0.863 > 0.00003 |

All k from 10 to 31 pass, and the margins grow with n. The author's 0.039 at k = 10 is smaller because the mesh for A is coarser. For k = 10, 11, 12 I also tested the first 200 values of n and then every 97th up to 3n with the true best n' for each n: the worst margin for k = 10 is 0.108, at n = 3071. k = 10 is the tight case in both tests.

### k = 5, 6, 7, 8

What B's spectral bound still supplies is only that no intersection of size k-1 occurs. The new degree recursion and (L) do the rest. My program covers every n and every h from the small-intersection bound to k-2. Largest right sides: 0.8766, 0.7842, 0.6294, 0.4085, equal to the author's 877, 785, 630, 409 thousandths. The last 4 to 6 values of n for each k need B's strengthened inequality (the one using maximality of the degree), which I re-derived. At n = 56, 129, 290, 642 the exclusion of size k-1 fails, so the ends of the ranges are exactly where this method stops.

### k = 7, 8, 9 for large n

This argument uses no induction, so the gap below is not crossed silently. I checked the coarse estimate, the change of (1) with the constant B, the capped sum over J points, and the two-hit test. Own program at the cutoffs: margins 0.0268, 0.0790, 0.0714 (the author prints 26, 78, 70 thousandths). Auxiliary stage for k = 7: 1.21. Near-star tests pass. At 2, 10 and 1000 times the cutoff all margins are larger.

Füredi's bound can be removed. The text's own coarse estimate holds at every size where its denominators are positive, and it gives |F| <= 3.5 S from u = 375, 698, 1029 on for k = 7, 8, 9. Below that the trivial bound C(u,k) contributes far less than the allowance (3.5-B)/a_0^p and than the last term of l. I checked this numerically on a grid of u. It would make this section self-contained.

## 3. Rounding, monotonicity, equality

- In n: L, j, X, C_*, q_i, h_i, eta, the exceptional fraction, v/w_i (i >= 2) and sqrt(8v)/(c+1) decrease, and I increases. With D_1, D_2 formed at the smallest n, g(D_1)/D_1 is a valid bound later because g is convex with g(0) = 0. The text's warning never to take a difference of two varying bounds is respected: Y_0-Y is frozen at the cutoff.
- "First subset size at least a" is covered by testing a and a+p/v at the smallest v with the smallest alpha. G and G_2 are concave.
- In k for the short proof: every comparison reduces to (21/20)^k > k^20, which persists from 10^4 on.
- Equality: the argument gives m <= 1 at size M in every range, and the classification then uses no size condition beyond n >= 2k+1. Type 2 only for k | n. Correct.

## 4. Attempts to refute

None succeeded. These are small experiments and prove nothing beyond the families visited.

- Outside families: a counterexample near a star needs an outside family H whose conflicts are covered by fewer than |H|-r missing traces. I bounded the cover from below by a matching in the conflict graph. Local search at (k,n) = (4,9), (4,16), (4,23), (4,24), (4,25), (4,28), (5,38), (5,55), (5,56), (5,60), (6,81), (6,128), (6,129), (6,132), between 46000 and 440000 families each: the maximum of |H| - matching - r is 0, the value of the two known types.
- Structured outside families (all k-sets of a small set, stars, sunflower-like families, "two of three points", disjoint (k+1)-cliques) at (4,23), (4,24), (4,28), (4,40), (5,56), (6,129): all strictly below 0. Families with more than 200 edges were cut to 200, so this is evidence only.
- Whole families, delete-and-refill search: k = 4, n = 24 (first open case) best 1776 = M from a damaged star, 1775 and 1774 from two star-like mixtures, 684 and 419 from other starts. n = 25 best 2030 = M. n = 13 best 223 = M, also from random starts. k = 5, n = 16 best 1368 = M.

## Reproduction

The author's `verify643c.py` (1.7 s), `ends643c.py` (0.2 s), `round643c.py`, `records643c.py`, `local643c.py` and `stress643c.py` print the stated output here. `records643c.py` does not test the number of record points per row, so it does not detect FIXABLE 1.

## Open risks

1. For 32 <= k <= 9999 the claim "all n" is the main text, not this text.
2. k = 10 has little room (0.039 in the author's version, 0.087 in mine). It is exact arithmetic, but any change of a constant there must be re-checked.
3. The record estimates and the deletion count are the newest parts. They have had one reader here.
