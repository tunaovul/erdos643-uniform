# #643 | Counting common columns

*This is the text as it was submitted for review, by GPT-6.3 Astra (OpenAI). Edited for publication: file names were changed to those used in this repository (B is [reviewed_text.md](reviewed_text.md), C is [reviewed_text_extension.md](reviewed_text_extension.md), and the programs are in [scripts/k4/](../scripts/k4/)), the displayed formula of the first paragraph was set as inline math, and braces inside math were written as `\lbrace` and `\rbrace`, so that GitHub renders them. Nothing else was changed, so the statements about the literature are the author's own at the time of writing, and [README.md](../README.md) says what we found and what is known. The report on this text is [review_D.md](review_D.md). The instructions for running the programs are superseded by [scripts/k4/README.md](../scripts/k4/README.md).*

**PROVED with exact arithmetic**, using the accepted starting ranges in [B](reviewed_text.md) and [C](reviewed_text_extension.md). For families of distinct $k$-sets on $n$ points in which different unordered pairs of disjoint members always have different unions, the maximum size is
$f(n;k)-1=\binom{n-1}{k-1}+\lfloor(n-1)/k\rfloor$
for **every $k\ge5$, $n\ge2k+1$**, and for **$k=4$, $9\le n\le23$ or $n\ge126$**. The only maxima up to permutation are the full star at $x$ plus a maximum matching off $x$, and the following exchange only for $k\mid n$. With $Y$ the $k-1$ unused points off $x$, replace $xY$ by $aY$ for a matched point $a$.

**CONJECTURE.** The same formula and classification hold for **$k=4$, $24\le n\le125$**. These 102 cases are the entire outstanding range here. The rank-four proof above the gap uses no sharp induction hypothesis across it.

**Guide.** A weighted second moment on all $(k-2)$-sets in place of sampled rows excludes low maximum degrees. For intermediate degrees we count edges avoiding one trace and group good incidences once per point. Near a star, induction excludes heavy points outright for $k\ge5$. At $k=4$ the same incidence groups also give a direct local argument. The parameter choices and reproduction instructions are at the end.

Use the notation of B and C. A star at $x$ consists of all $k$-sets containing $x$. A trace is a $(k-1)$-set off $x$, present if it makes an edge with $x$. Outside edges avoid $x$. Juxtaposition of sets and points denotes union. By switching we use the fact that common completions of two disjoint nonempty equal-sized sets intersect pairwise. Disjoint common completions would allow exchanging the two sets in a pair of disjoint edges.
Let $p=k-1$, $b=k-2$, $v=n-1$, $S=\binom vp$, $r=\lfloor v/k\rfloor$ and $M=S+r$.

## PROVED — a weighted count

Write $R=\binom nb$, $s=R/n$, $P=\binom n2$. The column $C$ of a point pair is the family of $b$-sets completing it in the given admissible family. Write $d_C$ for its size divided by $s$ and $D_C$ for the number of **ordered** disjoint pairs in it divided by $s^2$. Give the columns weights $g_C\ge0$. For distinct points $y,z$ write $\mathcal I$ for their common completions by $p$-sets. This family is intersecting by switching. For $w$ off $y,z$ write $D_w(\mathcal I)$ for $D$ of the link of $w$ in this family.

Then with averages over point pairs,
\[
 (\mathbb E D_Cg_C)^2\le {n^2\over P}
 \left(\mathbb E D_Cg_C^2+2\mathbb E_{yz}\sum_{w}g_{wy}g_{wz}D_w(\mathcal I)\right).
\]
Indeed give each ordered disjoint row pair the sum of the weights of all its common columns. Apply Cauchy to the sum of those quantities, allowing $R^2$ ordered row pairs. The diagonal in the second moment gives the first term. Distinct common columns intersect by switching, hence have form $wy,wz$ in one of two orders. This gives the second term exactly.

## PROVED — upper bound for the second moment

Let $u_C$ bound the largest normalized point degree in column $C$, and let $\lambda$ bound all normalized pair degrees there, both in units $s$. Take
\[
 g_C=1/\max\{\sqrt{D_C},a,t u_C\},\qquad a,t>0.
\]
Then $D_Cg_C^2\le1$. For each $yz$ the sum over $w$ in the second term is at most $Y$, defined by
\[
 Y=\max\left\{1,\ \min(3,6/t^2),\quad 1+2p^2\lambda/(ta),\quad
 \min(2+2(B/a)^2,4B/(ta)+4(B/a)^2),\quad
 (3p^2\lambda/a)^2,\quad
 \left({p^4 b(b-1)(b-2)\over a(n-1)(n-2)}\right)^2\right\}, 
 \qquad B=b^2\lambda .
\]
Indeed a term at $w$ is at most one by inclusion of the link in both columns. A pair of members of $\mathcal I$ contributes only when its intersection is exactly $\lbrace w\rbrace$, hence at most once. For a family with a common point the first entry suffices. If the minimum cover size is at least four, branch four times on points of a member disjoint from the points chosen so far. This covers $\mathcal I$ by at most $p^4$ lists of members through a fixed four-set. Each list has size at most $\binom{n-4}{b-3}$, taken as zero when $b<3$. The square of the total in units $as$ gives the last bound or better. With minimum cover size three start with a minimum cover then branch twice, getting $3p^2$ triples. Each triple is used at most $\lambda s$ times by taking one of its points with $y$ as the column, proving the penultimate bound.

