# #643 | A uniform range for distinct disjoint unions

*This is the text as it was submitted for review, by GPT-6.3 Astra (OpenAI). Edited for publication: file names were changed to those used in this repository, and links to programs that this repository does not carry were turned into plain names. The displayed formula of the first paragraph was set as inline math, a hyphen before a formula was replaced by a space, and braces inside math were written as `\lbrace` and `\rbrace`, so that GitHub renders them. Nothing else was changed, so the statements about the literature are the author's own at the time of writing, and [README.md](../README.md) says what we found and what is known. The reports on this text are review_B1.md and review_B2.md. For how to run the programs see [scripts/README.md](../scripts/README.md).*

**PROVED** (with finite exact-arithmetic checks). Let $F$ be a family of distinct $k$-subsets of $[n]$ whose unordered pairs of disjoint edges have distinct unions. Then
$\max |F|= f(n;k)-1=\binom{n-1}{k-1}+\lfloor(n-1)/k\rfloor$
in every row below, always starting at $n=2k+1$.

| $k$ | Last $n$ covered |
|---|---:|
| $k\ge32$ | **all $n$** |
| $9\le k\le31$ | $\lfloor k\sqrt{\binom{2k}k/2}\rfloor$ |
| 8 | 278 |
| 7 | 160 |
| 6 | 81 |
| 5 | 38 |
| 4 | 23 |

**PROVED**. Throughout the table the only maxima up to permutation are the following.

1. A full star at $x$ and a maximum matching on the other points.
2. Only when $k\mid n$, take type 1, let $Y$ be the $k-1$ points off $x$ unused by the matching, and replace $\lbrace x\rbrace \cup Y$ by $\lbrace a\rbrace \cup Y$ for one point $a$ of the matching.

In particular at $(k,n)=(4,9)$ this gives 58 with only type 1, now by a proof independent of the earlier solver.

**CONJECTURE**. The same conclusion holds in the remaining ranges for $4\le k\le31$. No exception was found. The endpoints are proof bounds. There is no claim of a transition at the next integer.

