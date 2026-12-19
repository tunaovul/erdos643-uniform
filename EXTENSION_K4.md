# From 10 down to 4, for every n

[EXTENSION.md](EXTENSION.md) proves the exact value and the extremal families for every $k\ge10$ and
every $n\ge2k+1$, and leaves gaps for $4\le k\le9$. This file closes all of them.

> **Theorem 3.** Let $k\ge4$ and $n\ge2k+1$. Every admissible family of $k$-element subsets of
> $[n]$ has at most
>
> $$\binom{n-1}{k-1}+\left\lfloor\frac{n-1}k\right\rfloor$$
>
> members, and equality holds exactly for the families of type 1 and type 2.

For $k=3$ the formula is false for some $n$ (see [PROOF.md](PROOF.md), Section 12), so $k\ge4$ is
the whole range in which a statement of this form can hold.

Status. The argument was found by GPT-6.3 Astra in two texts. The first, D, treats every $k\ge5$
and $k=4$ for $n\ge126$. The second, E, repeats D in repaired form as its Part I and adds a Part II
for the remaining case $k=4$, $24\le n\le125$. Both are kept as the referees read them, in
[referees/reviewed_text_D.md](referees/reviewed_text_D.md) and
[referees/reviewed_text_E.md](referees/reviewed_text_E.md). Four Claude Fable sessions refereed
them, none of which had written any part of the argument.

| Part | Range | Report | Verdict and the referee's confidence |
|---|---|---|---|
| text D, of which Part I is the repaired form | $5\le k\le9$ from the first $n$ after the earlier texts, $k=4$ from $n=126$ | [review_D.md](referees/review_D.md) | accept with minor repairs, 85% for every $k\ge5$, 80% for $k=4$, $n\ge126$ |
| Part II | $k=4$, $24\le n\le125$ | [review_E.md](referees/review_E.md) | accept with repairs, 70% after a 20-minute reading that left three steps unchecked |
| Part II, local bound and spectral step | the two unchecked steps | [review_E2.md](referees/review_E2.md) | correct (93% and 95%), Part II 85% |
| Part II, the polygon bounds (13) and (14) | the third unchecked step | [review_E3.md](referees/review_E3.md) | correct (96% and 95%), Part II 90% |