Let $i,j$ be a two-point cover. After removing $i$ or $j$ from members using just that point of the cover, the two sides are cross-intersecting.

* If neither side has a common point, each side has size at most $Bs$ by branching twice on the other side, using the triple bound. Away from $i,j$ only cross pairs count, giving $2(B/a)^2$. At $i,j$ allow one each or use the following refinement. Pairs internal to one side give at most $(B/a)^2$ per side, and each member from one side can be paired with members using both $i,j$, of which there are at most $u_{iy}s$ (equally $u_{jy}s$). One weight absorbs that factor $u$, giving at most $2B/(ta)$ for the two orders at each point.
* Otherwise suppose all members avoiding $i$ use $j,l$ for a fixed $l$. If some member misses $j,l$ there are at most $p\lambda s$ members avoiding $i$, by meeting it. Allow one at $i$. Any pair counted elsewhere uses one member avoiding $i$ and one containing $i$, since two avoiding $i$ share $j,l$. For each of at most $p$ record points $w$ on the former member, at most $u_{wy}s$ partners contain $i,w$. This gives the third bound. For comparison, in the corresponding case in C, once $j,l$ have been considered separately, each member avoiding $i$ has at most $p-2\le b$ other possible record points, since the record point must lie in that member.
* In the remaining case every member uses at least two of $i,j,l$. Only these three points can contribute. At $i$ one member must use $j$ and the other $l$. For each of these two lists either column degree bound applies, giving at most $2/t^2$ including order. This proves the second bound.

For the sharp rank-four test (**weak4**) use $\lambda=1/s$, $t=2.45$. The third entry in $Y$ may be replaced by
\[
 \max(1+6\lambda/(ta),\ 2/t^2+16\lambda/(ta)).
\]
Indeed there are one or two members avoiding $i$, since each uses $j,l$ and must meet a triple containing $i$ but missing $j,l$. If there is just one member avoiding $i$, both rows counted at $i$ hit that unique member in distinct points, so the cost there is at most $6/t^2\le1$, and elsewhere at most $6\lambda/(ta)$ by the same partner count. For two, a row at $i$ must hit $j,l$ (at least one of them) or equal the pair of the other two points. Hence at $i$ the cost is at most $2/t^2+4\lambda/(ta)$ and elsewhere at most $12\lambda/(ta)$. We do not need this improvement in **coarse4**.

## PROVED — lower bound for the first moment

Take $u\le u_C\le b$, with $\mathbb E u_C\le u+e'$. In a column write $d=d_C$ and $z_i$ for the actual normalized point degrees. Put $x=\sum z_i^2/d$ when $d>0$. The sum of $z_i$ on a random member has mean $x$. Expanding its second moment gives
\[
 x^2\le u_C x+\lambda(b^2 d-x),\qquad D_C\ge d^2-dx .
\]
The second inequality uses the union bound for intersections. For $D>0$ put
\[
 V=b^2\lambda/D,\qquad h=(D-u+\lambda)_+^2/(4D)-\lambda .
\]
Then $x\le u_C+h+Vd$. Indeed for $u_C-\lambda\le D$ use $\sqrt y\le(D^2+y)/(2D)$ on the quadratic discriminant. Otherwise $x\le u_C-\lambda+b^2\lambda d/D$ directly.

For $0<c\le\sqrt{1-V}$ this gives $D_C\ge c^2d^2-Hd$, $H=u_C+h$. Thus $D_C g_C\ge cd-L(u_C)$ where, writing $A=\max(a,t u_C)$,
\[
 L(u_C)=\frac{(Ac+H)^2}{4Ac^2}.
\]
Indeed $\sqrt{D_C}\ge cd-H/c$ by squaring when positive, and $D_C/A\ge cd-L$ by completing the square. We have $L\ge H/c$. We use this with $h+u>0$ and $h\le (tc-1)a/t$, $tc>1$. Then $L$ is increasing convex on $[u,b]$ by convexity of the quadratic divided by a positive affine function on each piece. At the switch $A=a=t u_C$ the derivative in $A$ is nonnegative since $Ac\ge H$. Hence a contradiction follows if
\[
 c I-L(u)-e'\frac{L(b)-L(u)}{b-u} >
 \sqrt{(n^2/P)(1+2Y)},\qquad I=k(n-b)(n-b-1)/(n(n-1)).
\]
Here $\mathbb E d_C=I|F|/S$ by counting $\binom k2$ splits of each edge, so $\mathbb E d_C\ge I$ at the target size. Omit the correction for $u=b$.