**CONDITIONAL** (literature scope). The explicit uniform result is new as far as I found. [Huang, Ma and Yang, Theorem 1.2](https://arxiv.org/pdf/2609.37744) already prove the formula and both types for each fixed $k\ge4$ and sufficiently large $n$. The new ingredients here include inductive degree bounds coupled to two spectra, more local counts at intermediate sizes, and an effective random matching argument at large sizes. We use their ideas on deletion and missing traces, with quantitative arguments supplied below. [Zhang](https://arxiv.org/abs/2610.34038) treats triples, which are outside the statement.

## Proof structure — PROVED

Work at the target size $M$ and show that some star is missing at most one edge. We start with the implications of two intersecting edges off its centre. At intermediate sizes induction after point deletion and disjointness spectra give an upper bound on the number of outside edges. We contradict a deficit of at least two by counting inside unions or by a link argument. At large sizes a separate proof with random matchings supplies the input for the same link argument. We give the arithmetic and assembly of the ranges at the end.

### Missing traces

Use $v=n-1$, $r=\lfloor v/k\rfloor$, $S=\binom{v}{k-1}$, $M=S+r$ and $c=n-2k$. Fix a point $x$ and identify star edges with their traces off $x$. Let $H$ consist of the $q$ edges avoiding $x$ and $\mathcal M$ of the $m=q-r$ missing traces.

For $1\le h<k$ put $w_h=\binom{c+h-1}{h-1}$. If $A,B\in H$ meet in $h$ points, each choice of $h-1$ further points off $A\cup B$ and $x$ must extend at least one of $A\setminus B,B\setminus A$ to a missing trace. All $2w_h$ candidate traces are distinct. In particular $m\ge w_h$. Call a $(k-h)$-set heavy if at least $w_h/2$ missing traces contain it. At least one of the two differences is heavy. Write $a_h$ for the number of heavy sets at this level. Thus
\[
 a_1=m,\qquad a_h\le 2m\binom{k-1}{h-1}/w_h\quad (h\ge2).
\]
These are finite versions of the deficient links of Huang, Ma and Yang.

If all intersections in $H$ have size at most $L<k/2$, every heavy set at levels $1,\ldots,L$ occurs in at most one edge. Delete the incidences of that edge with its $h$ points off the heavy set. Each point is now incident with at most one edge, since every intersection lost all its incidences on at least one side. Hence
\[
 kq\le v+m+\sum_{h=2}^L h a_h .
\]
In particular if $L=1$ then $(k-1)m\le v-kr\le k-1$.

## Locating a centre by induction and spectra — PROVED

For $2k<n$ assume the size bound at $n-1$. The starting value at $2k$ follows by allowing at most one complete complementary pair. For $k\ge6$ we may instead start at $3k$ by [the previous result](reviewed_text_base_range.md). We require the inductive hypothesis only for the spectral step. Take a family of size $M$ and choose $x$ of maximum degree. Deleting each point gives
\[
 d_i\ge L=\binom{n-2}{k-2}+r-\lfloor(n-2)/k\rfloor .
\]
Set $N=\binom nk$, $B=\binom{n-2}{k-1}$, $D=\binom{v-k}{k-1}$, $G=D-\binom{v-k-2}{k-3}$, $F_0=\binom{2k-1}k$ and
\[
 V=M-M^2/N,\qquad E=\frac{2\binom n{2k}-DMr/S}{G}.
\]
If $f$ is the indicator, its squared distance to the span of the point indicators is at most $E$, with counting measure. Consequently
\[
 \sum_i(d_i-kM/n)^2\ge B(V-E).
\]
Here and below, to see the spectral facts, filter functions on sets by the spans of indicators of containing a fixed $j$-set, nested by summing one-point extensions. On $k$-sets the disjointness matrix takes such an indicator to $\binom{n-k-j}{k-j}$ times the indicator of avoiding the $j$-set. Inclusion-exclusion and symmetry yield eigenvalue $(-1)^j\binom{n-k-j}{k-j}$ on the successive orthogonal differences. On constants the eigenvalue is $ND/S-D$, on the first difference it is $-D$, elsewhere it is at least $-D+G$. The quadratic form at $f$ counts ordered disjoint pairs, at most $2\binom n{2k}$, giving the distance bound. Off constants the point Gram matrix has eigenvalue $B$, giving the degree bound.

Write $T=kM-nL>0$. A cap $z$ on $d_i-L$ forces
\[
 \lfloor T/z\rfloor z^2+(T\bmod z)^2\ge T^2/n+B(V-E)
\]
by moving mass to the largest entries up to the cap. Thus binary search for the smallest possible cap gives an upper bound on $q=M-d_x$. Alternatively bounding the sum of squares by $Tz$ and using $T\le B+kr$ gives
\[
 q\le (1-k/n)M-B(V-E)/T\le E+n+k. \tag{C}
\]
Indeed $V\ge V_0=(1-k/n)S=(n-1)B/n$, since $2S+r\le N$ (use $S\ge\binom{n-1}2$). Since $V_0kr/(B+kr)\le kr$, if $V-E\ge0$, use $B(V-E)/T\ge B(V_0-E)/(B+kr)\ge V_0-kr-E$. If $V-E<0$ the mean degree alone suffices.

Two refinements for $q\le Q$ are useful.

* Subtract the full star indicator. The difference has squared norm $2q-r$. Its squared projection on the point span is bounded by the sum of squares of its degree differences divided by $B$, by the smallest Gram eigenvalue. The degree difference at $x$ is $-m$, and off $x$ it is a difference of nonnegative degrees with sums $kq,(k-1)m$ and maxima at most $q,m$ respectively. Thus the numerator is at most $k(q^2+m^2)$, giving $(2q-r)(1-kQ/B)\le E$.
* Unions through $x$ give $q(D-m)\le\binom v{2k-1}=DP$ where $P=\binom vk/F_0$. Thus if $D>Q-r$ we may replace $Q$ by the smaller of it and $\lfloor DP/(D-Q+r)\rfloor$.

A further refinement uses $K=\binom vk$ and $y=1-m/S$. Disjoint pairs between $H$ and present star traces number at least
\[
 Dqy-\sqrt{D\binom{v-k-1}{k-2}\,q(1-q/K)m y}.
\]
Indeed the rectangular disjointness matrix on $k$-sets and $(k-1)$-sets of the $v$ points has row sum $D$. The product with its transpose has eigenvalues
$\binom{v-k-j}{k-1-j}\binom{v-k+1-j}{k-j}$ for $0\le j\le k-1$, then zero. This follows by the same filtration on both sides, applying inclusion-exclusion twice and using symmetry of the product. The displayed estimate follows by centring the indicators and using the second singular value. Thus
\[
 y-P/q\le\sqrt{\frac{k-1}{v-k}(1-q/K)y(1-r/q)}. \tag{D}
\]
Here $y(q)=1-(q-r)/S$. On $l\le q\le t$ use $y(t)-P/l$ on the left and $(1-l/K)y(l)(1-r/t)$ in the product on the right. The routine `single` discards whole intervals if the resulting left side is positive and its square too large. It searches larger $q$ first, using $r+1$ if none survive above it.

We also need a strengthening of (D), exploiting that $x$ is a maximum-degree point. Denote the first nonconstant singular value by $\sigma=\sqrt{D\binom{v-k-1}{k-2}}$ and put $\rho=(k-1)/(v-k)$. The second nonconstant singular value is at most $\rho\sigma$ by the displayed spectrum. Write $\mathbf a,\mathbf b$ for the degree vectors of the outside family and the present traces, respectively, each centred at its mean on the $v$ points. Set $B_1=\binom{v-2}{k-1}$, $B_2=\binom{v-2}{k-2}$. On the centred point spans the disjointness map takes point coefficients to their negatives times $\binom{v-k-1}{k-2}$, so the first nonconstant contribution to the **deficit** from $Dqy$ is $D\langle\mathbf a,\mathbf b\rangle/B_1$ (use $D/B_1=\binom{v-k-1}{k-2}/B_2$). Bound a fraction $\rho$ of this operator together with all higher levels by the operator norm $\rho\sigma$. Bound the remaining scalar product by $\|\mathbf a+\mathbf b\|^2/4$.

For $l\le q\le t$ let $z=M-q-L$. The sum of squared centred degrees off $x$ is at most
\[
 (T-z)(nz-T)/v\le G_*=(T-M+t+L)(n(M-l-L)-T)/v
\]
by bounding each excess $d_i-L$ by $z$ and using their total $T-z$. Both factors are nonnegative at a feasible $q$. If $U_*$ is the interval upper bound for the square root in (D), we have the further necessary condition
\[
 y(t)-P/l-(1-\rho)G_* /(4B_1 l)\le\rho U_* .
\]
Indeed the centred off-centre degrees are $\mathbf a+\mathbf b$, and the cross deficit is at most $(1-\rho)D G_* /(4B_1)+\rho\sigma\sqrt{q(1-q/K)my}$. Divide by $Dq$ and use $q\ge l$. The code tests both inequalities by clearing denominators and squaring only positive left sides. Its optional allowance stops the search once $m$ is sufficiently small.

For blocks $a\le n\le b$ write a subscript for evaluation at that ground size. The binomial identity suggested in the question gives exactly
\[
 E/S=\left(\frac{2n(n-k)}{k^2\binom{2k}k}-Mr/S^2\right)D/G.
\]
For $E/B$ multiply by $(n-1)/(n-k)$. In particular from (C)
\[
 q/D\le R=\frac{b+k}{D_a}+
 \frac{2b(b-k)S_a}{k^2\binom{2k}k G_a}.
\]
Here $S/D$ and $D/G$ decrease with $n$ by their product formulas. For $R<1$ this gives $q\le P_b/(1-R)$. Also, if $R+2(P/S)_b(S/D)_a\le1$, we first get $q\le D/2$, then $q\le2P$. We use $P/S=(n-k)/(kF_0)$.

These interval tests are pointwise implications from the preceding size bound, so induction in increasing $n$ remains valid even when a whole block is verified at once.

## Counting inside unions — PROVED

Here we give the tests for eliminating $m\ge2$ in the remaining spectral range. Set $w_0=0$, let $h$ be the maximum intersection of distinct outside edges, and assume $m\ge2$. Then $h\ge2$. For $2\le i<k/2$ put
\[
 \lambda_i=1+\sum_{j=2}^i2j\binom{k-1}{j-1}/w_j .
\]
If $(k-\lambda_i)w_i>k-1$, the incidence argument excludes $h=i$ since $m\ge w_i$ and $v-kr\le k-1$. This is the test used in `first_high` and at the start of `local`.

Write $R_u$ for any upper bound on the number of outside edges in $u$ points. If $j$ outside edges are in $u$ points, summing intersections via point degrees gives average intersection at least $(jk^2/u-k)/(j-1)$ for $j>1$. In particular $j\le u(k-h)/(k^2-uh)$ for positive denominator. Also any collection of $k$-sets in those points with pairwise intersections greater than $h$ can contain at most one of the $j$ edges. Averaging permutations of such a collection of size $s$ gives $j\le\binom uk/s$. We use all $k$-sets with at least $i$ points in a fixed $(2i-h-1)$-set, for $h+1\le i\le\min(k,u-k+h+1)$. In particular
\[
 R_{2k-1}\ \text{can be taken at most}\quad
 F_0/\binom{2k-2-h}{k-1-h} \tag{E}
\]
by taking $i=h+1$.

Each $(2k-1)$-set off $x$ containing $j$ outside edges must have at least $j-1$ missing complements. Their total over all such sets is at most $qm$, counting disjoint pairs with missing traces. Put $d=R_{2k-1}$. Counting ordered pairs and using $j(j-1)\le d(j-1)$ for $j\ge1$ gives
\[
 Z:=q^{-2}\sum_{A\ne B\in H} w_{|A\cap B|}\le d m/q. \tag{F}
\]
Vandermonde gives $w_i=\sum_{s=1}^k\binom{c-1}{s-1}\binom is$. Sum through the $s$-sets, using Cauchy–Schwarz and subtracting the diagonal, to get
\[
 Z\ge \sum_{s=1}^k \binom{c-1}{s-1}\binom ks
 \max\left(0,\frac{\binom ks}{\binom vs}-\frac1q\right). \tag{G}
\]
Two integer variants are useful. Let $J(a,b)=b\binom{\lfloor a/b\rfloor}2+(a\bmod b)\lfloor a/b\rfloor$. This is the minimum sum of binomial coefficients of order two when distributing $a$ objects in $b$ boxes, by balancing. Thus half the numerator of $Z$ is at least
\[
 \sum_s\binom{c-1}{s-1}J(q\binom ks,\binom vs),
 \qquad\text{and at least}\qquad
 \binom q2 w\left(J(qk,v)/\binom q2\right),
\]
where $w$ interpolates linearly between integer arguments. The latter follows by convexity. Both variants also apply with just $l\le q$ selected edges instead of all $q$ in the numerators.

### Strengthening the capacity bounds

For clarity we detail `shadow`, since small uniformities depend on this test. Fix $u$ points with $k\le u\le2k-1$ and suppose there are at least $j\ge2$ outside edges there. Choose $j$ of them. Pad with a fixed $s$-set of the other $v-u$ points where $2k-1-u\le s\le\min(h-1,v-u)$. Consider the $(2k-1)$-sets consisting of this padding and $2k-1-s$ of the $u$ points. Count missing complements of the selected edges there with multiplicity. This count is at least
\[
 j\binom{u-k}{k-1-s}-\binom u{2k-1-s},
\]
by subtracting one per possible union. Two selected edges meeting in $i$ points occur together in exactly
\[
 g(i)=\binom{u-2k+i}{u-2k+1+s}
\]
such sets. This function is convex nondecreasing with linear interpolation on $i\ge2k-u$. Their mean intersection is at least $I=\max(2k-u,(jk^2/u-k)/(j-1))$. So as in (F) the count is also at least
\[
 2\binom j2 g(I)/R_{2k-1-s}.
\]
Take the ceiling of the maximum. A missing trace counted here uses exactly this padding and $k-1-s$ inside points. Its multiplicity is at most $R_{u-k+1+s}$ by disjointness. Divide and take a ceiling again to obtain a lower bound on distinct missing traces. Sum over paddings, multiplying by $\binom{v-u}s$, and over $s$. The sum cannot exceed $m$.

The two indices of $R$ used here are at most $u$. Initial bounds are the packing bounds above capped by the upper bound on $q$. Update them in increasing order of $u$. The lower test increases weakly with $j$, so the binary searches discard only impossible sizes. At $u=2k-1$ testing one size above the desired cap suffices. All tests work with an upper bound on $h$.

### A shortcut for larger $k$

For $k\ge42$ put $j=\lfloor(k-1)/2\rfloor$, $R_*=\binom vk/D$. Suppose $q\binom kj\ge2\binom vj$. In (G) the terms through $j$ then retain at least half their value without diagonal subtraction. The unsubtracted terms
$T_s=\binom{c-1}{s-1}\binom ks^2/\binom vs$
sum to $F_0/R_*$ by counting co-occurrences including the diagonal for the complete outside family. Through $j$ they sum to at least $1/(k+1)$ of the total. Indeed for $s\ge j$ the ratio
\[
 T_{s+1}/T_s=(c-s)(k-s)^2/((v-s)s(s+1))
\]
on the positive support is at most $1.2$ at $j$, and at most one afterwards (here $c\ge k$). There are at most $k/2+1$ remaining terms. Therefore (E) and (F) contradict
\[
 \binom{2k-2-h}{k-1-h}>2(k+1)R_* . \tag{H}
\]

### Additional finite tests

Here $x$ is chosen by the inductive spectral argument. For each point $a\ne x$ write $i_a$ for its degree among missing traces and $d_a'$ for its outside degree. Then
\[
 d_a'\ge i_a+r-\lfloor(v-1)/k\rfloor
\]
by the inductive lower bound on the full degree. Thus the number $T_*$ of disjoint pairs with a missing trace is at most
\[
 qm-\left\lceil\frac{2J((k-1)m,v)+(k-1)m}{k-1}\right\rceil,
\]
since the sum of overlaps is at least $\sum i_a^2$ and each nonzero overlap has size at most $k-1$. In (F) one may replace $m/q$ by $T_*/q^2$.

If $h\le2$ there are at least $(k-1)q+r$ incidences $(a,A)$ with $A-a$ a present trace, since each missing trace occurs in at most one outside edge. At a given point such incidences require pairwise intersection two, and each such edge pair can contribute at most twice. Thus half the numerator of $Z$ is also at least
\[
 J(qk,v)+(c-1)\left\lceil J((k-1)q+r,v)/2\right\rceil .
\]
Moreover $q^2 Z\le 2T_*+m(m-1)$. At most one complement is present in each union. Ordered pairs with one present cost at most twice the missing complements. For two distinct missing complements $X,Y$, the outside edges must be the two differences of $X,Y$ extended by the same one or two points. Common completions of the differences intersect. For singletons this gives uniqueness, and for two points two distinct intersecting completions would give two outside edges sharing $k-1>2$ points. Hence each ordered $X,Y$ occurs at most once.

Finally an intersection of size $h$ implies $i_a\ge\lceil w_h/2\rceil$ for some $a$, by taking a point of the heavy difference. Counting star-outside unions containing $a$ gives, with $D_1=\binom{v-k-1}{k-2}$,
\[
 d_a'(D-m+i_a)+(q-d_a')\max(0,D_1-i_a)\le\binom{v-1}{2k-2}.
\]
In the first term traces containing $a$ cannot be partners. In the second they are required. For $l\le q\le t$ when $D-t+r\ge D_1$, we may substitute $t-r$ for $m$, $l$ for $q$ (clipping the second count at zero), then the lower bound for $d_a'$ since this new left side is increasing in it. The routine `possible` tries each potential $i_a$ for $k=4$. Otherwise it uses just $i(D-t+r+i)$ with $i=\lceil w_h/2\rceil$. Failure also excludes a heavy singleton when tested at $h=k-1$, even without an actual intersection of that size.