All the repairs and missing sentences asked for in the four reports are worked in here, and the
list of them is in [referees/README.md](referees/README.md). Part I of E was written to answer
review D. **This file is a rewrite by a Claude session.** A fresh read by another Claude session
([review_K4.md](referees/review_K4.md)) compared it with the reviewed text, re-derived every repaired
passage, found the mathematics unchanged and listed two wording fixes and seven cosmetic items, all
applied in this version. No human expert has checked it, and none of it
is formalized. The finite parts are certified by the programs in [scripts/k4/](scripts/k4/), in
exact rational arithmetic, see [Section 8](#8-the-programs).

| Section | Content |
|---|---|
| [1](#1-what-is-proved-and-what-it-rests-on) | what is proved, and what it rests on |
| [2](#2-low-degrees-a-weighted-count-of-common-columns) | low maximum degrees, by a weighted count of common columns |
| [3](#3-extension-counts-and-degrees-for-k-at-least-5) | extension counts and middle degrees for $k\ge5$ |
| [4](#4-intermediate-degrees-from-the-extensions-of-one-trace) | intermediate degrees from the extensions of one trace |
| [5](#5-finishing-near-a-star) | finishing near a star |
| [6](#6-assembly-and-parameters-of-part-i) | assembly and parameters of Part I |
| [7](#7-part-ii-rank-four-for-n-from-24-to-125) | Part II: $k=4$, $24\le n\le125$ |
| [8](#8-the-programs) | the programs and their output |
| [9](#9-remarks) | margins, dependences and sources |

## 1. What is proved, and what it rests on

| $k$ | $n$ | Where the proof is | Report |
|---|---|---|---|
| $\ge32$ | all $n\ge2k+1$ | [PROOF.md](PROOF.md) | B1, B2 |
| $10$ to $31$ | all $n\ge2k+1$ | [EXTENSION.md](EXTENSION.md), Section 3, and the earlier texts A and B for small $n$ | A, B1, B2, C |
| $5$ to $9$ | $2k+1$ to $55,128,289,641,1403$ | the earlier texts A, B and C, see [EXTENSION.md](EXTENSION.md), Section 6 | A, B1, B2, C |
| $5$ to $9$ | from $56,129,290,642,1404$ on | Part I here: Sections 2 to 6 | D |
| $4$ | $9$ to $23$ | the earlier text B | B1, B2 |
| $4$ | $24$ to $125$ | Part II here: Section 7, with the bound **coarse4** of Section 2.4 | E, E2, E3 |
| $4$ | from $126$ on | Part I here: Sections 2, 4, 5 and 6 | D |

The ranges join without holes. Every range of Part I starts at the first size that the earlier
texts do not cover, and Part II fills exactly the 102 sizes $24\le n\le125$ between B and Part I.

Here A, B and C are the earlier texts [referees/reviewed_text_base_range.md](referees/reviewed_text_base_range.md),
[referees/reviewed_text.md](referees/reviewed_text.md) and
[referees/reviewed_text_extension.md](referees/reviewed_text_extension.md). PROOF.md and
EXTENSION.md are rewrites of them, but they drop the parts that serve only $k\le31$, and some of
those parts are used here. So this file quotes B and C directly where it needs them. The inputs are:

- from B: the missing-trace rule, which is Lemma 2 of [PROOF.md](PROOF.md), and the incidence
  erasure for small intersections, which is Lemma 5 there. The count (A) of B, in its section on a
  common point of the dense triples. The strengthened spectral inequality (D) of B, in its section
  on locating a centre, which PROOF.md does not contain. The estimates of B in its section
  Additional finite tests. The assembly argument of B for the two equality types and for nothing
  larger, which is Lemmas 3 and 4 of PROOF.md.
- from C: the weighted count of extensions, which is Lemma 17 of [EXTENSION.md](EXTENSION.md), and
  the local argument near a star of C, which is restated with proof in Section 5.1 below.
- the formula itself at all smaller sizes, from A, B and C, as the induction hypothesis. Where it is
  used, and where it is not, is said in each section. Rank four from $n=45$ on uses no induction
  above $n=23$.

Throughout, *admissible*, *type 1*, *type 2*, *star*, *trace*, *present*, *missing*, *outside edge*
and *heavy* are as in [PROOF.md](PROOF.md). A *trace* is a $(k-1)$-set off the centre $x$, present
if it makes an edge with $x$, and outside edges are the edges that avoid $x$. Juxtaposition of sets
and points denotes union. By *switching* we mean Lemma 1 of PROOF.md: common completions of two
disjoint nonempty sets of equal size intersect pairwise, since disjoint common completions would
allow exchanging the two sets in a pair of disjoint edges. We write

$$p=k-1,\quad b=k-2,\quad v=n-1,\quad S=\binom vp,\quad r=\left\lfloor\frac vk\right\rfloor,\quad M=S+r .$$

Names in bold, such as **coarse4**, **weak4**, **match**, **sharp**, **cross**, **deg**, **near**,
**local**, **low**, **centered** and **flex**, are the routines of the programs that carry out the
test of the same name. The labels (2) to (14) are those of text E, so that the reports can be read
alongside. All other letters are local to the section that defines them, and several of them, such as $D$,
$J$, $K$ and $N$, do not have the meaning they have in PROOF.md.

---

**Part I: every $k\ge5$, and $k=4$ from $n=126$ on.**

**Guide.** A weighted second moment on all $(k-2)$-sets in place of sampled rows excludes low
maximum degrees (Section 2). For intermediate degrees we count edges avoiding one trace and group
good incidences once per point (Sections 3 and 4). Near a star, induction excludes heavy points
outright for $k\ge5$, and at $k=4$ the same incidence groups give a direct local argument
(Section 5). The parameter choices are in Section 6.

## 2. Low degrees: a weighted count of common columns

### 2.1 The weighted count

Here a *row* is any $b$-set. Write $R=\binom nb$, $s=R/n$, $P=\binom n2$. The column $C$ of a point pair is the family of $b$-sets completing it in the given admissible family. Write $d_C$ for its size divided by $s$ and $D_C$ for the number of **ordered** disjoint pairs in it divided by $s^2$. Give the columns weights $g_C\ge0$. For distinct points $y,z$ write $\mathcal I$ for their common completions by $p$-sets. This family is intersecting by switching. For $w$ off $y,z$ write $D_w(\mathcal I)$ for $D$ of the link of $w$ in this family.

Then with averages over point pairs,

$$
 (\mathbb E D_Cg_C)^2\le {n^2\over P}
 \left(\mathbb E D_Cg_C^2+2\mathbb E_{yz}\sum_{w}g_{wy}g_{wz}D_w(\mathcal I)\right).
$$

Indeed give each ordered disjoint row pair the sum of the weights of all its common columns. Apply Cauchy to the sum of those quantities, allowing $R^2$ ordered row pairs. The diagonal in the second moment gives the first term. Distinct common columns intersect by switching, hence have form $wy,wz$ in one of two orders. This gives the second term exactly.

### 2.2 An upper bound for the second moment

Let $u_C$ bound the largest normalized point degree in column $C$, and let $\lambda$ bound all normalized pair degrees there, both in units $s$. Take

$$
 g_C=1/\max\lbrace \sqrt{D_C},a,t u_C\rbrace ,\qquad a,t>0.
$$

Then $D_Cg_C^2\le1$. For each $yz$ the sum over $w$ in the second term is at most $Y$, defined by

$$
 Y=\max\left\lbrace 1,\ \min(3,6/t^2),\quad 1+2p^2\lambda/(ta),\quad
 \min(2+2(B/a)^2,4B/(ta)+4(B/a)^2),\quad
 (3p^2\lambda/a)^2,\quad
 \left({p^4 b(b-1)(b-2)\over a(n-1)(n-2)}\right)^2\right\rbrace , 
 \qquad B=b^2\lambda .
$$

Indeed a term at $w$ is at most one by inclusion of the link in both columns. A pair of members of $\mathcal I$ contributes only when its intersection is exactly $\lbrace w\rbrace $, hence at most once. For a family with a common point the first entry suffices. If the minimum cover size is at least four, branch four times on points of a member disjoint from the points chosen so far. This covers $\mathcal I$ by at most $p^4$ lists of members through a fixed four-set. Each list has size at most $\binom{n-4}{b-3}$, taken as zero when $b<3$. The square of the total in units $as$ gives the last bound or better. With minimum cover size three start with a minimum cover then branch twice, getting $3p^2$ triples. Each triple is used at most $\lambda s$ times by taking one of its points with $y$ as the column, proving the penultimate bound.

The empty family costs zero. Let $i,j$ be a two-point cover. After removing $i$ or $j$ from members using just that point of the cover, the two sides are cross-intersecting. If a side is empty then every member uses the other cover point. A one-member side has a common point since its remaining set has size $b>0$, and is included in the second or third case below.

* If neither side has a common point, each side has size at most $Bs$ by branching twice on the other side, using the triple bound. Away from $i,j$ only cross pairs count, giving $2(B/a)^2$. At $i,j$ allow one each or use the following refinement. Pairs internal to one side give at most $(B/a)^2$ per side, and each member from one side can be paired with members using both $i,j$, of which there are at most $u_{iy}s$ (equally $u_{jy}s$). One weight absorbs that factor $u$, giving at most $2B/(ta)$ for the two orders at each point.
* Otherwise suppose all members avoiding $i$ use $j,l$ for a fixed $l$. If some member misses $j,l$ there are at most $p\lambda s$ members avoiding $i$, by meeting it. Allow one at $i$. Any pair counted elsewhere uses one member avoiding $i$ and one containing $i$, since two avoiding $i$ share $j,l$. For each of at most $p$ record points $w$ on the former member, at most $u_{wy}s$ partners contain $i,w$. This gives the third bound. For comparison, in the corresponding case in text C ([EXTENSION.md](EXTENSION.md), Section 2.6), once $j,l$ have been considered separately, each member avoiding $i$ has at most $p-2\le b$ other possible record points, since the record point must lie in that member.
* In the remaining case every member uses at least two of $i,j,l$. Only these three points can contribute. At $i$ one member must use $j$ and the other $l$. For each of these two lists either column degree bound applies, giving at most $2/t^2$ including order. This proves the second bound.

For the sharp rank-four test (**weak4**) use $\lambda=1/s$, $t=2.45$. The third entry in $Y$ may be replaced by

$$
 \max(1+6\lambda/(ta),\ 2/t^2+16\lambda/(ta)).
$$

Indeed there are one or two members avoiding $i$, since each uses $j,l$ and must meet a triple containing $i$ but missing $j,l$. If there is just one member avoiding $i$, both rows counted at $i$ hit that unique member in distinct points, so the cost there is at most $6/t^2\le1$, and elsewhere at most $6\lambda/(ta)$ by the same partner count. For two, a row at $i$ must hit $j,l$ (at least one of them) or equal the pair of the other two points. Hence at $i$ the cost is at most $2/t^2+4\lambda/(ta)$ and elsewhere at most $12\lambda/(ta)$. We do not need this improvement in **coarse4**.

### 2.3 A lower bound for the first moment

Take $u\le u_C\le b$, with $\mathbb E u_C\le u+e'$. In a column write $d=d_C$ and $z_i$ for the actual normalized point degrees. Put $x=\sum z_i^2/d$ when $d>0$. The sum of $z_i$ on a random member has mean $x$. Expanding its second moment gives

$$
 x^2\le u_C x+\lambda(b^2 d-x),\qquad D_C\ge d^2-dx .
$$

The second inequality uses the union bound for intersections. For $D>0$ put

$$
 V=b^2\lambda/D,\qquad h=(D-u+\lambda)_+^2/(4D)-\lambda .
$$

Then $x\le u_C+h+Vd$. Indeed for $u_C-\lambda\le D$ use $\sqrt y\le(D^2+y)/(2D)$ on the quadratic discriminant. Otherwise $x\le u_C-\lambda+b^2\lambda d/D$ directly.

For $0\lt c\le\sqrt{1-V}$ this gives $D_C\ge c^2d^2-Hd$, $H=u_C+h$. Thus $D_C g_C\ge cd-L(u_C)$ where, writing $A=\max(a,t u_C)$,

$$
 L(u_C)=\frac{(Ac+H)^2}{4Ac^2}.
$$

Indeed $\sqrt{D_C}\ge cd-H/c$ by squaring when positive, and $D_C/A\ge cd-L$ by completing the square. We have $L\ge H/c$. We use this with $h+u>0$ and $h\le (tc-1)a/t$, $tc>1$. Then $L$ is increasing convex on $[u,b]$ by convexity of the quadratic divided by a positive affine function on each piece. At the switch $A=a=t u_C$ the derivative in $A$ is nonnegative since $Ac\ge H$. Hence a contradiction follows if

$$
 c I-L(u)-e'\frac{L(b)-L(u)}{b-u} >
 \sqrt{(n^2/P)(1+2Y)},\qquad I=k(n-b)(n-b-1)/(n(n-1)).
$$

Here $\mathbb E d_C=I|F|/S$ by counting $\binom k2$ splits of each edge, so $\mathbb E d_C\ge I$ at the target size. Omit the correction for $u=b$.

### 2.4 Keeping the diagonal, and the coarse bound for rank four

For $k=4,5$ replace $n^2/P$ by $2K$ with $K=n\binom{n-b}b/((n-1)R)\le1$, using the exact count of disjoint row pairs. For $0\lt J\le a$, completing a square gives

$$
 \mathbb E D_Cg_C(1-Jg_C/2)\le Z-JZ^2/(4K)+JY\le K/J+JY,\quad Z=\mathbb E D_Cg_C .
$$

In the first moment argument replace the loss by

$$
 \max\left\lbrace 
 \frac{H+\sqrt{H^2+4c^2 a^2}}{2c}-a+J/2,\quad
 \frac{H}{c}+\frac{(Bc-H)_+^2}{4Bc^2}
 \right\rbrace ,\qquad B=\frac{A^2}{A-J/2}.
$$

For $\sqrt{D_C}\ge A$ solve $c^2d^2-Hd\le D_C$ for $cd$, then use that $\sqrt{H^2+4c^2 y^2}/(2c)-y$ decreases for $y\ge a$. Otherwise the contribution is $D_C/B$. Maximize $`cd-(c^2d^2-Hd)_+/B`$ over $d\ge0$ to get the second loss. This bound is increasing convex in $u_C$ for $u+h>0$. Indeed $B$ is increasing convex in $A\ge J$. The second loss is convex in $(B,H)$ by convexity of a positive-part square divided by a positive variable (Cauchy), nondecreasing in both by differentiation. The first loss is linear plus a norm plus a constant. Thus the test with the diagonal kept is $cI$ minus the chord estimate for the loss strictly greater than $K/J+JY$. Use the chord on $[u,u_{\rm top}]$ with any upper bound $u_{\rm top}$ for $u_C$, clipping the mean at this bound. Round losses up at both endpoints.

For arbitrary admissible 4-graphs on $n\ge24$ points take $u_C=2,\lambda=2/v$, $a=3.6,t=2.45,J=0.9,D=2,K\le1$. This gives

$$
 |F|\le S(L(2)+JY+1/J)/(c I)
$$

with the new loss. Here $A=tu_C=4.9$ is constant. In the first loss **coarse4** uses $A$ in place of $a$ at both occurrences by the same decreasing-function argument on $y\ge A$. This is floored in **coarse4**. Below 24 use the formula, which B proves for $9\le n\le23$, together with the complementary-pair bound at 8, or all edges below 8. In particular $1.4\binom n3$ works at all sizes. Check the floor up to 49 and from 50 on freeze the inputs at 50, where even the unfloored ratio to $S$ is below 1.4. Indeed $\lambda=2/49$ remains an upper bound, so keep the same $c,h,L,Y$ and $K\le1$. The only changing factor $I=k(1-b/n)(1-b/(n-1))$ increases. Since $S\le\binom n3$ this proves the uniform estimate.

## 3. Extension counts and degrees for k at least 5

Use strong induction on $n$, starting at the first size that C does not cover (Section 6), at exactly $M$ edges. Put $d_i/S=p/v+e_i$ for full point degrees. Deletion leaves at most $\binom{v-1}p+\lfloor(v-1)/k\rfloor$ members. Thus $d_i\ge\binom{v-1}b=pS/v$ and $\sum e_i=1-p/v+kr/S\le1$ since $\binom{v-1}b\ge v$ here. Let $x$ have largest degree and $z=d_x/S$. For a $p$-set $T$ put $N=n-p$, $w$ its number of extensions, $\xi=w/N$. Among edges avoiding $T$ each trace has at most one extension from this list, by switching with $T$. Hence the intermediate inequality in the proof of Lemma 17 of [EXTENSION.md](EXTENSION.md), before the binomial coefficients are bounded by powers, gives

$$
 \sum_{i\in T}e_i\ge f(\xi)=1-\frac{p^2}{v}
 -\frac1S\left(\frac{\binom{N+1}k-\binom{N-w}k}{w+1}+\binom{N-w}p\right).
$$

That proof does not use the assumption $k\ge10^4$ of the section in which it stands. Here we used at most $\binom{N-w}p+r$ edges on the remaining points. The function $f$ is increasing concave with linear interpolation. Indeed the fraction in parentheses averages $\binom{N-i}p$ over $0\le i\le w$. Take $i$ distributed as $\mathrm{Bin}(w,t)$ mixed over uniform $t$, which gives this uniform law by integration by parts. For fixed $t$ the second difference of the expectation in $w$ is $t^2$ times the expectation of a nonnegative second difference.

Alternatively use **ff**, the concave lower bound

$$
 1-p^2/v-H+H\left(1-\frac1k\sum_{j=0}^{p}(1-\xi)^j
 -(1-\xi)^p-\frac p{2N}\right),\quad H=\binom Np/S .
$$

For the average bound the binomial ratio by $(1-i/N)^p$ and compare with the integral for $i=wt$, $0\le t\le1$, using $\lfloor(w+1)t\rfloor\ge wt-(1-t)$. The error term $p/(2N)$ follows by integrating the Lipschitz error $p(1-t)/N$. We need this bound only at actual $w/N$ and can use the continuous concave formula **ff** between these inputs.

**Persistence of positive tests.** Every use of **ff** to certify larger sizes has $v\ge2p^2$ (for $p=4,5,6,7,8$ the smallest $v$ at which **ff** is used to certify larger sizes is respectively $249,128,289,641,1403$). As $b=p-1$,

$$
 p(v-p+1)^2-bv^2=v(v-2pb)+pb^2>0.
$$

For real $v$ in this range write $H=\prod_{i=0}^{p-1}(1-b/(v-i))$. Each factor is positive increasing and at most one, so

$$
 0\lt H'\le pb/(v-p+1)^2\lt p^2/v^2.
$$

Consequently $1-p^2/v-H$ increases strictly to zero from below. At a fixed argument where **ff** is nonnegative, the parenthesis multiplying $H$ must be positive and increases as $N$ grows. Thus **ff** there increases, which suffices even if its values elsewhere are negative.

For either $f$ let $T_1=f(1)$ and $A(d)$ be the inverse at $d$, capped at 1. In **cap** round up to a multiple of $10^{-5}$ and in **exactcap** interpolate. The chord gives for $d\lt T_1$

$$
 \xi\le A(d)+(1-A(d))\frac{(\sum_{i\in T}e_i-d)_+}{T_1-d}.
 \qquad(2)
$$

Indeed for $\xi>A(d)$ interpolate from $(A(d),d)$ to $(1,T_1)$ as a lower bound for $f$. This works for an enlarged inverse in $[A(d),1]$ and any reduced end value still above $d$. Equivalently, cap the right side of (2) at 1. For fixed excess sum it is then nondecreasing in the inverse and nonincreasing in $T_1$. If the inverse bound is 1, use just $\xi\le1$. Averaging $\xi$ over $T$ containing a fixed set gives its edge density by adding a uniform last point.

Suppose $e_x\le e$. Every triple and every four-set has density at most $A(pe)$. In column $yz'$ put
$u_0=\binom{n-3}{k-3}/s,\ \lambda_0=\binom{n-4}{k-4}/s$.
These may be enlarged to $b,b(b-1)/v$. In the uniform version take $u=u_{\rm top}=u_0 A(pe)$, $\lambda=\lambda_0 A(pe)$. Otherwise apply (2) with $d=e$ to a triple through the column. The third point costs at most $e$, the remaining $p-3$ points cost at most $(p-3)/(n-3)$ on average. Thus take

$$
 u=\min\left(u_{\rm top},u_0\left[A(e)+\frac{1-A(e)}{T_1-e}\frac{p-3}{n-3}\right]\right),\quad
 e'=\frac{2u_0(1-A(e))}{n(T_1-e)} .
$$

The additional term in the column is at most $u_0(1-A(e))(e_y+e_{z'})/(T_1-e)$. **match** for $`6`$–$`9`$ drops $1-A(e)$ in the numerators in this version and takes $u_{\rm top}=b,\lambda=b(b-1)/v$. **sharp** uses the displayed values with the uniform caps, or for the tail just $u_{\rm top}=b,\lambda=b(b-1)/v$. For each column one can use the stated upper bound truncated at $u_{\rm top}$, so the column mean is at most $u+e'$ even if the baseline itself was truncated.

### 3.1 Why one evaluation per row works

For **match** throughout a row, and **sharp** on the infinite rank-five row, let the subscript $\ast$ indicate the first size. Use the constants calculated there throughout the row.

1. For $d=e$ or $pe$ as used, **cap** either returns 1 (always safe), or a grid value $`A_{\ast}`$ with $`\mathrm{ff}_{\ast}(A_{\ast})\ge d>0`$. By persistence this is still an upper bound on the inverse at every larger size. Likewise $`T_{1,\ast}=\mathrm{ff}_{\ast}(1)`$ remains a lower bound whenever used, with $T_{1,\ast}>e$. Thus (2) holds with the whole chord fixed. This argument makes no monotonicity assumption about the exact interpolated inverse in **exactcap**, used only at individual sizes.
2. Use $u_0\le b$ and $`\lambda_0\le b(b-1)/v_{\ast}`$ at each size. In uniform rows multiply both by the frozen inverse at $pe$ to bound the two degrees and take $e'=0$. In other rows the baseline in the column estimate is bounded by the frozen expression since $(p-3)/(n-3)$ decreases. The coefficient of the two excesses can be kept fixed, and their mean is at most $`2/n\le2/n_{\ast}`$. Taking the minimum with the same frozen cap proves that $`u_{\ast},e'_{\ast},u_{{\rm top},\ast},\lambda_{\ast}`$ work together. We choose column **bounds** above the frozen baseline even if actual degrees are smaller.
3. Now keep $D,a,t$ and any $J$ fixed. The same $V,h,c$, chord of the loss and checks on derivatives apply verbatim. All entries of $Y$ are bounded by their starting values, including the decreasing four-set term. On the left $I$ increases. The right side for **match** decreases since $n^2/P=2n/(n-1)$ decreases. In the diagonal test use $K\le1$ throughout the tail, so the right side can stay fixed. This proves persistence without differentiating an optimized loss or comparing rounded outputs.

### 3.2 Middle degrees

In **deg** exclude $`e_x`$ between $`e`$ and a target upper endpoint. On a subinterval with right endpoint $`r_0`$ put $`j=(p-1)(1-y)/(v(T_1-r_0))`$ for $`y=e_x`$. By (2) the full density $`z`$ at $`x`$ is at most $`A(y)+(1-A(y))j`$. Test $`j\lt y`$ and $`f((y-j)/(1-j))>y`$, a contradiction since $`z\ge y`$. The argument of $`f`$ is increasing concave in $`y`$ (write it as $`1-(1-y)/(1-j)`$), so endpoints suffice. More explicitly, $`1-j`$ is positive throughout by the endpoint checks, and $`(1-y)/(1-j)`$ is convex by differentiation. Composing with increasing concave **ff** and subtracting $`y`$ preserves concavity. For larger $`n`$ keep the whole upper bound for $`j`$ from the row start, since $`v`$ grows and $`T_1`$ can only improve. Both endpoint tests persist by positivity at the fixed arguments. This proves the infinite-row use of **deg**.

For early sizes **cross** uses the strengthened inequality (D) of [B](referees/reviewed_text.md), in its section on locating a centre, with weaker baseline $L=\binom{v-1}{k-2}$, $T=kM-nL$. Test $z\in[l,r_0]$. If $n(r_0 S-L)\lt T$ this is impossible by the mean. Otherwise, putting $q_0=M-r_0 S,\rho=p/(v-k)$, B gives

$$
 l-\frac{\binom vk}{q_0\binom{2k-1}k}
 -\frac{(1-\rho)(T-lS+L)(n(r_0 S-L)-T)}
 {4v\binom{v-2}p q_0}
 \le \rho\sqrt{\rho r_0}.
$$

Indeed for a feasible degree the off-centre excesses over $L$ are nonnegative, sum to $T-zS+L$, and are at most $zS-L$. Their centred sum of squares is therefore at most $(T-zS+L)(n(zS-L)-T)/v$. Bound its two nonnegative factors separately and use $q\ge q_0>0$. In (D) of B, bound $(1-q/\binom vk)(1-r/q)z$ by $r_0$. This uses B's pointwise estimate on $v\ge2k-1$, independently of the sizes that B certified by it. The code discards intervals on strict failure and bisects as needed. Binary searches proposing endpoints are followed by checks of the intervals actually used.

## 4. Intermediate degrees from the extensions of one trace

This is the other argument for intermediate degrees. It also replaces the inductive degree baseline in rank four. Here $x$ can be **any** point. As in B let $H$ be the $q$ outside edges, $\mathcal M$ the $m$ missing star traces, $z=d_x/S$, so $m=(1-z)S$, $q=m+r$.

Take a $b$-set $B$ off $x$. Work on the $N=n-p$ points off $xB$. Let $W$ be the $w$ extensions of $xB$ and $U$ the $u=N-w$ remaining points. In $H_0$, the outside edges missing $B$, each trace has at most one $W$-extension by switching. Let $H_B$ count the outside edges hitting $B$ and $m_B$ the missing traces hitting $B$.

**Incidences.** Those at $U$ in $H_0$ number at most

$$
 C_U=\sum_{i=1}^p\frac i{k-i}\binom ui\binom w{p-i}+kF_u ,
 \qquad(3)
$$

where $F_u$ bounds the size of an admissible family in $u$ points. This is the count (A) of [B](referees/reviewed_text.md), in its section on a common point of the dense triples, charging to the traces obtained by deleting points of $W$. By the same argument any three points have degree in $H_0$ at most

$$
 D_3=\binom u{k-3}+
 \sum_{i=1}^{k-3}\frac1i\binom u{k-3-i}\binom w{i-1}.
$$

Here charge only extensions off the fixed triple. Of the incidences at $W$, at most $m-m_B$ leave a missing trace on deletion. Call the others good.

**Bounding the good incidences.** At any point $a\in W$ the good link is intersecting, being contained in the common completions of $a,x$. If it lacks a common point its size is at most $p^2 D_3$ by branching twice. Otherwise fix one common point $j$ for the whole link and take the $b$-sets remaining after removing $j$ as one group, allowing empty groups. For a group of size $l$ with $e$ ordered disjoint pairs, $e\ge l(l-bD_3)$, so $l\le bD_3+\sqrt e$.

For fixed disjoint remainders $R_1,R_2$ the common completing pairs in $H_0$ form a star or triangle. At most **two** oriented pairs $(a,j)$ can occur among the groups. In a star at most one leaf belongs to $W$ by uniqueness, and if the centre belongs to $W$ its group has only one chosen $j$. In a triangle at most one vertex is in $W$ by uniqueness. For example two leaves in $W$ would extend the same trace consisting of $R_1$ and the centre. In a triangle two vertices in $W$ would both extend $R_1$ together with the third vertex.

Put $R'=\binom Nb$. The sum of the $e$ is at most $2Q$ with $Q=R'\binom{N-b}b$. Here is a refinement if $z\ge l_0$. At least $`H_{\ast}=(\binom Np-(1-l_0)S)_+`$ present star traces are entirely on these $N$ points. For each $b$-set $R_i$ take its list of extensions to such traces. For any counted disjoint remainders their two lists have at most two common elements. Indeed any common element $y$ gives the common completing pair $xy$ in the original family, which must meet the outside completing pair. Over all ordered pairs of $b$-sets, even overlapping or identical ones, the sum of list intersection sizes is at least $`p^2 H_{\ast}^2/N`$ by Cauchy on the counts for each element. Writing $Q_c$ for the number of **distinct** counted ordered row pairs, we have $Q_c\le Q\le (R')^2$. Their contribution to the list sum is at most $2Q_c\le 2Q\le 2(R')^2$, independently of the two possible orientations used in bounding $\sum e$. The remaining $(R')^2-Q_c$ pairs contribute at most $N$ each. Thus we may decrease $Q$ to at most

$$
 (R')^2-\frac{p^2 H_{\ast}^2/N-2(R')^2}{N}.
$$

Cauchy on the groups now bounds all good incidences by

$$
 G=\max_{0\le t\le1} A(1-t)+D t+\sqrt{Tt},\qquad
 A=wp^2 D_3,\quad D=wbD_3,\quad T=2wQ ,
 \qquad(4)
$$

where $t$ is the fraction of points using groups. Use $A+T/(4(A-D))$ if $A>D$ and $T<4(A-D)^2$, otherwise $D+\sqrt T$. Summing the three incidence costs proves

$$
 p(1-z)-h\le (kH_B-m_B)/S,\qquad h=(C_U+G-kr)/S .
 \qquad(5)
$$

**Two refinements in rank four.** In (4) use $A=7wD_3$. Indeed if two triples of the intersecting link intersect just at $i$, at most $3D_3$ triples contain $i$ by meeting a fixed triple avoiding $i$, and at most $4D_3$ avoid it by meeting both disjoint pairs. If all intersections have size at least two, cover by the three pairs of a fixed triple. Also use $D=wD_3$, increasing $T$ by $(wD_3)^2$. This follows from $l\le D_3+\sqrt{D_3^2+e}$ and Cauchy over the groups, using $t^2\le t$. Apply these changes to (4) both for single sizes and in the tail, using the bound on $wD_3/S$ for the added term after normalization.

**Uniform tail estimates.** Use $F_u\le B_0\binom up$ with $B_0=1$ by induction at $k=5$ (or counting all edges below $2k$) and $1.4$ without induction at $k=4$. For $w/N\le X$, $u/N\le y$, use

$$
 \frac{C_U}S\le\sum_{i=1}^p y^i+k B_0 y^p,\quad
 \frac{wD_3}S\le\frac{Xv p b}{(v-p+1)(v-p+2)}
 \left(y^{k-3}+\frac{k-3}{v-k+3}\right),\quad
 \frac{2wQ}{S^2}\le\frac{2Xv p^2}{(v-p+1)^2}.
$$

For (3) compare the convex payoff $i/(k-i)$ to a binomial with $p$ trials. As in C, assign weights 0 and 1 to the population and sample distinct positions followed by independent trials with those weights. Equalizing two weights preserves the expectation if one is sampled (averaging which one), and increases it weakly if both are sampled by the second difference. Iterating on the largest and smallest gives the independent comparison by decreasing squared deviations. The binomial expectation is $\sum_{i=1}^p y^i$ by expansion. For the triple degree bound sum the charged terms without $1/i$, getting $\binom N{k-4}$ by Vandermonde. In rank four the second term in parentheses can be $1/v$ since $D_3=u+1$. These upper bounds decrease with $v$. Drop the saving $kr$ in $h$. In the grid of 500 intervals for $w/N$ always use the upper endpoint $X$ and take $y$ to be one minus the lower endpoint.

### 4.1 How (5) is tested at k = 5

Under induction let $E_B=\sum_{i\in B} e_i$ and $I_B$ be the sum over $B$ of missing degrees divided by $S$. Then $H_B/S\le E_B+I_B$ by point degrees. Also $m_B/S\ge I_B-\eta$ with $\eta=\binom b2 p(p-1)/(v(v-1))$ by subtracting pair overlaps. Thus for $z\in[l,r_0]$, $Y=p(1-r_0)-h-\eta$ satisfies $Y\le k E_B+pI_B$ and $pI_B\le D_0=p^2 b/v$. For any $0\le t\le1$,

$$
 L_B=\max(0,tY,Y-(1-t)D_0)\le k E_B+tpI_B,\qquad
 \mathbb E L_B\le E=\frac{kb}v(1-l+v/S)+tD_0(1-l).
$$

Here $B$ is uniform off $x$, and $\sum_{i\ne x}e_i=k(1+r/S)-z-p=1-z+kr/S$.

Each present trace supplies $p$ choices of $B$ and an extension, hence $\sum_B w=pzS=zN\binom vb$. Also $\mathbb E I_B=bp(1-z)/v$ and $\mathbb E E_B=b(1-z+kr/S)/v$ by summing incidences. These prove both mean bounds. It now suffices to find $L>0$ such that for every possible $w$,

$$
 w/N \lt  l+L(L_B-E).
 \qquad(6)
$$

Averaging this strict inequality would give $z\lt  l+L(\mathbb E L_B-E)\le l$, impossible. In the tail replace the left side by $X$ throughout each bin and $h$ by its upper bound. The resulting $L_B$ can only decrease. **Wcheck** writes $a_1=w/N-l$ (or $X-l$), $b_1=L_B-E$ and solves $a_1\lt L b_1$. Positive $b_1$ gives a strict lower bound $a_1/b_1$ on $L$, negative $b_1$ a strict upper bound, zero requires $a_1<0$. Keep the largest lower bound including 0 and smallest upper bound including a trial cap (1000 here, 10 in **high4**). Accept only if the lower bound is strictly smaller. **bridge** tries several $t$ and bisects degree intervals when necessary. In the tail freeze $h,\eta,D_0,E$ at the cutoff using their upper bounds. In particular increasing $D_0$ in the last term of $L_B$ is safe because $1-t\ge0$. All dependence on $v$ in these bounds is then through decreasing quantities $1/v,v/S$, the pair overlap and the displayed uniform tail bounds.

### 4.2 How (5) is tested at k = 4

Here we need no induction. For $z\in[l,r_0]$ use $L_B=\max(0,3(1-r_0)-h)$, bounded by $4H_B/S$ by (5). Thus $E=(32/v)(1-l+v/(4S))$ works by counting hits on a uniform pair $B$. Indeed $\mathbb E H_B\le8q/v$ by the union bound and $r\le v/4$. **high4** tests (6) with these same strict signs. In particular $w/N\ge l$ and $L_B-E\le0$ means immediate failure of that interval test. In the decreasing scan let $M_0$ be the current upper bound for $L$, at most the trial cap 10. If $w/N\lt l-M_0 E$, the remaining left sides are at most this $w/N$, whereas $l+L(L_B-E)\ge l-M_0 E$ for every $0\lt L\lt M_0$. So they impose no further restriction. The tail uses the same argument with $X$ and freezes $h,E$ at upper bounds as above.

For small degrees we instead use (5) to bound the maximum point degree in each column directly. Every triple $iB$ with column $B$ has normalized degree $u_0 w/N$, $u_0=N/s$, using point $i$ as centre. If all degrees are at most $r_0 S$, choose any $L>0$ and put

$$
 u=u_0\max_w\big[w/N-L(3(1-r_0)-h)_+\big].
$$

Apply (5) afresh for **each** $i$ as centre, with its own outside family. Only $|F|=M$ and the upper degree hypothesis are needed. The positive part is at most $4H_B/S\le4\sum_{j\in B}d_j/S$, independently of $i$. Thus every column admits a bound $u_C$ between $u$ and $u+4u_0 L\sum_{j\in B}d_j/S$. Thus take $e'=32u_0 L(1+v/(4S))/n$, $u_{\rm top}=u_0$. In the tail use $u_0=2$ and the grid upper bounds. This use of the maximum needs only upper bounds for $w/N$ and $h$ in each bin, even if that combination is unattainable.

For a refinement when the maximum degree at $x$ satisfies $l\le z\le r_0$, count only outside degrees $d'_j$ in the additional term (put $d'_x=0$). Use the same maximum for triples with $i=x$, with the improvement to $Q$ at $l$. For $i\ne x$ use

$$
 r_1=\min(r_0,1+v/(4S)+3/v-l),
$$

since the overlap of two full stars has size $3S/v$. For $B$ avoiding $x$, the cost of changing two full degrees to outside degrees is at most $24/v$ after the factor four. Hence enlarge $u$ by taking the maximum also with

$$
 u_0\max_w\big[w/N-L(3(1-r_1)-h-24/v)_+\big].
$$

Take $e'=32u_0 L(1-l+v/(4S))/n$ by summing outside degrees, **plus the allowance for columns containing $x$** as specified below.

The allowance is $(2/n)(u_0-u)$, charging the full cap on those columns. Indeed averaging the sum of two outside degrees over all pairs gives $8q/n$ before dividing by $S$, so discarding the pairs containing $x$ from that sum is safe. In either test truncate the column bounds at $u_0$. **weak4** checks $0\lt u\lt u_0$ and $u+h>0$ for the moment loss, where this last $h$ is the first-moment parameter. In the tail keep the grid, $u_0=2$, $u$, $e'$ and $`\lambda=2/v_{\ast}`$ from its first size. Since $(1+v/(4S))/n$ decreases, the mean bound persists. This gives the same fixed loss and $Y$ argument as for **sharp**.

## 5. Finishing near a star

Use the missing-trace rule, [PROOF.md](PROOF.md), Lemma 2. Two outside edges meeting in $i>0$ force at least $w_i=\binom{n-2k+i-1}{i-1}$ missing traces, and one difference contained in at least $w_i/2$ missing traces (a heavy difference). In particular, off the heavy singletons each trace has at most one extension in $H$. Let $\delta=m/S$. Suppose $m\ge2$.

**With induction.** At size $M$, with the upper bound at smaller sizes, each off-centre point has outside degree at least its missing-trace degree by deletion. Indeed its full degree is at least $\binom{v-1}b$, the degree it would have in the full star. If $u$ off-centre points are heavy singletons as in Lemma 2 of PROOF.md, they have total outside degree at least $uw_p/2$. By the count (A) of B it is at most

$$
 {u S\over v-u-k+2}+k\left(\binom up+\lfloor u/k\rfloor\right)
$$

when the denominator is positive, by applying induction within the heavy points (for $u<2k$ count all possible edges). Thus in a range where these bounds conflict for all positive $u$ allowed by the missing traces, the maximum outside intersection is at most $k-2$.

Here $u$ counts heavy singletons. Each has missing degree at least $\alpha\binom{v-1}b$, $\alpha=w_p/(2\binom{v-1}b)$. If $u/v\ge t$, independently mark each heavy point with probability $tv/u$. For a random trace let $J$ count marks. The expectation of $J$ restricted to present traces (zero elsewhere) is at most $(1-\alpha)pt$. The concave version of the equalization argument for (3) gives

$$
 \delta\ge G(t)=
 \frac{\mathbb E\min(\mathrm{Bin}(p,t),j)-(1-\alpha)pt}{j}
$$

for integral $j>0$. Thus if $G(t)>\delta$ then $u/v\lt t$. If also

$$
 \alpha p >1/(1-t-b/v)+kt^b+v/S
$$

then $u=0$, by dividing the initial heavy-point inequality by $uS/v$.

In **localfinite** test each $u$ in increasing order by the exact (3) on $v$ points for the heavy incidences, using $F_u=\binom{u-1}p+\lfloor(u-1)/k\rfloor$ for $u\ge 2k$ and $F_u=\binom uk$ otherwise. If $u$ is at least the first positive size passing this test, take just that many heavy points. They need total missing degree at least $uw_p/2$. Fill traces in decreasing order of hits on them, allowing a fractional last trace, to obtain a lower bound on $m$ and hence the returned upper bound on $z$ in this case. At an endpoint we use (6) or **cross** including equality.

### 5.1 The near-star lemma of C, with no upper limit on n

For $k=5,\dots,8$ the local argument of C ([EXTENSION.md](EXTENSION.md), Sections 3 and 4) was used only up to $n=55,128,289,641$, because it relied on the pointwise test of B to exclude an intersection of $k-1$ points among the outside edges. Only that exclusion depended on $n$. Here the argument is stated with that exclusion as a hypothesis and proved in full, and Section 5 supplies the exclusion by its own heavy-point test.

Let $k\ge5$, $n\ge2k+1$, $|F|=M$, and take any centre $x$. Suppose no two outside edges meet in $k-1$ points. Put $c=n-2k$ and $w_i=\binom{c+i-1}{i-1}$. With the following numerical hypotheses, $m\le1$.

* For each $2\le h\lt k/2$ require

$$
 (k-\Lambda_h)w_h>p,\qquad
 \Lambda_h=1+\sum_{i=2}^h 2i\binom p{i-1}/w_i .
$$

* For each $k/2\le h\le k-2$ put

$$
 D_h=\frac{2\lfloor p/(k-h)\rfloor}{w_h},\quad
 D_i=\frac{2P_i}{w_i}+(k-i)D_{i+1}\quad (i=h-1,\ldots,3),
 \qquad P_i=\left\lfloor{\binom pj\over\binom{i-1}j}\right\rfloor,\quad
 j=\max(0,i+h-k).
$$

Here $j$ depends on $i$. For $(k,h)=(5,3)$ one may instead take $D_3=2/(w_3-\lfloor(v-3)/2\rfloor+1)$ when the denominator is positive. Set $X=vD_3$ for $h=3$ and $X=v(D_3+1/w_h)$ otherwise. Require

$$
 pX+\frac{\sqrt{8v}}{c+1}<1. \qquad(7)
$$

**Proof.** Suppose $m\ge2$. Then $q=m+r>r$ so some two outside edges meet. Let $h$ be their maximum intersection. For two meeting in $i$ points, pad each difference by the same $i-1$ points outside both edges and $x$. The two resulting traces cannot both be present by switching. These $w_i$ pairs are disjoint as pairs of traces, so $m\ge w_i$ and the missing degrees of the differences sum to at least $w_i$. Call a $(k-i)$-set heavy if its missing degree is at least $w_i/2$ and light otherwise. There are at most $2m\binom p{i-1}/w_i$ heavy sets at level $i$ by counting them in missing traces. At level 1 there are exactly $m$.

If $h\lt k/2$ each heavy set at levels $i\le h$ is in at most one outside edge, since $k-i>h$. Erase the incidences of that edge with the $i$ points outside the heavy set. Each meeting loses all its shared incidences on at least one side, leaving at most $v$ incidences in total. Hence $kq\le v+\Lambda_h m$ (put $\Lambda_1=1$). Now $(k-\Lambda_h)m\le v-kr\le p$ contradicts either $m\ge2$ for $h=1$ or the first hypothesis and $m\ge w_h$.

Let $k/2\le h\le k-2$ and $\Delta_i$ denote maximum degree of an $i$-set in the outside edges. Through a fixed $h$-set the $d$ remainders are disjoint. If $d\ge2$, summing the pair inequalities shows their missing degrees sum to at least $dw_h/2$. Each missing trace contains at most $\lfloor p/(k-h)\rfloor$ of them. Thus $\Delta_h\le mD_h$, valid also for $d\le1$ since $m\ge w_h$. For $(5,3)$ two such pairs fit into just one trace, so $m\ge dw_3/2-\binom d2$ by inclusion-exclusion. Using $d\le\lfloor(v-3)/2\rfloor$ proves the optional bound, again valid for $d\le1$.

Through an $i$-set, $3\le i\lt h$, remainders meet pairwise in at most $h-i$ points. Among those within a fixed missing trace, their complements in the trace have size $i-1$ and intersections at most $i+h-k-1$. Their $j$-subsets are therefore disjoint as lists, proving the bound $P_i$ (for $j=0$ at most one remainder fits). There are at most $2mP_i/w_i$ heavy remainders. The light ones intersect pairwise by the difference rule. Fixing one if any, the others each meet it, so there are at most $1+(k-i)(\Delta_{i+1}-1)$ light ones. Thus

$$
 \Delta_i-1\le 2mP_i/w_i+(k-i)(\Delta_{i+1}-1).
$$

Induction downwards and $1\le m/w_h$ give $\Delta_3\le mX/v$, using $\Delta_h$ directly if $h=3$.

Every trace extends at most once in the outside family since $h\le k-2$. At least $kq-m\ge pm$ incidences are good, meaning that deleting their point leaves a present trace. At each point $a$, the good link is intersecting by switching with $x$. If it has no common point, fix a member and for each of its points a member avoiding that point. Every link member contains one of the resulting at most $p^2$ pairs, hence there are at most $p^2\Delta_3$ members. Otherwise take one common point and remove it, leaving a group of $b$-sets. Include empty links as empty groups. Write $\theta v$ for the number of groups.

In each group the light remainders at level 2 intersect, so number at most $b\Delta_3$ by fixing one. For $d$ heavy remainders and $e$ ordered disjoint pairs of these, $e\ge d(d-b\Delta_3)$ by counting the pairs that intersect, including identical ones. Hence $d\le b\Delta_3+\sqrt e$. Two disjoint remainders have at most one common completing pair in the outside family. Such pairs intersect by switching, and two sharing a point would extend one trace twice. Each completing pair gives at most two orientations. There are at most $2pm/w_2$ distinct heavy remainders overall, so $\sum e\le2(2pm/w_2)^2$. Apply Cauchy to the square roots and divide the good count by $pm$. This gives the inequality of C

$$
 1\le (1-\theta)pX+\theta\thinspace 2bX/p+\sqrt{8v\theta}/(c+1). \qquad(L)
$$

As $2b\le p^2$, this contradicts (7). The lemma needs no induction, spectral hypothesis or upper cutoff on $n$.

**Application and freezing for near.** The preceding heavy-singleton tests supply exactly the exclusion of intersections of size $k-1$. In **finite5** use the optional $D_3$, and for $h=2$ the code checks $3(c+1)-16>4$, stronger than the required $4(c+1)-16>4$. In **near** use the ordinary $D_h$ for every rank. At fixed $t,j$, $\alpha=\frac12\prod_{i=0}^{b-1}(1-k/(v-1-i))$ increases, so the marking lower bound and the left side $\alpha p$ improve. The right side $1/(1-t-b/v)+kt^b+v/S$ decreases with denominator positive from the row start. For $i\ge2$, $v/w_i$ decreases since $w_i=(c+1)\cdots(c+i-1)/(i-1)!$ and $v/(c+1)$ decreases. Thus $\Lambda_h$ decreases, $w_h$ increases, and $X$ is a nonnegative fixed linear combination of decreasing $v/w_i$. Finally $\sqrt{8v}/(c+1)$ decreases as well. These facts justify the single evaluation of **near** in each row.

### 5.2 Rank four without induction

Take $v\ge125$. First suppose the maximum outside intersection is 3. Then $m\ge w_3=\binom{v-5}2$. If $G(t)>\delta$ with $j=2$ then $u/v\lt t$ as before, since no induction was needed for this test. By concavity of $G$ and $G(0)=0$,

$$
 u/v\le s_0\delta,\qquad s_0=t/G(t),\quad
 G(t)=(3\alpha t-t^3)/2.
$$

Put $W$ equal to the other points off $x$. By (3) on $v$ points and the binomial comparison, incidences at heavy points divided by $m$ cost at most $s_0(1/(1-t)+5.6t^2)$. At $W$ at most $m$ incidences are lost to missing traces, leaving good incidences as in (4).

The triple degree is at most $u+1$. In a group split the remainders into heavy and light pairs. Light pairs intersect by the missing-trace rule and form a star or triangle, so number at most $\max(u+1,3)$. Indeed two disjoint remainders would have to include a heavy one. An intersecting graph with a common vertex has size at most the triple degree, and otherwise it is a triangle. For the heavy part use the original group estimate with $e$ counting only disjoint heavy pairs. There are at most $6m/(v-6)$ heavy pairs by summing missing degrees. The two-orientation argument again applies, so the good count divided by $m$ is bounded by (4) with

$$
 X=v(vs_0/S+1/w_3),\quad A=7X,\quad D=2X,\quad T=72v/(v-6)^2+X^2.
$$

Indeed $Xm/v\ge\max(u+1,3)$, since $v s_0 w_3/S\ge2$ (the ratio $v w_3/S$ increases). Use the two rank-four refinements on the noncentral links and the heavy part of the groups, adding $X$ in the linear coefficient for the light part. The test is that this bound plus the cost at heavy points is less than 3, contradicting $4q=4(m+r)$. To use **near4** throughout a row keep $G$ with $\alpha$ evaluated at the first size as a lower bound in the marking argument. This keeps $s_0$ fixed. Then $v^2/S$ and $v/w_3$ decrease while $v w_3/S=3(v-5)(v-6)/((v-1)(v-2))$ increases. Also $v/(v-6)^2$ decreases. Thus $A,D,T$ have upper bounds at the first size, which only increases the maximum in (4). The small and large $m$ estimates below persist since $1/(v-6)$ and $v/(v-6)$ decrease.

Finally suppose $h\le2$. For $h\le1$ the incidence erasure of B ([PROOF.md](PROOF.md), Lemma 5 with $i=1$) gives $m\le1$. Otherwise $m\ge v-6$, all traces extend at most once in $H$, and the triple degree is at most one. If $m\ge4v$ the preceding good bound applies with all points in $W$ and $X=1/4$, giving less than 3. Here take $A=7/4,D=1,T=72v/(v-6)^2$, using the simpler estimates of twice the triple degree each for the light part and the linear term of the heavy part. If $m\le4v$, let $a$ count heavy pairs. Any pair lies in at most $1+a$ outside edges because their remainders are disjoint, hence all but at most one are heavy. Erase incidences as in B for every heavy difference, allowing its full multiplicity. Each point retains at most one incidence, so

$$
 4q\le v+m+2a(1+a),\quad
 3\le 3/(v-6)+\frac{12}{v-6}(1+24v/(v-6)),
$$

impossible.

This proves $m\le1$. In each range use the assembly argument of B, which is Lemmas 3 and 4 of [PROOF.md](PROOF.md), for the two equality types and for nonextension to $M+1$. The latter needs only the classification at the current size and so also works without induction.

## 6. Assembly and parameters of Part I

For $k\ge10$ the theorem is Theorem 2 of [EXTENSION.md](EXTENSION.md). For $5\le k\le9$ start at the first size that C does not cover, which is $n=56,129,290,642,1404$ for $k=5,\dots,9$, and proceed in increasing order. At size $M$ the low-degree test is a strict contradiction. The middle test excludes the interval from that test up to the near-star threshold. The local argument and Lemmas 3 and 4 of PROOF.md finish each step. Here are the exact choices. In the low-degree tests $t=2.45$ throughout.

**Ranks 6 through 9.** The columns specify the low-degree limit $e$, near-star threshold $z_0$, marking parameters $(t,j)$, and moment parameters $(a,D)$. Use **match** with the uniform version exactly in the rows marked U. The finite rows use **cross** over $[e+p/v,z_0]$ at every size. For the infinite rows use **deg** over $[e,z_0]$ for the maximum excess, which suffices since $e_x\le z$. Other bounds use the left endpoint of each row as explained above.

| $k$ | $n$ | $e$ | $z_0$ | $(t,j)$ | $(a,D)$ | U |
|---|---|---|---|---|---|---|
|6|129–164|.05|.76|.42,3|3,3|U|
|6|165–199|.08|.76|.42,3|3,3|U|
|6|200–229|.10|.76|.42,3|3,3|U|
|6|230–309|.17|.72|.46,3|4,4||
|6|310–409|.28|.70|.47,3|4,4||
|6|410 onward|.34|.69|.48,3|4,4||
|7|290–509|.05|.70|.54,4|4,5|U|
|7|510 onward|.26|.68|.56,4|5,6||
|8|642 onward|.22|.66|.62,5|5,6||
|9|1404 onward|.20|.65|.68,6|5,6||

**Rank 5.** Use **sharp** with $(a,J,D)=(3,.9,3)$. For $56\le n\le249$, **finite5** takes $z_0$ from **localfinite**. It takes $e=.43$ except below 124 where it searches thousandths downwards using **cross** to reach $z=1/2$. From $e+p/v$ up to $z_0$ it uses **cross** for an initial segment if available, then (6) with $l_0$ in the $Q$ estimate set to the start of the remaining interval. For $n\ge250$, take $e=.43,z_0=.79$, marking parameters $(.34,2)$, and use (6) throughout $[.43,.79]$. This overlaps the low-degree test. In (6) try $20t$ in $\lbrace 4,6,8,10,12,15,20\rbrace $.

**Rank 4.** Start independently of the gap. For $126\le n\le339$ take $(a,J,D)=(3.1,.92,1.6)$ and apply the small-degree test of **weak4** to maximum normalized degree $z$ through $.69$. The interval endpoints multiplied by 100 are $0,36,44,50,55,60,65,68,69$, with corresponding $100L$ equal to $35,45,50,50,50,55,55,56$. Use the outside-degree refinement after the first interval. Use (6) with breakpoints $.69,.71,.75,.81,.85,.86,.87,.875,.878,.88$, using the left endpoint of each original interval as $l_0$ in the $Q$ estimate throughout bisection. Apply the near-star test above $.88$ with $t=.175$. For $n\ge340$ take $(a,J,D)=(3,.94,1.6)$, low limit $.64$, $L=.55$, no outside-degree refinement, and (6) up to $.86$, followed by the near-star test with $t=.2$.

The low-degree tests with the diagonal kept use $K$ exactly in finite rows and its upper bound one in the tails. All floor and ceiling decisions are integer or rational. **sq** floors a square root to a multiple of $10^{-6}$ using integer square root. Where an upper bound is needed add $10^{-6}$, or use integer square root plus one in **Wdata**. All strictly positive margins are tested before formatting. In particular no density or degree is rounded to a grid as an assumption on the family.

---

**Part II: $k=4$ and $24\le n\le125$.**

## 7. Part II: rank four for n from 24 to 125

Use the notation of Part I at size $M$. In this part $v=n-1$, $S=\binom v3$, $r=\lfloor v/4\rfloor$, $N=n-3=v-2$, $s=v/2$, $\lambda=1/s$ and $\mu=M/S$. We exclude the case in which **every** star is missing at least two traces. Thus the local degree bounds below can be applied with any centre. Ultimately we take $x$ of maximum degree and write $z=d_x/S$. For $24\le n\le44$ we induct upwards from B. The formula is used at $n-1$ (the baseline $L$ of the spectral step in Section 7.6, and $e_i\ge0$), at $n-2$ (the bound $g_0$ in (13)) and at sizes at most $n-3$ (in $R(i)$ of Section 7.7). All these sizes are at least 8 and below $n$, so they are settled by the complementary-pair bound at 8, by B for sizes 9 to 23 and by earlier steps of the same upward loop from 24 on, and nothing is circular. The tests for $45\le n\le125$ are independent of this induction: they use the formula only for sizes up to 23, through **coarse4**. The parameters $u_C=2$, $\lambda=2/v$, $a=3.6$, $t=2.45$, $J=0.9$, $D=2$ of Section 2.4 belong to **coarse4** and enter Part II only through the bound $F_u$. The tests of Part II use their own parameters, stated where they occur. Throughout Part II the constants in the diagonal estimate are

$$
 I=\frac{4(n-2)(n-3)}{n(n-1)},\qquad K=\frac{(n-2)(n-3)}{(n-1)^2}.
$$

Thus the upper bound for the weighted mean with the diagonal kept is $K/J+JY$. Only $Y$ and the lower estimate for this mean will change.

There are three savings. Graph columns have an exact correction for edges counted twice. A matching among the points extending outside triples forces many distinct missing traces. At the smaller sizes we keep track of the star and outside edges hitting a pair separately. The final certificate is a list of affine inequalities, each verifiable by checking vertices of polygons.

### 7.1 Sharper estimates for intersecting triples

An intersecting family of triples with no common point and with pair degrees at most $d$ has size at most

$$
 B(1)=7,\qquad B(2)=13,\qquad B(d)=\max(16,3d+1)\quad(d\ge3).
$$

We will also use that cover number three alone gives at most 16, with no degree assumption.

* With cover number three, any pair lies in at most three triples, by meeting a member avoiding the pair. If pair degrees are at most two, any point has degree at most six by meeting a fixed triple avoiding it. Summing degrees on a member and subtracting its two extra counts gives at most 16. Otherwise let $i,j$ occur together three times. The only possible triple avoiding them is the set of the three other points. In the two sides of triples using just $i$ or just $j$, remove the cover point. These two families of pairs are cross-intersecting with maximum degree three. If one side is empty the other has at most nine pairs by meeting the triple avoiding $i,j$. If either nonempty side has a common point, it has at most three pairs and the opposite side at most six by hitting any one of them. Otherwise both sides have size at most four by branching twice. This proves the assertion.
* For a two-point cover use the cases in the proof of $Y$. If neither side has a common point allow $d$ through both cover points and four on each side. In the triangle case use $3d$. If one triple avoids $i$, those through $i$ must meet it, giving at most $3d+1$ overall. If two avoid $i$, those through $i$ hit the shared pair or use the two other points, giving at most $2d+3$. These suffice for $d\ge3$.
* For $d=1$ use the argument behind $A=7wD_3$ in the rank-four refinements of Section 4. For $d=2$, all point degrees are at most six as above. If at most five, sum on any member and subtract two to get 13. At a point of degree six its link graph has six edges, maximum degree two. A triple avoiding the point covers this graph and therefore consists of three degree-two vertices taking exactly one end of each edge. On each nontrivial path component the choice is forced since endpoints cannot be taken. On a cycle there are at most two choices, requiring even length and thus at least four edges. There is at most one such cycle, so at most two triples avoid the point.

Consequently in the diagonal inequality we can use, with $0\lt J\le a$ and variable $t>0$,

$$
 Y=\max\lbrace 1,6/t^2+6\lambda/(ta),2/t^2+16\lambda/(ta),
 16\lambda/(ta)+(8\lambda/a)^2,(16\lambda/a)^2\rbrace .
$$

Indeed we keep $6/t^2$ at $i$ in the one-exception case of **weak4**, and use the new bound 16 for a three-point minimum cover. In the tests $t=3\lambda/a+\sqrt{6+(3\lambda/a)^2}$ with the root rounded up. In particular $t^2>6$.

### 7.2 Graph columns and a distinguished point

Keep the weighted count of Part I. For rank four a column is a simple graph. In units $s=v/2$ let $\lambda=1/s$, $d$ be its size, and $U$ any positive upper bound on its maximum degree. Writing $z_i$ for the normalized degrees and $\chi$ for the quantity called $x$ in the first-moment proof, for a random edge $ij$ we have

$$
 \chi=\mathbb E(z_i+z_j)\le U+\mathbb E(z_i z_j)/U
 \le U+\lambda(4d-\chi)/(2U).
$$

The first inequality is $(U-z_i)(U-z_j)\ge0$. For the second, sum the products over all unordered vertex pairs to get at most $((2d)^2-d\chi)/2$ and divide by the number $d/\lambda$ of edges. Identical edges were counted twice among intersections. Consequently

$$
 D_C=d^2+\lambda d-\chi d\ \ge\
 (1-4\lambda/(2U+\lambda))d^2-
 (U-\lambda-\lambda U/(2U+\lambda))d. \qquad(8)
$$

The result includes $d=0$ directly.

Now distinguish a centre $x$ as in (5). Let $T$ be an outside triple with $d_0$ extensions in $H$. For each pair $R$ avoiding $xT$, at most one extension $a$ of $T$ can have $xRa$ present, by switching. On the $v-3$ points off $xT$, charge each present trace hitting the extension set to deletions of such hits with reciprocal weights as in the extension count. Thus

$$
 m\ge \binom{v-3}3-\binom{v-3-d_0}3-
 \left\lfloor{\binom{v-2}3-\binom{v-3-d_0}3\over d_0+1}\right\rfloor . \qquad(9)
$$

Only missing traces disjoint from $T$ and hitting the extension set are needed for this bound. To see the floor explicitly, write $V=v-3$ and give each hit with $i$ points from the extension set weight $1/i$ on deleting each of these points. The total charge equals the number of present hits. Each remaining pair with $j$ points of the extension set receives at most $1/(j+1)$. Hence the total is at most

$$
 \sum_{j=0}^2\frac{\binom{d_0}j\binom{V-d_0}{2-j}}{j+1}
 =\frac{\binom{V+1}3-\binom{V-d_0}3}{d_0+1}.
$$

The argument applies to any subset of the extensions, using its size for $d_0$. It does not need induction. The identical calculation with triples left after deletion and a list of $w$ points among $N$ gives the floor in $R(w)$ below.

For a column off $x$, let $d$ refer only to its graph edges avoiding $x$, $u$ to its degree at $x$, and $U$ to any upper bound for normalized triple degrees in $H$. Then its whole graph has maximum normalized degree at most $\max(u,U+\lambda)$. Each outside edge misses all but at most two of the graph edges through $x$, so the right side of (8) plus $2d(u-2\lambda)$ bounds $D_C$ from below. In particular $u$ has exact mean $z(n-3)/s$ on these columns.

### 7.3 The local bound for each outside triple degree

Use $d$ now for the maximum (unnormalized) degree of a triple in the outside family $H$. If the maximum intersection of two outside edges is at most one, then $m\le1$ by the incidence erasure for $h=1$ in Part I, which gives $4q\le v+m$ here. If it is two, then $m\ge v-6$, $d=1$, and $4q\le S$ by counting triples. In this case use the estimates of [B](referees/reviewed_text.md) in its section Additional finite tests with the crude upper bound $qm$ on disjoint pairs with a missing trace. Writing $J_v(t)$ for the minimum sum of $\binom{t_i}2$ over $v$ boxes with total $t$ (balance them), these give

$$
 2\left(J_v(4q)+(n-9)\left\lceil J_v(3q+r)/2\right\rceil\right)\le 2qm+m(m-1).
$$

For clarity, count ordered pairs of distinct outside edges in seven-point unions off $x$. An intersection of one contributes one, an intersection of two contributes $v-6=2+(n-9)$. Sum intersections by point degrees, and count the pairs meeting twice from at least $4q-m=3q+r$ good incidences. Two good incidences at the same point must share one further point, and a meeting pair is counted at most twice. In each union at most one complement is present. Pairs using it cost at most twice the missing complements. Two distinct ordered missing complements determine at most one pair, since their differences can have at most one common completion in $H$. Two such complements share at most one point, since otherwise the two outside edges would share three points. So their differences are triples or pairs, and a common completion of the differences is a singleton or a pair. Two such completions would intersect by switching and, being singletons or pairs, would give either equality or a triple intersection. This proves the bound without induction. The code tests its strict reverse for all integer $v-6\le m\le S/4$.

We are left with $d\ge2$. For any point $x$ make a graph on the other $v$ points in which two vertices are adjacent if they extend a common outside triple. A set $W$ independent in this graph gives uniqueness of extensions from $W$ in $H$.

**A matching and its padding.** Choose a triple with $d$ extensions and let $D$ be the set of these extensions. By (9) at least $M_d$ missing traces hit $D$, where $M_i$ denotes the right side of (9) for $i$ extensions, with $M_0=0$. In the graph induced on the remaining $V=v-d$ points take a maximal matching with $a$ edges and endpoint set $U'$. Let $U=D\cup U'$, $u=d+2a$, $W$ the $w=v-u$ remaining points. Maximality gives independence of $W$.

For each matching edge $ij$ fix a witnessing triple, which may use points of $D$. Among the $V$ points take $V-5$ padding points avoiding the triple and the edge, discarding any excess. For every pair $R$ of padding points at least one of $iR,jR$ is missing. Count one such trace with weight $1/(1+|R\cap U'|)$. Any trace $T$ is charged at most $|T\cap U'|$ times since the matching edges are disjoint, each time with weight $1/|T\cap U'|$. At most $t=\min(2a-2,V-5)$ of the chosen padding points lie in $U'$. Increasing this number only decreases the weight sum. These charges avoid $D$, so we get

$$
 m\ge m_0=M_d+\left\lceil a\sum_{i=0}^2\frac{\binom ti\binom{V-5-t}{2-i}}{1+i}\right\rceil . \qquad(10)
$$

Use just $M_d$ for $a=0$ or $V<5$. This is a lower bound for the entire deficit, even if traces hit several matched points.

**Weighting the remainders.** Write $\Phi(A,D,T)$ for the maximum in (4). For the estimate **weighted**, consider the groups in (4) on a ground set of $V$ points off $x$, either $v$ or $N$. Here $d$ may be any upper bound on triple degrees among the outside edges being used. Consequently each group of remainders is a graph of maximum degree at most $d$, since fixing a vertex of a remainder fixes a triple with the two group points. Give each remainder $R$ weight $s_R/(V-3)$ where $s_R$ counts missing extensions of $R$ on this ground set. These weights sum over distinct pairs to at most $3m/(V-3)$ and are at most one for remainders in a group, since $jR$ is present in group $(a,j)$. If a group has $l$ remainders and total weight $Z$, then

$$
 (V-3)Z\ge(V-4)l-(V-2)\max(3,d).
$$

Indeed for each $y\ne a,j$ the remainders extending by $y$ to a present trace intersect pairwise. Otherwise $xy,aj$ would be disjoint common completions of two disjoint remainders. An intersecting graph with maximum degree $d$ has size at most $\max(3,d)$. This bounds all present extensions besides the two exceptional points.

Let $e$ count ordered disjoint pairs in the group with product weights. Each remainder meets at most $2d-1$ remainders including itself. Thus $e\ge Z(Z-2d+1)$ and $Z\le b+\sqrt{b^2+e}$ for $b=(2d-1)/2$. The orientation argument gives $\sum e\le \nu(3m/(V-3))^2$ with $\nu=2$. With $P=(V-3)/(V-4)$ the good count is consequently at most

$$
 \Phi\left(wB(d), w\left(Pb+\frac{(V-2)\max(3,d)}{V-4}\right),
 \nu w(3m/(V-4))^2+(wPb)^2\right).
$$

This follows by the same Cauchy step as (4). When the maximum outside triple degree is two we may also take $W$ to be all $v$ points with $\nu=3$. In fact the common completing pairs of two disjoint remainders form a triangle or a star with at most two leaves by the triple degree bound. Each of these at most three vertices chooses at most one partner in the groups. There are at most $2m$ bad incidences now, so a good upper bound strictly below $2m$ is impossible. Denote the displayed upper bound by $G(V,w,d,m,\nu)$. For fixed $V,w,d,\nu$, the ratio $G/m$ is nonincreasing, as is seen by dividing each expression maximized in (4) by $m$.

**Combining the two counts.** For any $j\ge0$ we have

$$
 4(m+r)\le (1+j)(m+G(v,w,d,m,2))+4F_u+
 \sum_{i=1}^3\left(\frac i{4-i}-j\right)_+\binom ui\binom w{3-i}. \qquad(11)
$$

In this inequality $G$ may be any upper bound on the good count. An edge with $i$ points of $U$ and $4-i>0$ points of $W$ costs $4/(4-i)$ per $W$ incidence. Pay $1+j$ per incidence first, using at most $m$ bad and $G$ good. Pay any positive balance from the lists of distinct traces obtained by deleting the incident point. Use **coarse4** for $F_u$ throughout. Setting $j=0$ recovers the original charge.

In **local** test (11) with $m=m_0$, trying $j=0,1/3$ and dropping $4r$ from the left. Also test $j=0$ retaining $4r$ if the constant term on the right, namely (3) on $v$ points, is at least $4r$. A strict contradiction excludes the case at every larger value of $m$. Indeed $G/m$ is nonincreasing, and so is the remaining constant divided by $m$ since that constant is nonnegative. For $d=2$ use also the test with $\nu=3$ and $W$ all points.

For each $2\le d\le v-3$ keep the least $m_0$ among the surviving $a$, starting with $S$ and skipping any case with $m_0$ already at least the current minimum. Write $z_d$ for one minus this final minimum divided by $S$. At any centre with maximum outside triple degree $d$, necessarily $z\le z_d$. The global near-star threshold is $`z_{\ast}=\max_d z_d`$. In particular for $z\in[l,r_0]$ we may use $`d_{\ast}=\max\lbrace d:z_d\ge l\rbrace `$ as an upper bound, with an empty set meaning the interval is impossible.

### 7.4 The column loss used in both finite tests

For a given interval $[l,r_0]$ use the cap $`d_{\ast}`$ proved in **local**. For a column pair off $x$ let $w$ be the number of present traces containing the pair, equivalently the column degree at $x$. This is the $w$ from (5). Write $P$ for the number of present traces hitting it, $Q'$ for outside edges hitting it and $T_0=S-\binom{v-2}3$. For a uniform pair off $x$ we have

$$
 \mathbb E(w/N)=z,\quad
 \mathbb E(P/S)=zT_0/S,\quad
 \mathbb E(Q'/S)=\left(1-\frac{\binom{v-4}2}{\binom v2}\right)(\mu-z).
$$

These are exact by counting each trace and outside edge. In the shorter test we will only need the first mean.

In the diagonal inequality use $A=\max(a,t u_C)$, $B=A^2/(A-J/2)$ for each column with normalized point degree bound $u_C$. For the size $D'$ of a graph in units $s$ we want a loss $\mathcal L$ satisfying

$$
 D_C g_C(1-Jg_C/2)\ge cD'-\mathcal L .
$$

When $D_C\lt A^2$ the left side is $D_C/B$, otherwise it is $\sqrt{D_C}-J/2$. We use the whole column graph or the part avoiding $x$ as specified in each test.

**Optimizing the graph loss.** Take $U$ as in (8) and write $s_1$ for an additional linear cost (zero or $4\lambda-2u$). For the normalized graph size $D'$ the disjoint count has lower bound

$$
 P(D')=\max\lbrace gD'^2-hD',D'^2-HD'\rbrace ,
\quad g=1-4\lambda/(2U+\lambda),\quad
 h=U-\lambda-\lambda U/(2U+\lambda)+s_1,\quad H=2U-\lambda+s_1.
$$

Use $g>0$ and any proposed slope $0\lt c\le1$. For $(G,b)=(g,h),(1,H)$ let $y_b$ be the positive root of $Gy^2-by=A^2$. Below $D_C=A^2$ necessarily $D'\le y_b$ and each quadratic supplies an upper bound on the loss by maximizing $cD'-(GD'^2-bD')/B$ up to $y_b$. Take the smaller of these maxima. Above the threshold the loss is at most $`cD'-\max(A,\sqrt{P(D')_+})+J/2`$. This is increasing until the first root, then convex on each active quadratic piece (the square root has nonpositive second derivative), and nonincreasing on the final piece with leading coefficient one. Indeed $(2D'-H)^2=4(D'^2-HD')+H^2$ and $2D'-H>0$ there, so the square root has derivative at least one. Thus check $c\min y_b-A+J/2$ and the value at the crossing $D'=(H-h)/(1-g)$ if $P(D')\ge A^2$ there. The larger bound across the two regimes works for all columns. Round the roots up, and the square root at the crossing down.

This defines **flex**$(U,\lambda,s_1,A,c,J)$, also allowing zero in the maximum. The second quadratic simply uses $\chi\le2U$ in the notation of (8). The downward-opening objective below the threshold is evaluated at its vertex clipped to $[0,y_b]$. The graph degree bound $U$ used to estimate disjoint pairs can be enlarged independently of the bound $u_C$ used in the weight.

**Distinguishing the maximum point.** In columns containing $x$, take the whole graph with $U=u_C=N\lambda$, $s_1=0$, slope one, and denote its loss by $L_x$. In columns off $x$ use slope $c$ on the part avoiding $x$. Let $\overline L$ upper bound the mean loss on those columns. Then the left side of the diagonal inequality is at least

$$
 I\left(c(\mu-z)+z/2\right)-\frac{2L_x}n-\frac{n-2}n\overline L. \qquad(12)
$$

Indeed outside edges occur in six off-centre columns, star edges in three columns containing $x$. In the remaining columns we have already incorporated the edges through $x$ into the disjoint-pair bound. Thus the goal is to put $\overline L$ strictly below

$$
 \mathcal T(z)=\frac{n}{n-2}\left(I(c(\mu-z)+z/2)-\frac{2L_x}n-K/J-JY\right).
$$

### 7.5 A shorter test for n from 45 to 125

**Low degrees.** Fix $z_1=.33$, $a=1.8$, $c=.98$, $J=.91$ and $\beta=2.86$. Suppose all point degrees are at most $z_1 S$. For each column $C$ choose $i$ of largest graph degree $w$ there, so $w$ is the extension count of $iC$. Write $b_C$ for the number of edges hitting the pair $C$, divided by $S$. Put

$$
 R(w)=F_{N-w}+\left\lfloor\frac{\binom{N+1}4-\binom{N-w}4}{w+1}\right\rfloor .
$$

This bounds the edges avoiding $iC$ by the extension count before (2), using **coarse4** for $F_{N-w}$ here. Since the $w$ edges extending $iC$ hit both $i$ and the pair, $b_C\ge(M+w-R(w))/S-z_1$. Let $b_w$ be the maximum of this lower bound and zero. We have exactly $\bar b=\mathbb E b_C=(8M/n-6M/\binom n2)/S$, by subtracting the edges through both points from the sum of the two degrees.

On the whole graph use **flex** with $U=\max(w\lambda,1/2)$, $s_1=0$, $u_C=w\lambda$ and denote the loss by $L_w$. The routine **low** checks for every $0\le w\le N$ that

$$
 L_w\lt c I\mu-K/J-JY+\beta(b_w-\bar b).
$$

Averaging gives $\mathbb E L_w\lt cI\mu-K/J-JY$ because $\beta>0$ and $\mathbb E b_w\le\bar b$. As $\mathbb E d_C=I\mu$, this contradicts the diagonal inequality.

**The remaining interval.** The local test gives $`z_{\ast}\le .63`$. Use (12) with $a=1.6$, $c=.98$ and $J=.91$. For $45\le n\le63$ split $[.33,.63]$ at $.36,.42,.48,.54,.60$. For $64\le n\le125$ take the entire interval. Skip a piece only when the set defining $`d_{\ast}`$ is empty. In a column off $x$ take $`U=d_{\ast}\lambda`$, $u=w\lambda$, $s_1=4\lambda-2u$, $u_C=\max(u,U+\lambda)$, giving loss $L_w$. A line through $(0,L_0)$ gives

$$
 \gamma=\max_{w>0}\frac{L_w-L_0}{w/N},\qquad L_w\le L_0+\gamma w/N.
$$

Thus $\overline L=L_0+\gamma z$ works. The routine **centered** requires this to be strictly below $\mathcal T(z)$ at both endpoints, which suffices by affinity. This test uses no induction above the accepted sizes in **coarse4**.

**Example at the old boundary (computed).** At $n=125$, $S=310124$ and $`z_{\ast}=184847/310124`$. In **low** the smallest right side minus left side over $w=0,\ldots,122$ exceeds $.410335$. In **centered** the whole interval $[.33,.63]$ uses $`d_{\ast}=29`$, hence $U=29/62$. The smaller of the two endpoint gaps $\mathcal T(z)-L_0-\gamma z$ exceeds $.180738$. The low and centred margins refer to the new inequalities. The test of Part I still gives the negative surplus recorded in Section 8.

### 7.6 Sharpening the spectral estimate of B in an inductive step

Suppose the bound holds at $n-1$ in rank four. Retain the actual baseline of [B](referees/reviewed_text.md) $L=\binom{v-1}2+r-\lfloor(v-1)/4\rfloor$ and take the maximum point degree to be $d_x$. Set $T=4M-nL$, $H=d_x-L$, $U=T-H$, $B_1=\binom{v-2}3$, $K_1=\binom v4$, $\rho=3/(v-4)$ and $g=\sqrt{6/((v-4)(v-5))}$. For the matrix of disjointness between 4-sets and triples on the $v$ points, write $D=\binom{v-4}3$. The squared first and second nonconstant singular values from B, in its section on locating a centre, are $D\binom{v-5}2$ and $(v-6)\binom{v-5}2$. Their ratio is $g^2$. Thus if we keep fraction $g$ of the first nonconstant operator along with all higher levels, this part has norm $g\sqrt{D\binom{v-5}2}=gD\sqrt\rho$. The same argument permits any larger $g\le1$.

For each off-centre point let $f_i=d_i-L-U/v$ and let $b_i$ be the degree in the present traces minus $3d_x/v$. The centred outside degree is $f_i-b_i$. Set $C_0=3m/v$ so that $b_i\le C_0$. Then

$$
 \sum_i (f_i-b_i)b_i\le C_0 U,\qquad
 \sum_i (f_i-b_i)b_i\le
 \sum_i \left(f_i^2/4-(f_i/2-C_0)_+^2\right).
$$

The first uses $\sum b_i=0$ and $f_i+U/v\ge0$, the second maximizes each quadratic separately. The summand on the right is convex, quadratic up to $2C_0$ and linear afterwards with matching slope. Therefore its sum is bounded by putting the excesses $d_i-L$ at $H$ or zero except for one remainder. This follows by moving mass from a smaller interior entry to a larger one until an endpoint is reached. With $a=\lfloor U/H\rfloor$ take

$$
 B_{\ast}=\min\lbrace C_0U,(aH^2+(U-aH)^2-U^2/v)/4-a((H-U/v)/2-C_0)_+^2\rbrace ,
$$

dropping the nonnegative remainder correction. In the ranges below $H>0$ by the mean degree. There are at most $\binom v7=DK_1/35$ disjoint outside-edge and present-trace pairs, since each union is distinct. Against the constant contribution $Dqz$, the deficit is at most

$$
 (1-g)D B_{\ast}/B_1 + gD\sqrt{\rho q(1-q/K_1)mz}.
$$

Here the first term uses the point-space identity of B with the scalar product just bounded, and the second multiplies the residual operator norm by the two centred indicator norms. Dividing by $Dq$ shows that the strengthened (D) of B requires

$$
 z-\frac{K_1}{35q}-\frac{(1-g)B_{\ast}}{B_1 q}
 \le g\sqrt{\rho(1-q/K_1)z(1-r/q)}.
$$

Use $g$ rounded up consistently in the operator split. This is valid for each integer $d_x$ and takes no limit.

### 7.7 Affine certificates for n from 24 to 44

Take each integer $d_x$ from $\lceil4M/n\rceil$ to $S-1$, omitting those with $`z>z_{\ast}`$ or a strict contradiction in the spectral test. We cover the survivors by closed degree intervals $[lS,r_0 S]$. Here $r_0>3/v$ and $l>3/v$. For a pair $B$ off $x$ use the counts $P,Q'$ above. Write $b=P+Q'$ and $w$ for the degree of $x$ in the column. Let $h$ be the maximum of the **full** column degrees at points other than $x$. Then $`0\le h\le d_{\ast}+1`$, since deleting $x$ costs at most one neighbor at each point.

**Loss for fixed $w,h$.** Set $Z=\lambda\max(w,h)$ and $A=\max(a,tZ)$. The loss for (12) may be taken as

$$
 L_{wh}=\min\left\lbrace 
 \operatorname{flex}(\lambda\max(h,2),\lambda,4\lambda-2w\lambda,A,c,J),
 \operatorname{flex}(\max(Z,1/2),\lambda,0,A,c,J)-cw\lambda
 \right\rbrace .
$$

The first expression uses the graph off $x$, and the maximum with 2 in $\lambda\max(h,2)$ keeps $g>0$ in **flex**. The second uses the whole graph, which has normalized size larger by $w\lambda$. Both use the same weight.

**An extra bound for the smaller sizes.** We now also use (5). The routine **bounds** treats each $w=0,\ldots,N$ on $[l,r_0]$. Take $`d=\min(d_{\ast},N-w+1)`$ by uniqueness on $W$ in $H_0$, and use $G(N,w,d,(1-l)S,2)$ as the good incidence bound on these $N$ points. This uses only that the missing traces on the restricted ground set number at most $(1-l)S$. To distinguish the $h$ of (5) from the graph degree, write

$$
 h_0=\frac{C_U+G(N,w,d,(1-l)S,2)-4r}S,\qquad P_w=(3(1-r_0)-h_0)_+,
$$

where (3) uses $u=N-w$ and **coarse4**. If $P_w>0$, (5) with $m_B=T_0-P$ gives $4Q'+P\ge T_0+SP_w$.

**Possible values of the two hit counts.** In $R(i)$ now use $F_u=\binom{u-1}3+\lfloor(u-1)/4\rfloor$ for $u\ge8$ by induction or the complementary-pair bound, and $F_u=\binom u4$ otherwise. For $i=\max(w,h)$ we have

$$
\begin{aligned}
 p_0:=\max(w,T_0+M_{(h-1)_+}-(1-l)S)&\le P\le p_1:=T_0-N+w,\\
 Q'&\ge q_0:=\max(0,h-1,M-r_0 S-R(w)),\\
 b&\ge g_0:=\max\big(M+i-r_0 S-R(i),\thinspace M-\tbinom{v-2}3-\lfloor(v-2)/4\rfloor\big),\\
 b&\le U_1:=2r_0 S-w-(h-1)_+,\\
 4Q'+P&\ge m_1:=\begin{cases}T_0+SP_w&P_w>0,\\0&P_w=0.\end{cases}
\end{aligned} \qquad(13)
$$

Here $P_w$ uses the interval $[l,r_0]$ with the outside cap $`d_{\ast}`$. To check the first line, at least $N-w$ missing traces contain $B$. On the other hand a point attaining $h$ gives a triple containing $B$ with at least $`(h-1)_+`$ outside extensions. Apply (9) to a subset of exactly that many. The missing traces it counts all avoid $B$, so $`m\ge T_0-P+M_{(h-1)_+}`$. This inequality also holds trivially for zero chosen extensions. There are at least $h-1$ outside edges hitting $B$ and at most $R(w)$ outside edges missing $B$. The first lower bound for $b$ uses the extension count at a point $y$ attaining $i$, exactly as in **low**. This point is $x$ itself when $w\ge h$. At most $R(i)$ edges avoid $yB$. An edge that hits $yB$ and misses $B$ contains $y$ and is not one of the $i$ extensions of $yB$, so there are at most $d_y-i$ of them, and $d_y\le d_x\le r_0S$ because $x$ has maximum degree. The second lower bound is deletion of the pair, by induction at $n-2$. For the upper bound on $b$, add the two full degrees of the pair and subtract the at least $`w+(h-1)_+`$ edges through both. The last line is (5).

**Averaging two additional statistics.** Put $\xi=w/N$, $p_0'=P/S$, $q_0'=Q'/S$, and

$$
 X=(b/S-r_0-3/v)_+,\qquad Z'=-\xi(p_0'+w/S).
$$

We have

$$
 \mathbb E X\le \frac{((4\mu-l-3)/v)^2}{r_0-3/v},
 \qquad \mathbb E Z'\le -6l^2/v.
$$

Indeed at points $i\ne x$ the full degree excesses $e_i=d_i/S-3/v$ lie in $[0,r_0-3/v]$ by induction, and sum to $4\mu-z-3$. With $`B=\lbrace i,j\rbrace`$ and $u=r_0-3/v$, we have $`X\le(e_i+e_j-u)_+\le e_i e_j/u`$. The mean of products over distinct pairs is at most the squared mean by Cauchy. For the second inequality let $a_i$ be the degree in present traces. Then $P+w=a_i+a_j$, $\sum_{B\ni i}w=2a_i$ and $\sum a_i=3zS$. Hence $-\mathbb E Z'=2\sum a_i^2/(NS\binom v2)\ge6z^2/v$.

**Checking the certificate.** Each line in [scripts/k4/cert643e.txt](scripts/k4/cert643e.txt) gives $n,lS,r_0 S$, three integers $a',c',J'$, then six integers representing coefficients $A_0,\ldots,A_5$ in units of $10^{-7}$. Use $a=\max(a'/100,32/v)$, $c=c'/100$, $J=J'/100$. The checks are

$$
 L_{wh}\le A_0+A_1\xi+A_2 p_0'+A_3 q_0'+A_4 X+A_5 Z',\qquad A_4,A_5\ge0.
 \qquad(14)
$$

The verifier enumerates $0\le w\le N$ and $`0\le h\le d_{\ast}+1`$. For each such choice (13) is a polygon. In variables $b,P$ it has

$$
 \max(p_0+q_0,g_0,(m_1+3p_0)/4)\le b\le U_1,\qquad
 p_0\le P\le\min(p_1,b-q_0,(4b-m_1)/3).
$$

Skip if $p_0>p_1$ or the interval for $b$ is empty. The right side of (14) is affine in $P$, and in $b$ it is convex and piecewise affine, with one kink at $b=(r_0+3/v)S$, where $X$ starts increasing. A convex function need not take its minimum at a vertex, so the kink line cuts the polygon into two pieces, on each of which the right side is affine and the vertices suffice. Check both endpoints for $P$ at the endpoints for $b$, at the kink $b=(r_0+3/v)S$, and at $p_1+q_0,(3p_1+m_1)/4,m_1-3q_0$, the three possible switches of the upper bound for $P$, whenever in range.

Finally substitute the exact means for the first three variables $\xi,p_0',q_0'$ and the stated upper bounds for the last two. These give $\overline L$ in (12). Both $\overline L$ and $\mathcal T(z)$ are affine in $z$ on the interval since the bounds for the last two means are constants. Require $\overline L\lt \mathcal T(z)$ at both ends. This verifies the whole interval. The verifier removes covered integers from the set of surviving degrees and requires it to be empty.

### 7.8 Assembly of Part II

At each $n=24,\ldots,44$ these contradictions give a centre with $m\le1$ at size $M$. Lemmas 3 and 4 of [PROOF.md](PROOF.md) at this size give exactly the induction hypothesis needed for the next size. For $45\le n\le125$ the shorter test gives the same result separately at each size. Joining Part I gives the stated formula and equality cases throughout.

## 8. The programs

The finite parts of Sections 2 to 7 are certified by two programs, in exact integer and rational
arithmetic. They are in [scripts/k4/](scripts/k4/), and
[scripts/k4/README.md](scripts/k4/README.md) says how to run them, how long they take and what each
column of their output means. They treat the results of A, B and C at the sizes stated in Section 1
as inputs.

- [scripts/k4/verify643d.py](scripts/k4/verify643d.py), with `cert643d.py` and `quart643d.py`, is the
  certificate of Part I. Its 14 lines are the rows of Section 6 and give $k$, the first and the last
  $n$ of the row, and the smallest surplus in the weighted low-degree contradiction, multiplied by a
  million and rounded down. The rows ending in `inf` use one set of bounds for the whole tail, as
  explained in Section 3.1.

      6 129 164 772364
      6 165 199 544473
      6 200 229 313335
      6 230 309 326092
      6 310 409 571896
      6 410 inf 759023
      7 290 509 1556415
      7 510 inf 883680
      8 642 inf 678615
      9 1404 inf 2247597
      5 56 249 116902
      5 250 inf 601366
      4 126 339 854
      4 340 inf 148412

- [scripts/k4/verify643e.py](scripts/k4/verify643e.py), with the certificate
  [scripts/k4/cert643e.txt](scripts/k4/cert643e.txt), is the certificate of Part II. It imports
  **coarse4** and **check** from `cert643d.py`. Positive square roots are bounded by integer square
  roots on the scale $10^{16}$, adding one unit of $10^{-8}$ for upper bounds, and all comparisons
  are between integers or fractions. Its first 21 lines give, for $n=24,\dots,44$, the number of
  integer degrees that survive the spectral and local tests, the number of certificate rows, and the
  smallest endpoint surplus $\mathcal T-\overline L$ times a million, rounded down. The last three
  lines give the first and last $n$ of a block, the largest $`z_{\ast}`$ rounded up, and the smallest
  margins of **low** and **centered** rounded down, all three times a million. The low margin is the
  right side minus the left side of the strict inequality in **low**. The centred margin is
  $\mathcal T-\overline L$.

      24 97 1 67718
      25 166 1 77107
      26 268 1 38838
      27 389 2 18296
      28 514 3 11719
      29 669 5 19622
      30 821 4 28063
      31 1049 5 44894
      32 1348 5 54360
      33 1578 3 11698
      34 2075 4 47178
      35 3078 5 11804
      36 3545 5 22125
      37 3787 4 13331
      38 4155 3 15279
      39 4549 3 35048
      40 4970 3 57825
      41 5268 3 98171
      42 5726 3 96385
      43 6215 3 127854
      44 6732 2 16981
      45 63 629088 4200 2238
      64 124 624941 189178 3460
      125 125 596043 410335 180738

The coefficients of `cert643e.txt` were proposed by floating-point linear programming in
`search643e.py`. No decision depends on that solver, since the verifier reads the saved rows and
checks them exactly. Rerun with NumPy and SciPy, the search reproduces the 68 rows exactly.

**Where Part I stops (computed).** The parameters of Part I fail just below the start of its rank
four range. At $n=125$ the last low-degree interval $[.68,.69]$ gives a surplus between $-.00506$ and
$-.00505$, and `quart643d.finite4(125)` stops with an `ArithmeticError`. This says nothing about
whether a counterexample exists. The coarse bound still applies there: at $n=125$ the construction
has 310155 members and **coarse4** allows 373366. This is why Part II treats $24\le n\le125$ by a
different argument.

**Additional checks, not part of the proof.**

- `stress643d.py` checks the degree and moment estimates of Part I, including the exact
  off-diagonal identity with random weights, and the trace restriction and the orientation counts,
  on all 1024 choices of one triple per opposite pair on six points, on random intersecting systems
  and on greedy admissible families, some of them biased towards a star. `audit643d.py` tests the
  rank-four refinements on those triple systems and on random subfamilies, and evaluates the
  rational estimates at consecutive and exponentially spaced sizes. Some of these tests use floating
  point.
- `audit643e.py` recomputes the spectral test with centred degrees multiplied by $v$, the reciprocal
  charges by direct summation, and all intersections of pairs of boundary lines of (13) in the
  original coordinates $P,Q'$, including the line where $X$ starts increasing. It checks (14) at
  those points and redoes the endpoint comparison by summing over all columns, and it checks every
  matching exclusion behind the local caps at every $n=24,\dots,125$, solving (11) for $G$ or using
  the test with $\nu=3$, and comparing squares without rounded roots. Of 112876 candidate degrees,
  56999 survive the local and spectral tests, and all of them are covered by the 68 rows. It shares
  the local caps, the bound from (5) and the column losses with the verifier, so it checks the
  arithmetic and not the derivation.
- `stress643e.py` enumerates the maximal intersecting systems of triples on seven points, tests (8)
  on graphs and probes the graph loss near its breakpoints, and on small admissible families tests
  the weighted groups, the matching charges and selected pair counts. The loss probes use floating
  point.

The referees also wrote their own programs, which are not kept here. Review D recomputed the
low-degree tests and test (6) from the text, review E2 reimplemented **local** and the spectral
screening and obtained the same tables and the same 56999 survivors, and review E3 scanned every
polygon of (13) and (14) and reproduced every endpoint margin of Part II. The reports describe these
programs.

## 9. Remarks

**Margins.** Several margins are thin. They are exact rational inequalities, so thin is still
valid, but a later correction that weakens an estimate slightly would reopen some sizes.

- Rank four at $n=126$: the low-degree surplus is at least $854/10^6$, and the marking value
  $(3\alpha t-t^3)/2$ with $t=.175$ lies between $.1202$ and $.1203$ against the $.12$ that is needed.
  A weakening by one part in a thousand would move the start of Part I for $k=4$ above $126$.
- Rank five: the finite low-degree surplus is at least $116902/10^6$.
- Part II: the smallest margins are $.002238$ in **centered** for $45\le n\le63$, $.0042$ in
  **low** for the same block, and $.011698$ for the certificate rows at $n=33$.

**Dependences.** Everything here rests on A, B and C at the sizes of Section 1. The step **cross**
for $k=5,6,7$ at finite sizes uses the strengthened spectral inequality (D) of B at larger $n$ than
B itself did. It is a pointwise inequality valid for every $v\ge2k-1$, and both referees of B
re-derived it. Rank four from $n=24$ on uses **coarse4** of Section 2.4, which uses the formula only
for sizes up to 23 (the induction of Part II for $24\le n\le44$ is separate, see Section 7). In Part II both the local cap $`z_{\ast}`$ and the spectral step carry weight: for
$n\ge36$ the spectral step excludes nothing below $`z_{\ast}S`$, so the cap carries the whole upper end
there, while for $n\le34$ the spectral step does. The spectral bound of Section 7.6 drops one
nonnegative remainder correction. That only weakens it, and keeping the term would remove 201 more
of the 56999 survivors.

**What is proved where.** For $k\ge10^4$, $32\le k\le9999$ and $10\le k\le31$ nothing here is new
beyond [EXTENSION.md](EXTENSION.md). For $4\le k\le9$ the earlier texts and this file together give
every $n\ge2k+1$, so Section 6 of EXTENSION.md, which lists what was left open, is superseded: no
range of $n\ge2k+1$ with $k\ge4$ is left open.

**Sources of the ideas.** Those of [PROOF.md](PROOF.md), Section 12 and
[EXTENSION.md](EXTENSION.md), Section 7 apply here too. The missing-trace inequality and the
small-deficit lemma are due to Liu, as recorded in C. The link methods of Huang, Ma and Yang and the
estimates of B and C are the starting points of the argument. The weighted count of common columns
in Section 2 replaces the sampled rows of EXTENSION.md, Section 2. The references, and what was
known before, are in [README.md](README.md).