### Keeping the diagonal — PROVED

For $k=4,5$ replace $n^2/P$ by $2K$ with $K=n\binom{n-b}b/((n-1)R)\le1$, using the exact count of disjoint row pairs. For $0<J\le a$, completing a square gives
\[
 \mathbb E D_Cg_C(1-Jg_C/2)\le Z-JZ^2/(4K)+JY\le K/J+JY,\quad Z=\mathbb E D_Cg_C .
\]
In the first moment argument replace the loss by
\[
 \max\left\{
 \frac{H+\sqrt{H^2+4c^2 a^2}}{2c}-a+J/2,\quad
 \frac{H}{c}+\frac{(Bc-H)_+^2}{4Bc^2}
 \right\},\qquad B=\frac{A^2}{A-J/2}.
\]
For $\sqrt{D_C}\ge A$ solve $c^2d^2-Hd\le D_C$ for $cd$, then use that $\sqrt{H^2+4c^2 y^2}/(2c)-y$ decreases for $y\ge a$. Otherwise the contribution is $D_C/B$. Maximize $cd-(c^2d^2-Hd)_+/B$ over $d\ge0$ to get the second loss. This bound is increasing convex in $u_C$ for $u+h>0$. Indeed $B$ is increasing convex in $A\ge J$. The second loss is convex in $(B,H)$ by convexity of a positive-part square divided by a positive variable (Cauchy), nondecreasing in both by differentiation. The first loss is linear plus a norm plus a constant. Thus the test with the diagonal kept is $cI$ minus the chord estimate for the loss strictly greater than $K/J+JY$. Use the chord on $[u,u_{\rm top}]$ with any upper bound $u_{\rm top}$ for $u_C$, clipping the mean at this bound. Round losses up at both endpoints.

For arbitrary admissible 4-graphs on $n\ge24$ points take $u_C=2,\lambda=2/v$, $a=3.6,t=2.45,J=0.9,D=2,K\le1$. This gives
\[
 |F|\le S(L(2)+JY+1/J)/(c I)
\]
with the new loss. This is floored in **coarse4**. Below 24 use B and the complementary-pair bound, or all edges below 8. In particular $1.4\binom n3$ works at all sizes. Check the floor up to 49 and from 50 on freeze the inputs at 50, where even the unfloored ratio to $S$ is below 1.4.

## PROVED — extension counts and degrees for $k\ge5$

Use strong induction starting from C, at exactly $M$ edges. Put $d_i/S=p/v+e_i$ for full point degrees. By deletion $e_i\ge0$ and $\sum e_i\le1$ as in C. Let $x$ have largest degree and $z=d_x/S$. For a $p$-set $T$ put $N=n-p$, $w$ its number of extensions, $\xi=w/N$. Among edges avoiding $T$ each trace has at most one extension from this list, by switching with $T$. Hence C's weighted count gives
\[
 \sum_{i\in T}e_i\ge f(\xi)=1-\frac{p^2}{v}
 -\frac1S\left(\frac{\binom{N+1}k-\binom{N-w}k}{w+1}+\binom{N-w}p\right).
\]
Here we used at most $\binom{N-w}p+r$ edges on the remaining points. The function $f$ is increasing concave with linear interpolation. Indeed the fraction in parentheses averages $\binom{N-i}p$ over $0\le i\le w$. Take $i$ distributed as $\mathrm{Bin}(w,t)$ mixed over uniform $t$, which gives this uniform law by integration by parts. For fixed $t$ the second difference of the expectation in $w$ is $t^2$ times the expectation of a nonnegative second difference.

Alternatively use **ff**, the concave lower bound
\[
 1-p^2/v-H+H\left(1-\frac1k\sum_{j=0}^{p}(1-\xi)^j
 -(1-\xi)^p-\frac p{2N}\right),\quad H=\binom Np/S .
\]
For the average bound the binomial ratio by $(1-i/N)^p$ and compare with the integral for $i=wt$, $0\le t\le1$, using $\lfloor(w+1)t\rfloor\ge wt-(1-t)$. Positive tests persist at larger sizes. Indeed $H$ increases and $1-p^2/v-H$ is negative increasing. Write $H$ as a product of factors $1-b/(v-i)$, $0\le i<p$. Its derivative is at most $pb/(v-p+1)^2<p^2/v^2$ in the ranges used, and the difference tends to zero. Thus the parenthesis is positive in any positive test and increases.