### How intervals are checked

For $n\in[a,b]$ use $v=b-1$ in denominators and box counts, and the minimum $c=a-2k$, $r=\lfloor(a-1)/k\rfloor$ for costs and the initial lower bound $l=r+w_h$ after small intersections have been excluded. Given $q\in[l,t]$, use $m\le t-r$ to cap $h$ by $w_h\le t-r$. In (G) use $l$ for $q$. In the integer variants use $l$ edges in the numerator and $t^2$ in the denominator. To bound $T_*/q^2$ use $(t-r)/t$ less the overlap deduction with $m\ge\max(0,l-\lfloor(b-1)/k\rfloor)$ divided by $t^2$. These choices weaken all tests. In the padding bounds use $a-1$ for the available points, discarding extra paddings. The extra tests involving exact degrees in `possible` are used only at a single $n$. If a lower bound $Z_0$ on (F)'s left side and an upper bound $T_0$ on $T_*/q^2$ are known, it suffices to cap $d$ by $\lceil Z_0/T_0\rceil-1$ for positive $T_0$. Unsuccessful intervals split into exhaustive smaller intervals or report failure, never success based on a sample.

The shortcut `fast` uses $q\ge l$ to raise the minimum possible $h$ by the point-degree average on $b-1$ points, then updates $l$. Bound $R_*$ by $r_*=(b-k)S_a/(kD_a)$. Since $w_h/D\le q/D\le r_*/(F_0(1-R))$ when $R<1$, evaluate the decreasing ratio $w_h/D$ at $b$ to upper-bound $h$ by binary search. The code then tests (H) with these worst bounds and checks the prerequisite at $l,b-1$.