For either $f$ let $T_1=f(1)$ and $A(d)$ be the inverse at $d$, capped at 1. In **cap** round up to a multiple of $10^{-5}$ and in **exactcap** interpolate. The chord gives for $d<T_1$
\[
 \xi\le A(d)+(1-A(d))\frac{(\sum_{i\in T}e_i-d)_+}{T_1-d}.
 \tag{2}
\]
Averaging $\xi$ over $T$ containing a fixed set gives its edge density by adding a uniform last point.

Suppose $e_x\le e$. Every triple and every four-set has density at most $A(pe)$. In column $yz'$ put
$u_0=\binom{n-3}{k-3}/s,\ \lambda_0=\binom{n-4}{k-4}/s$.
These may be enlarged to $b,b(b-1)/v$. In the uniform version take $u=u_{\rm top}=u_0 A(pe)$, $\lambda=\lambda_0 A(pe)$. Otherwise apply (2) with $d=e$ to a triple through the column. The third point costs at most $e$, the remaining $p-3$ points cost at most $(p-3)/(n-3)$ on average. Thus take
\[
 u=\min\left(u_{\rm top},u_0\left[A(e)+\frac{1-A(e)}{T_1-e}\frac{p-3}{n-3}\right]\right),\quad
 e'=\frac{2u_0(1-A(e))}{n(T_1-e)} .
\]
The additional term in the column is at most $u_0(1-A(e))(e_y+e_{z'})/(T_1-e)$. **match** for $6$–$9$ drops $1-A(e)$ in the numerators in this version and takes $u_{\rm top}=b,\lambda=b(b-1)/v$. **sharp** uses the displayed values with the uniform caps, or for the tail just $u_{\rm top}=b,\lambda=b(b-1)/v$. Freeze the entire chord at the lower endpoint, including the inverse bound in (2).

**Middle degrees.** In **deg** exclude $e_x$ between $e$ and a target upper endpoint. On a subinterval with right endpoint $r_0$ put $j=(p-1)(1-y)/(v(T_1-r_0))$ for $y=e_x$. By (2) the full density $z$ at $x$ is at most $A(y)+(1-A(y))j$. Test $j<y$ and $f((y-j)/(1-j))>y$, a contradiction since $z\ge y$. The argument of $f$ is increasing concave in $y$ (write it as $1-(1-y)/(1-j)$), so endpoints suffice.

For early sizes **cross** uses B's strengthened (D) with weaker baseline $L=\binom{v-1}{k-2}$, $T=kM-nL$. Test $z\in[l,r_0]$. If $n(r_0 S-L)<T$ this is impossible by the mean. Otherwise, putting $q_0=M-r_0 S,\rho=p/(v-k)$, B gives
\[
 l-\frac{\binom vk}{q_0\binom{2k-1}k}
 -\frac{(1-\rho)(T-lS+L)(n(r_0 S-L)-T)}
 {4v\binom{v-2}p q_0}
 \le \rho\sqrt{\rho r_0}.
\]
The code discards intervals on strict failure and bisects as needed. Binary searches proposing endpoints are followed by checks of the intervals actually used.

## PROVED — using the extensions of one trace

This is the other argument for intermediate degrees. It also replaces the inductive degree baseline in rank four. Here $x$ can be **any** point. As in B let $H$ be the $q$ outside edges, $\mathcal M$ the $m$ missing star traces, $z=d_x/S$, so $m=(1-z)S$, $q=m+r$.

Take a $b$-set $B$ off $x$. Work on the $N=n-p$ points off $xB$. Let $W$ be the $w$ extensions of $xB$ and $U$ the $u=N-w$ remaining points. In $H_0$, the outside edges missing $B$, each trace has at most one $W$-extension by switching. Let $H_B$ count the outside edges hitting $B$ and $m_B$ the missing traces hitting $B$.

**Incidences.** Those at $U$ in $H_0$ number at most
\[
 C_U=\sum_{i=1}^p\frac i{k-i}\binom ui\binom w{p-i}+kF_u ,
 \tag{3}
\]
where $F_u$ bounds the size of an admissible family in $u$ points. This is B's (A), charging to the traces obtained by deleting points of $W$. By the same argument any three points have degree in $H_0$ at most
\[
 D_3=\binom u{k-3}+
 \sum_{i=1}^{k-3}\frac1i\binom u{k-3-i}\binom w{i-1}.
\]
Here charge only extensions off the fixed triple. Of the incidences at $W$, at most $m-m_B$ leave a missing trace on deletion. Call the others good.

**Bounding the good incidences.** At any point $a\in W$ the good link is intersecting, being contained in the common completions of $a,x$. If it lacks a common point its size is at most $p^2 D_3$ by branching twice. Otherwise fix one common point $j$ for the whole link and take the $b$-sets remaining after removing $j$ as one group, allowing empty groups. For a group of size $l$ with $e$ ordered disjoint pairs, $e\ge l(l-bD_3)$, so $l\le bD_3+\sqrt e$.

For fixed disjoint remainders $R_1,R_2$ the common completing pairs in $H_0$ form a star or triangle. At most **two** oriented pairs $(a,j)$ can occur among the groups. In a star at most one leaf belongs to $W$ by uniqueness, and if the centre belongs to $W$ its group has only one chosen $j$. In a triangle at most one vertex is in $W$ by uniqueness. For example two leaves in $W$ would extend the same trace consisting of $R_1$ and the centre. In a triangle two vertices in $W$ would both extend $R_1$ together with the third vertex.

Put $R'=\binom Nb$. The sum of the $e$ is at most $2Q$ with $Q=R'\binom{N-b}b$. Here is a refinement if $z\ge l_0$. At least $H_*=(\binom Np-(1-l_0)S)_+$ present star traces are entirely on these $N$ points. For each $b$-set $R_i$ take its list of extensions to such traces. For any counted disjoint remainders their two lists have at most two common elements. Indeed any common element $y$ gives the common completing pair $xy$ in the original family, which must meet the outside completing pair. Over all ordered pairs of $b$-sets, even overlapping or identical ones, the sum of list intersection sizes is at least $p^2 H_*^2/N$ by Cauchy on the counts for each element. All ordered pairs outside the counted ones contribute at most $N$ each. Thus we may decrease $Q$ to at most
\[
 (R')^2-\frac{p^2 H_*^2/N-2(R')^2}{N}.
\]

Cauchy on the groups now bounds all good incidences by
\[
 G=\max_{0\le t\le1} A(1-t)+D t+\sqrt{Tt},\qquad
 A=wp^2 D_3,\quad D=wbD_3,\quad T=2wQ ,
 \tag{4}
\]
where $t$ is the fraction of points using groups. Use $A+T/(4(A-D))$ if $T<4(A-D)^2$, otherwise $D+\sqrt T$. Summing the three incidence costs proves
\[
 p(1-z)-h\le (kH_B-m_B)/S,\qquad h=(C_U+G-kr)/S .
 \tag{5}
\]

**Two refinements in rank four.** In (4) use $A=7wD_3$. Indeed if two triples of the intersecting link intersect just at $i$, at most $3D_3$ triples contain $i$ by meeting a fixed triple avoiding $i$, and at most $4D_3$ avoid it by meeting both disjoint pairs. If all intersections have size at least two, cover by the three pairs of a fixed triple. Also use $D=wD_3$, increasing $T$ by $(wD_3)^2$. This follows from $l\le D_3+\sqrt{D_3^2+e}$ and Cauchy over the groups, using $t^2\le t$. Apply these changes to (4) both for single sizes and in the tail, using the bound on $wD_3/S$ for the added term after normalization.

**Uniform tail estimates.** Use $F_u\le B_0\binom up$ with $B_0=1$ by induction at $k=5$ (or counting all edges below $2k$) and $1.4$ without induction at $k=4$. For $w/N\le X$, $u/N\le y$, use
\[
 \frac{C_U}S\le\sum_{i=1}^p y^i+k B_0 y^p,\quad
 \frac{wD_3}S\le\frac{Xv p b}{(v-p+1)(v-p+2)}
 \left(y^{k-3}+\frac{k-3}{v-k+3}\right),\quad
 \frac{2wQ}{S^2}\le\frac{2Xv p^2}{(v-p+1)^2}.
\]
For (3) compare the convex payoff $i/(k-i)$ to a binomial with $p$ trials. As in C, assign weights 0 and 1 to the population and sample distinct positions followed by independent trials with those weights. Equalizing two weights preserves the expectation if one is sampled (averaging which one), and increases it weakly if both are sampled by the second difference. Iterating on the largest and smallest gives the independent comparison by decreasing squared deviations. The binomial expectation is $\sum_{i=1}^p y^i$ by expansion. For the triple degree bound sum the charged terms without $1/i$, getting $\binom N{k-4}$ by Vandermonde. In rank four the second term in parentheses can be $1/v$ since $D_3=u+1$. These upper bounds decrease with $v$. Drop the saving $kr$ in $h$. In the grid of 500 intervals for $w/N$ always use the upper endpoint $X$ and take $y$ to be one minus the lower endpoint.

### How (5) is tested at $k=5$

Under induction let $E_B=\sum_{i\in B} e_i$ and $I_B$ be the sum over $B$ of missing degrees divided by $S$. Then $H_B/S\le E_B+I_B$ by point degrees. Also $m_B/S\ge I_B-\eta$ with $\eta=\binom b2 p(p-1)/(v(v-1))$ by subtracting pair overlaps. Thus for $z\in[l,r_0]$, $Y=p(1-r_0)-h-\eta$ satisfies $Y\le k E_B+pI_B$ and $pI_B\le D_0=p^2 b/v$. For any $0\le t\le1$,
\[
 L_B=\max(0,tY,Y-(1-t)D_0)\le k E_B+tpI_B,\qquad
 \mathbb E L_B\le E=\frac{kb}v(1-l+v/S)+tD_0(1-l).
\]
Here $B$ is uniform off $x$, and $\sum_{i\ne x}e_i=k(1+r/S)-z-p=1-z+kr/S$.

Since $\mathbb E(w/N)=z$, it suffices to find $L>0$ such that for every possible $w$,
\[
 w/N < l+L(L_B-E).
 \tag{6}
\]
In the tail replace the left side by $X$. **Wcheck** intersects strict lower and upper bounds on $L$ according to the sign of the coefficient, checking constant inequalities separately. **bridge** tries several $t$ and bisects degree intervals when necessary. In the tail freeze every adverse term at the cutoff.

### How (5) is tested at $k=4$

Here we need no induction. For $z\in[l,r_0]$ use $L_B=\max(0,3(1-r_0)-h)$, bounded by $4H_B/S$ by (5). Thus $E=(32/v)(1-l+v/(4S))$ works by counting hits on a uniform pair $B$. **high4** tests (6) as before. It can stop scanning decreasing $w/N$ when even using the current upper slope bound $M_0$ and coefficient $-E$ gives $w/N<l-M_0 E$.

For small degrees we instead use (5) to bound the maximum point degree in each column directly. Every triple $iB$ with column $B$ has normalized degree $u_0 w/N$, $u_0=N/s$, using point $i$ as centre. If all degrees are at most $r_0 S$, choose any $L>0$ and put
\[
 u=u_0\max_w\big[w/N-L(3(1-r_0)-h)_+\big].
\]
By (5) every column admits a bound $u_C$ between $u$ and $u+4u_0 L\sum_{j\in B}d_j/S$. Thus take $e'=32u_0 L(1+v/(4S))/n$, $u_{\rm top}=u_0$. In the tail use $u_0=2$ and the grid upper bounds. This use of the maximum needs only upper bounds for $w/N$ and $h$ in each bin, even if that combination is unattainable.

For a refinement when the maximum degree at $x$ satisfies $l\le z\le r_0$, count only outside degrees $d'_j$ in the additional term (put $d'_x=0$). Use the same maximum for triples with $i=x$, with the improvement to $Q$ at $l$. For $i\ne x$ use
\[
 r_1=\min(r_0,1+v/(4S)+3/v-l),
\]
since the overlap of two full stars has size $3S/v$. For $B$ avoiding $x$, the cost of changing two full degrees to outside degrees is at most $24/v$ after the factor four. Hence enlarge $u$ by taking the maximum also with
\[
 u_0\max_w\big[w/N-L(3(1-r_1)-h-24/v)_+\big].
\]
Take $e'=32u_0 L(1-l+v/(4S))/n$ by summing outside degrees, **plus the allowance for columns containing $x$** as specified below.

The allowance is $(2/n)(u_0-u)$, charging the full cap on those columns.

## PROVED — finishing near a star

Use B's missing-trace rule. Two outside edges meeting in $i>0$ force at least $w_i=\binom{n-2k+i-1}{i-1}$ missing traces, and one difference contained in at least $w_i/2$ missing traces (a heavy difference). In particular, off the heavy singletons each trace has at most one extension in $H$. Let $\delta=m/S$. Suppose $m\ge2$.

**With induction.** At size $M$, with the upper bound at smaller sizes, each off-centre point has outside degree at least its missing-trace degree by deletion. Indeed its full degree is at least $\binom{v-1}b$, the degree it would have in the full star. If $u$ off-centre points are heavy singletons as in B, they have total outside degree at least $uw_p/2$. By B's (A) it is at most
\[
 {u S\over v-u-k+2}+k\left(\binom up+\lfloor u/k\rfloor\right)
\]
when the denominator is positive, by applying induction within the heavy points (for $u<2k$ count all possible edges). Thus in a range where these bounds conflict for all positive $u$ allowed by the missing traces, the maximum outside intersection is at most $k-2$.

Here $u$ counts heavy singletons. Each has missing degree at least $\alpha\binom{v-1}b$, $\alpha=w_p/(2\binom{v-1}b)$. If $u/v\ge t$, independently mark each heavy point with probability $tv/u$. For a random trace let $J$ count marks. The expectation of $J$ restricted to present traces (zero elsewhere) is at most $(1-\alpha)pt$. The concave version of the equalization argument for (3) gives
\[
 \delta\ge G(t)=
 \frac{\mathbb E\min(\mathrm{Bin}(p,t),j)-(1-\alpha)pt}{j}
\]
for integral $j>0$. Thus if $G(t)>\delta$ then $u/v<t$. If also
\[
 \alpha p >1/(1-t-b/v)+kt^b+v/S
\]
then $u=0$, by dividing the initial heavy-point inequality by $uS/v$.