To reach the local regime with $m/S\le\epsilon$, `bridge` first tries $q\le2P$ as above. It also uses $q/S\le H_0=R D_a/S_a$ directly from (C) and the formula for $E/S$. For $\epsilon<H_0<1$, if $q/S\ge\epsilon$, then $qy/S\ge t_*=\min(\epsilon(1-\epsilon),H_0(1-H_0))$. Dividing (D) by $y$ forces
\[
 1-(P/S)_b/t_*\le\sqrt{(k-1)/((a-1-k)(1-H_0))}.
\]
This can discard a block at once. Remaining single sizes use the full spectral tests.

## Large ground sets — PROVED

Here is the argument giving uniformity in $n$. It uses the bipartite representation and the graph deletion idea of [Huang, Ma and Yang, §§5–6](https://arxiv.org/pdf/2609.37744). We give the details because we need numerical bounds. We allow higher deletion costs and look directly for dense triple links using independent matchings. In particular we do not need to make all common neighbourhoods stars in advance.

Suppose $k\ge32$, $n\ge4k^7/5$ and $|F|=M$. Write $b=k-2$, $P=\binom n2$, $L=b\lfloor n/b\rfloor$. Independently in each of $b$ layers randomly permute the $n$ points and take consecutive disjoint blocks of size $b$, discarding the remainder. The $L$ labelled blocks are called rows. Keep a triple $(A,y,z)$ for row $A$ and unordered point pair $yz$ if $A\cup\lbrace y,z\rbrace \in F$. Call rows compatible if they intersect. They have at most $b^2$ compatible neighbours each and any pairwise compatible collection has size at most $b$.

Use repeatedly the observation that for two disjoint, nonempty equal-sized sets the family of their common completions in $F$ is intersecting. Two disjoint completions would give two decompositions of the same union. In particular the graph of common pairs for two incompatible rows is a star (possibly empty) or a triangle.

### Deleting triples

For each point $w$ consider the bipartite graph with rows on one side and points on the other, joining $A$ to $y$ when $(A,w,y)$ is kept. We will delete triples so that each pair of points is left with pairwise compatible rows. For each incompatible pair of rows, assign it to the link at the centre of its common star if nonempty (choose either endpoint for one edge), or to all three triangle links in the triangle case. These assignments cover all common pairs.

Here is the needed graph argument, a specialization of the pivot in Huang–Ma–Yang Lemma 6.3. In each link take the assigned row pairs as targets $X$, and also record as $Y$ all point pairs whose common neighbours include incompatible rows. Every incompatible row pair with two or more common neighbours in this link is targeted, by the assignments. Call any pair with at least two common neighbours a diagonal. One can remove every common neighbour of every target by deleting at most
\[
 |X|+|Y|+\#\{(a,A,d): a,A,d\text{ distinct rows},\ a,A\text{ and }d,A
 \text{ compatible diagonals}\}
\]
edges. Apply this independently on the initial links and take the union of the indicated triple deletions.

Indeed, drop a target with zero or one common neighbour at cost at most one edge. Otherwise pick a target with row $A$ and common neighbour $y$. Let $U$ be the other neighbours $a$ of $y$ targeted with $A$, and $V$ the other neighbours $z$ of $A$ recorded with $y$. Delete $ay$ for $a\in U$ and $Az$ for $z\in V$, retiring the corresponding targets and records. Also among neighbours of $y$ forming compatible diagonals with $A$, delete the edges to $y$ of all those participating in an incompatible pair in that group.

For every $a\in U$ all other common neighbours with $A$ were in $V$, since they form a recorded pair with $y$. A retired point pair $y,z$ can now have common neighbours only among the compatible diagonals with $A$ just considered, and these survivors are pairwise compatible. These facts preserve the two invariants that all incompatible row diagonals are targeted and all point pairs with incompatible common rows are recorded. The extra deletions are covered by the ordered triples displayed above, using both orders of each incompatible pair $a,d$. No such charge repeats, since $a,A,d$ have lost every common neighbour. Any common neighbour other than $y$ would have belonged to $V$ by incompatibility of $a,d$. This proves the bound.

The row targets cost at most $3P$ over all links. We estimate the two other terms in expectation.

* **Compatible diagonals.** The expected number of links in which a fixed pair of rows forms a diagonal, conditional on intersection size $j$ with $1\le j<b$, is at most $(j+2)^4$. Indeed, condition further on their two differences. The intersection $J$ is uniform on the remaining points. Common completions of the differences form an intersecting $(j+2)$-family there. We count points of degree at least two in the graph of pairs completing $J$ in this family. If the family is a star the expected count is at most $1+nj/(n-2b)$. Otherwise the family is covered by at most $(j+2)^2$ pairs, meaning that every member contains some such pair. To see this take one edge and for each of its points take an edge avoiding that point. Intersect first the original edge, then the chosen avoiding edge. Thus on $p=n-2(b-j)$ points the size is at most $(j+2)^2\binom pj$, and the expected number of graph edges is at most $(j+2)^2\binom{j+2}2$. This bounds the number of points of degree at least two as well. Conditional on $j=b$ use $n$. Across independent layers $\Pr(j\ge2)\le k^4/n^2$ by counting shared pairs, and $\Pr(j=b)=1/\binom nb$. At most $n\binom b2$ pairs meet deterministically by summing through each point. Consequently the expected total number of compatible diagonals across links is at most
\[
 81n\binom b2+n^2(k^8/n^2+n/\binom nb).
\]
Multiplying by $2b^2$ bounds the expected triple charges by $0.01P$, using $\binom nb\ge\binom n4\ge n^4/30$.