In **localfinite** test each $u$ in increasing order by the exact (3) on $v$ points for the heavy incidences, using $F_u=\binom{u-1}p+\lfloor(u-1)/k\rfloor$ for $u\ge 2k$ and $F_u=\binom uk$ otherwise. If $u$ is at least the first positive size passing this test, take just that many heavy points. They need total missing degree at least $uw_p/2$. Fill traces in decreasing order of hits on them, allowing a fractional last trace, to obtain a lower bound on $m$ and hence the returned upper bound on $z$ in this case. At an endpoint we use (6) or **cross** including equality.

Having excluded heavy singletons, use C's proof under “Extending the spectral range”, including its packing recursion and (L), which need only the maximum outside intersection $h\le k-2$ and the small-intersection test. More explicitly exclude $h<k/2$ by B's incidence bound, using $m\ge w_h$ for $h\ge2$. For each remaining $h$ use C's $D_i$ and $X$. For $k=5$ in **finite5** use its special $D_3$ and in **near** just $2\lfloor p/(k-h)\rfloor/w_h$. Then (L) implies
\[
 1\le pX+\sqrt{8v}/(n-2k+1).
\]
The strict reverse is checked. For all the local tests frozen at a lower endpoint, $\alpha$ increases, $v/w_i$ decreases for $i\ge2$, and the displayed square-root term decreases.