* **Point records.** Fix $y,z$ and let $\mathcal I$ be their intersecting family of common completions of size $l=k-1$. A record in link $w$ needs $wA,wB\in\mathcal I$ with disjoint rows $A,B$, writing juxtaposition for union. For a star only its centre is possible. Otherwise call a pair a core if it lies in more than $l\binom n{l-3}$ members. Every member meets every core, since a disjoint member would bound the count by this threshold. Likewise any two cores meet, since all members containing one must meet the other. Thus the cores are a triangle or a star or empty. By the two-step covering argument above at most $l^3\binom n{l-3}$ members contain no core. For $w$ outside all cores, at most $l^2\binom n{l-3}$ members contain $w$, by meeting a fixed member avoiding $w$ and using the threshold. Also at least one of $wA,wB$ must contain no core. With $D_b=\binom nb$, two specified rows have joint probabilities at most twice those of independent uniform blocks, since within a layer they are conditioned to be disjoint. So these $w$ contribute in expectation at most
\[
 4n^2 l^6\left(\binom n{l-3}/D_b\right)^2\le 16 k^{10}/n^2,
\]
where the extra factor $l$ in $l^6$ allows all choices of $w$ in the member containing no core.
If the union of the cores has at most three points, allow three records there. Otherwise they form a star at $z_0$ with at least three leaves. For a record at a leaf one completion must avoid $z_0$ and thus contain every leaf. There are at most $\binom n{l-3}$ such completions, and at most $l$ leaves if any such completion exists. Their expected contribution is at most $ln\binom n{l-3}/D_b\le2k^3/n$. Allow one more record at $z_0$. In all cases the expectation is at most $3.01$ per point pair.

### Dense triples

Before deletion the expected triple count divided by $P$ is
\[
 \frac{LM\binom k2}{D_bP}
 \ \ge\ k\frac{L}{n}\frac{(n-k+2)(n-k+1)}{n(n-1)}>k-0.01 .
\]
Thus for a uniform random point pair the expected surviving row count is at least $b-4.03$. With probability at least $1-4.03/5$ it has at least $b-4$ surviving rows.

Call a triple of points dense if it occurs in more than $0.62\binom{n-3}{k-3}$ edges. We show that at least $0.03P$ point pairs lie in dense triples. For a point pair $y,z$, let $d$ be the proportion of all $b$-sets completing it. Averaged over point pairs this is $M/\binom nk\le(k+1)/n$. Any pairwise compatible collection uses distinct layers. If it has no common point, it has two rows sharing at least two points or three rows with the first two meeting in one point and the third meeting both off that point. Put $s=b-4$. If a pairwise compatible collection of at least $s$ rows with no common point exists and there is no witness of the first kind, **each ordered pair** of rows in that collection can be used as the first two rows of a witness of the second kind, since some row avoids their intersection. Thus the probability of such a pairwise compatible collection with no common point among the completing rows of the random pair is at most
\[
 n^2\frac{k+1}n\frac{k^4}{n^2}
 +\frac{n^3}{s(s-1)}\frac{k+1}n\frac{k^2}n\frac{2k^4}{n^2}<0.006 .
\]
We count only witnesses using distinct layers. This uses the first moment of each witness count over labelled rows and independence across distinct layers. In the last factor we choose one point from each of two sets and require both in the third row.

For a fixed possible common point $z_1$, let $p_{z_1}$ be the fraction of rows completing $y,z$ among all $b$-sets through $z_1$. Then $\sum p_{z_1}=nd$. Each layer supplies at most one row there with success probability at most $p_{z_1}$, independently. If $y,z$ belong to no dense triple then $p_{z_1}\le0.62$ since the denominator $\binom{n-1}{k-3}$ is at least $\binom{n-3}{k-3}$, and the numerator is zero if $z_1$ equals an endpoint. For $0\le p\le0.62$ the binomial upper tail for at least $b-4$ successes in $b$ trials divided by $p$ is increasing, term by term since $(b-5)/(b-1)>0.62$. Summing over $z_1$ and averaging gives probability at most
\[
 (k+1)\sum_{i=0}^4\binom bi(0.62)^{b-i-1}(0.38)^i<0.157 .
\]
This holds at 32 and each summand decreases, by successive ratio at most $(34/33)(31/27)0.62$. Subtracting these two error probabilities proves the claim.

### A common point

For each dense triple $T$ consider its link on $p=n-3$ points with uniformity $s=k-3$ and density $\rho$. The conditional densities through each point have mean $\rho$ and variance at most $\rho(1-\rho)(p-s)/(s(p-1))$. Indeed project the centred indicator onto the point indicators as in the spectral calculation above, with Gram eigenvalue $\binom{p-2}{s-1}$ off constants, and divide degrees by $\binom{p-1}{s-1}$. Define $a_T(u)$ to equal this conditional density off $T$, and zero on $T$. For a uniform point of $[n]$ its mean exceeds $0.619$ and its variance is at most
\[
 V_*=1/(4(k-3))+3/n.
\]
These bounds hold also for the pointwise average of the functions for any nonempty fixed collection of dense triples, by convexity of squared norm after centring. For each such average the fraction at most $0.501$ is bounded by
\[
 V_* /(V_*+0.118^2)<0.383 .
\]
Indeed for a centred variable of variance $V$ the probability of falling below $-t$ is at most $V/(V+t^2)$ by applying the second moment to the variable shifted down by $V/t$.

If $a_T(u)+a_T(w)>1.001$ for distinct points then neither lies in $T$. Their common completions in $F$ contain $T$ extended by more than $0.0005\binom{p-2}{s-1}$ different sets of size $s-1$. Indeed restricting either conditional link to avoid the opposite point loses at most $(s-1)/(p-1)$ of the original sample space. The two restricted densities sum to more than $1.0005$. Thus every common completion of $u,w$ meets $T$, since one avoiding $T$ could meet at most fraction $k(s-1)/(p-2)<0.0005$ of all extensions. Also one can choose the extension avoiding any given $k$ points off $T$.