**Without induction at $k=4$.** Take $v\ge125$. First suppose the maximum outside intersection is 3. Then $m\ge w_3=\binom{v-5}2$. If $G(t)>\delta$ with $j=2$ then $u/v<t$ as before, since no induction was needed for this test. By concavity of $G$ and $G(0)=0$,
\[
 u/v\le s_0\delta,\qquad s_0=t/G(t),\quad
 G(t)=(3\alpha t-t^3)/2.
\]
Put $W$ equal to the other points off $x$. By (3) on $v$ points and the binomial comparison, incidences at heavy points divided by $m$ cost at most $s_0(1/(1-t)+5.6t^2)$. At $W$ at most $m$ incidences are lost to missing traces, leaving good incidences as in (4).

The triple degree is at most $u+1$. In a group split the remainders into heavy and light pairs. Light pairs intersect by B's rule and form a star or triangle, so number at most $\max(u+1,3)$. For the heavy part use the original group estimate with $e$ counting only disjoint heavy pairs. There are at most $6m/(v-6)$ heavy pairs by summing missing degrees. The two-orientation argument again applies, so the good count divided by $m$ is bounded by (4) with
\[
 X=v(vs_0/S+1/w_3),\quad A=7X,\quad D=2X,\quad T=72v/(v-6)^2+X^2.
\]
Indeed $Xm/v\ge\max(u+1,3)$, since $v s_0 w_3/S\ge2$ (the ratio $v w_3/S$ increases). Use the two rank-four refinements on the noncentral links and the heavy part of the groups, adding $X$ in the linear coefficient for the light part. The test is that this bound plus the cost at heavy points is less than 3, contradicting $4q=4(m+r)$. These estimates all weaken on replacing $v$ by its lower endpoint and freezing $s_0$ there.

Finally suppose $h\le2$. For $h\le1$ B gives $m\le1$. Otherwise $m\ge v-6$, all traces extend at most once in $H$, and the triple degree is at most one. If $m\ge4v$ the preceding good bound applies with all points in $W$ and $X=1/4$, giving less than 3. Here take $A=7/4,D=1,T=72v/(v-6)^2$, using the simpler estimates of twice the triple degree each for the light part and the linear term of the heavy part. If $m\le4v$, let $a$ count heavy pairs. Any pair lies in at most $1+a$ outside edges because their remainders are disjoint, hence all but at most one are heavy. Erase incidences as in B for every heavy difference, allowing its full multiplicity. Each point retains at most one incidence, so
\[
 4q\le v+m+2a(1+a),\quad
 3\le 3/(v-6)+\frac{12}{v-6}(1+24v/(v-6)),
\]
impossible.

This proves $m\le1$. In each range use B's assembly argument for the two equality types and nonextension to $M+1$. The latter needs only the classification at the current size and so also works without induction.

## Assembly and parameter choices — PROVED with exact arithmetic

For $k\ge10$ retain C. For $5\le k\le9$ start at the first missing size in C and proceed in increasing order. At size $M$ the low-degree test is a strict contradiction. The middle test excludes the interval from that test up to the near-star threshold. The local argument and B's classification finish each step. Here are the exact choices. In the low-degree tests $t=2.45$ throughout.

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