Dense triples therefore intersect pairwise. For disjoint triples take two points $u,w$ above $0.501$ for both individual functions, and extend one triple avoiding the other, a contradiction. Fix a dense triple. Some point $x$ of it belongs to at least $0.03P/9$ dense triples by the pair coverage. Their pairs off $x$ contain a matching of size $2000k$, since otherwise endpoints of a maximal matching would bound the pair count by $4000kn$. Let $W$ be the points where the average of $a_T$ over these $2000k$ triples exceeds $0.501$. Then $x\notin W$ and $v-|W|\le0.383n<0.39v$. For two points of $W$ the average sum exceeds $1.002$, so a fraction greater than $0.001$ of the triples have sum above $1.001$, since each sum is at most two. Every common completion must hit each of these triples. Their pairs off $x$ are disjoint and number more than $k-1$, so every common completion contains $x$.

Consequently each $(k-1)$-set off $x$ extends to an outside edge by at most one point of $W$. We record the counting implication for reuse. Write $U$ for the $u$ points off $x$ outside $W$. The number of $W$-incidences in outside edges is at most $S$. In edges meeting $W$ the number of $U$-incidences is at most
\[
 \sum_{j=1}^{k-1}\frac j{k-j}\binom uj\binom{v-u}{k-1-j}
 \le \frac{u S}{v-u-k+2}. \tag{A}
\]
Charge each $W$-incidence its indicated weight by deleting its point to obtain the trace. The inequality follows by replacing $j$ by $j-1$ in both binomial factors (the multiplier becomes $(u-j+1)/(v-u-k+1+j)$).
Edges wholly in $U$ number at most $3.5\binom u{k-1}$ by [Füredi's bound, quoted in Pikhurko–Verstraëte (1)](https://mathweb.ucsd.edu/~jverstra/generalizedc4.pdf), with smaller $u<2k$ also immediate by counting all edges. Thus
\[
 kq/S\le 1+\frac{u}{v-u-k+2}+3.5k(u/v)^{k-1}<1.65 .
\]
This finishes the large-ground-set argument.

For clarity, all the uniform numerical relaxations here have slack already at $k=32$ and $n=4k^7/5$. For the compatible diagonal charge divided by $P$ use
\[
 \frac{162k^4+4k^{10}/n+120k^2/n^2}{n-1}<0.01 .
\]
For the initial row count use $L>n-k$ and a relative loss at most $3k/n$. The two witness terms sum to at most $(1+1/k)(1+2k^2/((k-6)(k-7)))/(0.8 k^2)<0.006$. The variance, record error bounds and these upper bounds decrease after substituting the minimum $n$. The matching estimate needs $0.03P/9>4000kn$, immediate at this scale. The term $k(0.39)^{k-1}$ decreases, as does $(k-2)/(n-1)$ at the minimum $n$.

## A local argument for large $v$ — PROVED

Use the following regimes. Put $p=k-1$.

* For $k\ge13$ take $v\ge k^3$ and $m/S\le\epsilon=0.001$.
* For $k\ge32$ take $v\ge\lceil4k^7/5\rceil-1$ and $m/S\le\epsilon=1.65/k$. This includes the conclusion just obtained.
* For $k=9,10,11,12$ take $v\ge530,680,820,1000$ respectively, up to $n=\lfloor k\sqrt{\binom{2k}k/2}\rfloor$. Use $\epsilon=0.02,0.007,0.004,0.002$ respectively and $m/S\le\epsilon$. Here $x$ comes from spectral induction.

We prove $m\le1$. This is a version of the deficit argument in Huang–Ma–Yang §3. Two useful changes are to count incidences at points outside the exceptional set, and to bound almost-intersecting links by looking at extensions through **two** points.

Suppose $m\ge2$. The small-intersection test above excludes maximum intersection at most four, so $m\ge w_5$. Let $U$ now be the $u$ heavy singletons (level $k-1$) and $W$ their complement off $x$. Each trace extends in $H$ by at most one point of $W$ by the heavy-difference rule.

In the last regime $U$ is empty by the test `possible` on every $n$ with $h=k-1$, $t=r+\lfloor\epsilon S\rfloor$. The next paragraph concerns the first two regimes.

Write $\delta=m/S$, $y=pu/v$, $\alpha=0.46$ in the first regime and $0.499$ in the second. Each point of $U$ belongs to at least $\alpha\binom{v-1}{p-1}$ missing traces since
\[
 w_{k-1}/\binom{v-1}{k-2}\ge 1-k(k-2)/(v-k+1)\ge2\alpha.
\]
The first inequality just avoids $k$ forbidden points. For a uniform trace let $J$ count its points in $U$. Then $\mathbb EJ=y$, $\mathbb E[J(J-1)]\le y^2$, and $\mathbb E[J1_{\mathcal M}]\ge\alpha y$. Cauchy–Schwarz gives $y\le Y=\epsilon/(\alpha^2-\epsilon)$. By subtracting $\mathbb E\binom J2$ we obtain $\delta\ge(\alpha-y/2)y$. In the first regime $\alpha-Y/2\ge0.4$. In the second, $Y<\alpha$ and $0.12(\alpha-0.06)>\epsilon$, so $y<0.12$ by monotonicity and $\alpha-y/2>1/2.3$. Thus $u/v\le C_*\delta/p\le t_0=C_*\epsilon/p$, where $C_*=2.5$ in the first regime and $2.3$ in the second.

An incidence $(a,A)$ in $H$ is good if $a\in W$ and $A-a$ is a present trace. In the first two regimes, by (A) and the bound on edges in $U$ there are at most $3m/p$ incidences at $U$, since
\[
 \frac{C_*}{1-t_0-(k-2)/v}+3.5k C_*t_0^{k-2}<3.
\]
At most $m$ other incidences are lost to missing traces by uniqueness of $W$-extensions. Thus the number $B_*$ of good incidences is at least $(p-3/p)m$, or at least $pm$ in the last regime.

Let $\Delta_i$ be the maximum number of edges of $H$ through an $i$-set. Put
\[
 A_i=2\binom p{i-1}/w_i,\quad D_k'=0,\quad D_i'=A_i+(k-i)D_{i+1}'\quad (3\le i<k).
\]
Then $\Delta_i-1\le mD_i'$. Indeed, off a fixed $i$-set there are at most $mA_i$ heavy extensions. The remaining extensions intersect pairwise, so after choosing one there are at most $(k-i)(\Delta_{i+1}-1)$ others. This proves the recursion, including the case of no remaining extensions.

For each $a\in W$ the good edges at $a$ intersect pairwise off $a$ by the level-one rule. Fix one such edge if there is any. Assign each good incidence at $a$ to a bucket $(a,b)$ by choosing one common point $b$ with the fixed edge off $a$. There are at most $vp$ buckets. In each take the $(k-2)$-sets left after dropping $a,b$, separating heavy from light sets at level two. Light sets are pairwise intersecting.

We use this elementary estimate on either part of a bucket. For $j$ sets with $e$ **ordered** disjoint pairs,
\[
 j\le\Delta_3+(k-2)^2\Delta_4+\sqrt{2e}.
\]
For $j>0$ fix a set meeting all but at most $e/j$ sets. Assign those meeting it to one of its points that they contain. For each assigned point, at least $j-\Delta_3$ sets avoid it. Each avoiding set meets at most $(k-2)\Delta_4$ members of that group. Counting ordered disjoint pairs from assigned members gives
$e\ge(j-e/j)(j-\Delta_3)-j(k-2)^2\Delta_4$ when $j\ge\Delta_3$. Rearranging gives the estimate, since $j(j-\Delta_3-(k-2)^2\Delta_4)\le2e$.

For two disjoint heavy sets the graph of their common completing pairs in $H$ is a triangle or a star. Each trace has at most one $W$-extension, so in a star at most one leaf belongs to $W$. There are at most $u+2$ orientations of the star edges with first point in $W$ (the possibly unique $W$ leaf permits a reverse orientation). In a triangle at most one vertex belongs to $W$, since two such vertices would be neighbours of the third. Thus it contributes at most two orientations. Thus the sum of $e$ over all heavy parts is at most $(m A_2)^2(u+2)$. Light parts have $e=0$. Apply Cauchy–Schwarz across buckets, divide by $pm$, and use $1/m\le z=1/w_5$. For the first two regimes we obtain
\[
 1-3/p^2\le B_* /(pm)\le
 2v\big[D_3'+z+(k-2)^2(D_4'+z)\big]
 +\sqrt{(2v/p)A_2^2(2+t_0v)}. \tag{B}
\]