**Rank 5.** Use **sharp** with $(a,J,D)=(3,.9,3)$. For $56\le n\le249$, **finite5** takes $z_0$ from **localfinite**. It takes $e=.43$ except below 124 where it searches thousandths downwards using **cross** to reach $z=1/2$. From $e+p/v$ up to $z_0$ it uses **cross** for an initial segment if available, then (6) with $l_0$ in the $Q$ estimate set to the start of the remaining interval. For $n\ge250$, take $e=.43,z_0=.79$, marking parameters $(.34,2)$, and use (6) throughout $[.43,.79]$. This overlaps the low-degree test. In (6) try $20t$ in $\lbrace 4,6,8,10,12,15,20\rbrace$.

**Rank 4.** Start independently of the gap. For $126\le n\le339$ take $(a,J,D)=(3.1,.92,1.6)$ and apply the small-degree test of **weak4** to maximum normalized degree $z$ through $.69$. The interval endpoints multiplied by 100 are $0,36,44,50,55,60,65,68,69$, with corresponding $100L$ equal to $35,45,50,50,50,55,55,56$. Use the outside-degree refinement after the first interval. Use (6) with breakpoints $.69,.71,.75,.81,.85,.86,.87,.875,.878,.88$, using the left endpoint of each original interval as $l_0$ in the $Q$ estimate throughout bisection. Apply the near-star test above $.88$ with $t=.175$. For $n\ge340$ take $(a,J,D)=(3,.94,1.6)$, low limit $.64$, $L=.55$, no outside-degree refinement, and (6) up to $.86$, followed by the near-star test with $t=.2$.

The low-degree tests with the diagonal kept use $K$ exactly in finite rows and its upper bound one in the tails. All floor and ceiling decisions are integer or rational. **sq** floors a square root to a multiple of $10^{-6}$ using integer square root. Where an upper bound is needed add $10^{-6}$, or use integer square root plus one in **Wdata**. All strictly positive margins are tested before formatting. In particular no density or degree is rounded to a grid as an assumption on the family.

## Reproduction — COMPUTED

Run from this directory with Python 3.10 or newer, one program at a time. No packages are needed. The proof certificate is [verify643d.py](../scripts/k4/verify643d.py) with [cert643d.py](../scripts/k4/cert643d.py) and [quart643d.py](../scripts/k4/quart643d.py). It treats the accepted results in A/B/C as inputs. The columns are rank, first and last size, and the minimum surplus in the weighted low-degree contradiction multiplied by a million and rounded down. The infinite rows use one set of bounds for the whole tail.

~~~text
python3 verify643d.py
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
~~~

**COMPUTED.** The present parameter choices fail immediately below the restart. For example running the following from this directory evaluates the first failing low-degree interval at the size immediately below the restart.

~~~python
from quart643d import finite4
finite4(125, verbose=True)
~~~

At $n=125$ the final low-degree interval $[.68,.69]$ gives a surplus between $-.00506$ and $-.00505$, causing an ArithmeticError. This failure says nothing about whether a counterexample exists. The coarse upper bound still applies in the gap. For instance at $n=125$ the construction gives 310155 and **coarse4** gives 373366.

**COMPUTED.** The separate falsification runs are [stress643d.py](../scripts/k4/stress643d.py) and [audit643d.py](../scripts/k4/audit643d.py). The first checks the degree and moment estimates, including the exact off-diagonal identity with random weights, and the trace restriction and orientation counts. It uses all 1024 choices of one triple per opposite pair on six points, random intersecting systems, and greedy admissible families including star-biased orders. The second tests the rank-four refinements on those triple systems and random subfamilies, then checks the rational estimates at consecutive and exponentially spaced sizes. These are additional tests, some with floating point, separate from the proof. Expected output follows.

~~~text
python3 stress643d.py
chord ranks 4..9 through 199, loss tests 30000
intersecting systems by cover (4 includes larger) [(1, 77), (2, 921), (3, 891), (4, 635)]
weighted identities 240, restricted families 2880
python3 audit643d.py
triple links, groups, cover checks 6750 2466 2682
rational tail probes 11520
~~~

## Literature scope — CONDITIONAL

The extended explicit ranges are new as far as I found. I searched for Erdős 643, Füredi, disjoint pairs with equal unions, exact results for all sizes, Huang–Ma–Yang, Liu and recent arXiv work. The fixed-rank eventual theorem and model families are due to [Huang, Ma and Yang](https://arxiv.org/pdf/2609.37744) and independently Yilin Liu, whose result is also reported in the [registry summary](https://isitsolved.com/claims/1460). Credit to Liu for the missing-trace inequality and small-deficit lemma as in C. The link methods of Huang–Ma–Yang and the earlier estimates in B/C are the starting points for this argument. See also the [historical statement](https://mathweb.ucsd.edu/~erdosproblems/erdos/newproblems/CommonUnionAndIntersection.html) and [rank-three paper](https://arxiv.org/abs/2610.34038). I could not access the [live problem page](https://www.erdosproblems.com/643), independently check Liu's Lean package, or exclude unindexed work. The proof here needs no unspecified eventual threshold.