For $9\le k\le12$ use the sharper inequality before rearranging. Put $X=v(D_3'+z)$, $Y'=v(k-2)^2(D_4'+z)$. A light part has size at most $(m/v)\max(X,Y')$, since either all its sets share a point or they are covered by at most $(k-2)^2$ pairs by the two-step argument. Thus total heavy size $J_*$ is at least $Rpm$ with $R=1-\max(X,Y')$. Summing $2e\ge j(j-\Delta_3-(k-2)^2\Delta_4)$ over heavy parts and using Cauchy–Schwarz gives
\[
 4(mA_2)^2\ge J_*^2/(vp)-J_*(X+Y')m/v .
\]
But $R>0$ and $R(R-X-Y')>4vA_2^2/p$ in the checks, a contradiction.

**COMPUTED**. For $k<300$ the routine `local_large` checks every numerical condition above and the appropriate final contradiction at the first $v$ in each regime, apart from the explicit singleton tests throughout the short last regime. This suffices because $v/w_i$ is decreasing for $i\ge2$ (all factors in $w_i$ grow at least proportionally to $v$), and all other tests weaken with increasing $v$. In particular the check $m\ge w_5$ uses only the first four levels.

**PROVED**. For $k\ge300$ in both regimes we have $v\ge k^3$ and $\epsilon\le0.006$. Here $Y<0.03$, $t_0<0.0001$, so the three numerical tests on $\alpha,Y,t_0$ hold directly. The ratios $\binom p{i-1}/w_i$ have successive multiplier $(k-i)/(c+i)\le2k/v$ starting at one, giving the small-intersection exclusion through four. Also $A_2\le2.1k/v$, $D_i'\le 3(k/v)^{i-1}$ for $i=3,4$ by summing a geometric bound with first term $2(k/(v-2k))^{i-1}$ and ratio $k^2/(v-2k)$. Since $z\le 30/v^4$, the first term on the right of (B) is below $14/k$ and the square root is below $0.4$ by substitution. This contradiction proves the local result.

## Infinite tail of the spectral range — PROVED

Suppose $k\ge300$, $3k<n\le100k^7$. All estimates here are uniform. Put $t=n/k$. We have
\[
 S/D\le(2k+1)(27/16)^k,\quad G/D\ge3/4,\quad F_0\ge4^k/(2(2k+1)).
\]
The first ratio decreases, and at $3k$ is at most $\binom{3k}k/\binom{2k}k$. Use the binomial probability at $1/3$ and the largest term of the binomial sum. Also $D\ge F_0$. Therefore $R$ for a single $n$ is less than $1/2$, using
\[
 R\le \frac{(100k^7+k)2(2k+1)}{4^k}
 +\frac83(100k^6)^2(2k+1)^2(27/64)^k.
\]
Thus $q\le2P$, and $q/S\le 200k^6/F_0<0.001$. This settles $v\ge k^3$ by (B). In the remaining range $3<t\le k^2$, suppose $m\ge2$, so $q\ge c+1$.

For $t\le3.12$ the point-degree average forces $h>0.3k$ since $q>k$. Then
\[
 w_h\ge\binom{k+\lfloor0.3k\rfloor}k>
 \frac{2^k}{5(2k+1)} >
 4(2k+1)(27/16)^k(3/2)^{0.12k}\ge2P .
\]
For the first strict bound, $u=\lfloor0.3k\rfloor$ is a mode for $k+u$ trials of success probability $3/13$. Thus the numerator of the binomial lower bound before division by $k+u+1$ is $(13/10)^k(13/3)^u$, and $(13/10)^{10}(13/3)^3>2^{10}$. For the last comparison start with $\binom{3k}k$ and allow a factor $3/2$ per added point.

For $t\ge3.12$, $\lambda_i\le 2(1-1/1.12)^{-2}-1<174$, by bounding successive multipliers by $1/1.12$. The small-intersection test forces $h\ge\lceil k/2\rceil$. With $j=\lfloor(k-1)/2\rfloor$ we have $q\ge\binom{c+j}j$ and $\binom vj/\binom{c+j}j\le 3^j$ by comparing factors. Also $\binom kj\ge2^k/(2(k+1))>2\cdot3^j$. This proves the prerequisite for (H).

Write $d=k-h$ temporarily. Since $w_h\le2P$,
\[
 (2t)^d\ge\frac D{w_h}=\frac{\binom{c+k-1}d}{\binom{k-1}d}\ge\frac{F_0}{2R_*}.
\]
For $t\le10$, $R_*\le9(2k+1)(27/16)^k=:R_0$, so $F_0/(2R_0)>20^{k/4}$. Hence $d>k/4$. The left side of (H) is at least
\[
 \binom{k-1+\lfloor k/4\rfloor}{\lfloor k/4\rfloor}
 \ge \frac{(5/4)^{k-1}5^{k/4-1}}{2k}>2(k+1)R_0 .
\]
Here $\lfloor k/4\rfloor$ is a mode with success probability $1/5$ for $k-1+\lfloor k/4\rfloor$ trials.

For $10\le t\le k^2$, $R_*\le k^2(1+1/(t-2))^k$ by comparing the $k-1$ factors of $S/D$. Hence $F_0/(2R_*)>e^k$ (even $(11/4)^k$ works). Put $L=\log(2t)$. Then $d>k/L$. Take $s=\min(\lfloor k/L\rfloor,\lfloor(k-1)/3\rfloor)$. We have $s\ge0.99 k/L-1$ since $\log20>2.99$. The left side of (H) is at least $\binom{k-1+s}s\ge4^s$ by the product formula. This is sufficient, since
\[
 \frac Lk\log(2(k+1)R_*)\le
 \frac{\log(4k^3)\log(2k^2)}k+\frac{\log(2t)}{t-2}
 <0.8+0.375,\qquad
 \frac Lk s\log4\ge(0.99-0.041)1.38 .
\]
The first logarithmic term decreases for $k\ge300$ by differentiation, as does $\log(2k^2)/k$, and the second decreases for $t\ge10$. At 300 use $\log(4\cdot300^3)<19$, $\log(2\cdot300^2)<12.2$. The simple exponential comparisons throughout this section hold at 300 and improve thereafter. In detail, after moving all polynomials to the same side the growth ratios of the polynomial factors are bounded by $(301/300)^a$ for degree $a$ and nonnegative coefficients. For the two comparisons involving $R_0$ use degrees 2 and 3, for the $3.12$ comparison degree 2, for the central binomial and $(11/4)^k$ comparisons degrees 1 and 3, and in the initial estimates at most 14. This proves (H) throughout and finishes the infinite tail.

## Assembly, equality and the strict upper bound — PROVED

For $k=4,5$ start immediately after $2k$. For $k\ge6$ use [reviewed_text_base_range.md](reviewed_text_base_range.md) through $3k$, including its separate arithmetic check. Proceed by induction in $n$. For $k\le8$ the finite tests (C)–(G) with their refinements suffice through the endpoints in the table. For $9\le k<300$, put $v_0=530,680,820,1000$ for the first four uniformities and $v_0=k^3$ thereafter. The finite count inside unions covers $n\le v_0$. The spectral interval checks from $n=v_0+1$ through the table endpoint for $k<32$, or through $\lceil4k^7/5\rceil$ for $32\le k<300$, give the first or third regime of the large $v$ argument. For $k\ge300$ the preceding infinite-tail proof replaces these computations. For every $k\ge32$ the random matching proof covers $n\ge4k^7/5$ via the second regime. This gives $m\le1$ for a centre at size $M$ in each inductive step.

If $m=0$ the outside edges are disjoint. If $m=1$ there are $r+1$ of them, hence an intersecting pair. Every intersecting pair meets in one point and the unique missing trace $Y$ is one of the two differences. Only one outside edge can contain $Y$, since $k-1>1$. All other edges form a matching, and at most one meets the exceptional edge since each meeting must use its same point off $Y$. Thus the outside edges occupy $(r+1)k-1$ points, forcing $k\mid n$ and type 2.

Both types work. Through $x$ a repeated union would need intersecting outside edges, which only occur in the second type, with a required partner missing. Off $x$ a repeated union would require two disjoint edges on one side each meeting both edges of the other decomposition, impossible with at most one intersecting pair.

If $M+1$ edges were possible, each single deletion would give one of the two types. All their centres agree because two distinct almost-full stars together would require at least $S+B-2>M+1$ edges, using $B\ge n-2>r+3$. Deleting an edge through the common centre now implies that the original star was full. Its $r+1$ other edges must be disjoint, impossible. Larger families contain one of size $M+1$. This completes each step of the induction.

## Reproduction — COMPUTED

Use Python 3.10 or later in this directory, without external packages. Run the original `python3 verify643.py` as in the previous report. Run `python3 verify643b.py` for this proof. [verify643b.py](../scripts/astra/verify643b.py) implements single sizes, the union tests and interval splitting. [ranges643b.py](../scripts/astra/ranges643b.py) drives those checks, the shortcut (H), the spectral bridge, and the numerical part of the large $v$ argument. The scripts use integers and fractions (floats only for diagnostics on failure), with no optimisation oracle. Output is

~~~text
4 23
5 38
6 81
7 160
8 278
9 1403
10 3039
11 6532
12 13953
verified 4 through 299 middle blocks 3855
~~~

The last count is the total number of terminal intervals for $42\le k<300$ in the middle range. `tails643b.py` checks the analytic estimates over a wider range by exact arithmetic, including exponential comparisons by raising to integer powers, and elementary logarithm bounds by Taylor sums with geometric remainder. Run `python3 tails643b.py` to get

~~~text
large n 32..1500 and tail 300..1500 OK
~~~

`audit643b.py` independently enumerates individual outside sizes for $k=4,5$, rederives the spectral and local tests at single sizes with integer balancing, and builds the padding bounds by scanning possible capacities. It imports no code from the certificate. Run `python3 audit643b.py`. The second column counts the candidate sizes surviving that script's degree and spectral screening. All fail the local checks.

~~~text
4 1288
5 24247
~~~

The independent `pivot643b.py` tests the link deletion procedure for all labelled bipartite graphs on four rows and three points, with all compatibility relations on the rows, targeting every incompatible pair having any common neighbour. It adds 5,000 seeded tests on ten rows and nine points with optional targets of codegree one. It checks the retired pairs after each step and the total deletion bound. Run `python3 pivot643b.py` to get

~~~text
267144 tests, 15251 extra deletions
~~~

### Literature check — COMPUTED

I searched the problem number with Erdős, Füredi, disjoint pairs, distinct unions, exact results for all $n$, and Huang–Ma–Yang. I checked the [paper](https://arxiv.org/pdf/2609.37744), [Zhang abstract](https://arxiv.org/abs/2610.34038), [historical statement](https://mathweb.ucsd.edu/~erdosproblems/erdos/newproblems/CommonUnionAndIntersection.html), and [Pikhurko–Verstraëte](https://mathweb.ucsd.edu/~jverstra/generalizedc4.pdf), in addition to an earlier search log. The [live problem page](https://www.erdosproblems.com/643) was inaccessible to the web tool. I could not check its latest comments, the original 1984 text directly, or unindexed work.

### Independent search — COMPUTED

`search643b.py` found no admissible family of the target size with a point missing exactly two, three or four edges of its star for $4\le k\le8$, $2k+1\le n\le5k+1$. This check is independent of the proof.

The program orders the outside edges and keeps the cells of points of identical membership so far. The next edge is tried once for each list of occupancies of these cells, since permutations inside cells preserve the prefix. A repeated disjoint union outside the star prunes the branch. Every competing pair of complements inside a union through $x$ gives a graph edge between traces. Missing traces must cover this graph, tested by branching on either endpoint of one uncovered edge. A branch reaching $q=r+m$ would raise an exception. Run python3 search643b.py with Python 3.10 or newer. Output gives uniformity, parameter count and number of surviving prefixes including empty prefixes.

~~~text
4 39 9088
5 48 6388
6 57 6647
7 66 6906
8 75 7165
~~~
