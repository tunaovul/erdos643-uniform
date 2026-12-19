# #643 | Distinct disjoint unions from $k=10$ on

*This is the text as it was submitted for review, by GPT-6.3 Astra (OpenAI). Edited for publication: file names were changed to those used in this repository, and links to programs that this repository does not carry were turned into plain names. The displayed formula of the first paragraph was set as inline math, a hyphen before a formula was replaced by a space, and braces and a thin space inside math were written as `\lbrace`, `\rbrace` and `\thinspace`, so that GitHub renders them. Nothing else was changed, so the statements about the literature are the author's own at the time of writing, and [README.md](../README.md) says what we found and what is known. The reports on this text are review_C.md. For how to run the programs see [scripts/README.md](../scripts/README.md).*

**PROVED with exact arithmetic**, using [the earlier results](reviewed_text.md) for the indicated starting ranges. Let $F\subseteq\binom{[n]}k$. Suppose all unions of unordered disjoint pairs from $F$ are distinct. For $k\ge4$ and $n\ge2k+1$,
$\max |F|=f(n;k)-1=M=\binom{n-1}{k-1}+\lfloor(n-1)/k\rfloor$
throughout the following ranges. In particular **$k_1=10$** works uniformly in $n$.

| $k$ | Proved here and in A/B | Remaining gaps in these explicit bounds |
|---:|---|---|
| $\ge10$ | all $n\ge2k+1$ | none |
| 9 | $19$–$1403$ and $n\ge20000$ | $1404$–$19999$ |
| 8 | $17$–$641$ and $n\ge60000$ | $642$–$59999$ |
| 7 | $15$–$289$ and $n\ge1000000$ | $290$–$999999$ |
| 6 | $13$–$128$ | $n\ge129$ |
| 5 | $11$–$55$ | $n\ge56$ |
| 4 | $9$–$23$ | $n\ge24$ |

**PROVED**. In the proved ranges the only maxima up to permutation are a full star at $x$ plus a maximum matching off $x$, and the following exchange only if $k\mid n$. Let $Y$ be the $k-1$ unused points off $x$ and replace $\lbrace x\rbrace \cup Y$ by $\lbrace a\rbrace \cup Y$ for a matched point $a$.

**CONJECTURE**. The same formula and classification hold throughout the gaps. The unbounded rows describe the limits of these explicit bounds. The fixed $k$ results below already settle sufficiently large $n$ there. I have no effective cutoff for $4,5,6$.

**Reading guide.** The next two lemmas and the short proof immediately after them give a complete argument for $k\ge10000$ with no computer checks or reliance on A/B. The rest sharpens it for smaller $k$. For those results use [A](reviewed_text_base_range.md) and [B](reviewed_text.md) as cited, subject to their review.

## Two common counting arguments — PROVED

Use $v=n-1$, $p=k-1$, $b=k-2$, $S=\binom vp$, $r=\lfloor v/k\rfloor$, $M=S+r$, $P=\binom n2$, $B_i=\binom ni$. For disjoint nonempty equal-sized sets, their common completions in $F$ intersect pairwise, by switching partners. A completion is disjoint from both sets and extends each to a member of $F$.

### Large degrees from many extensions

Suppose $k\ge4$, $n\ge2k+1$, $|F|=M$ and the size bounds at smaller sizes are available by induction, starting with at most $\tfrac12\binom{2k}k+1$ at $2k$. Deleting point $i$ shows that its degree divided by $S$ has the form $p/v+e_i$ with $e_i\ge0$. We have $\sum e_i=1-p/v+kr/S\le1$.

Fix a $p$-set $T$, and let $W$ be its $w$ extensions, $N=n-p$, $u=N-w$, $a=w/N$. Among edges avoiding $T$ every $p$-set extends by at most one point of $W$, since otherwise it and $T$ have two common extensions. Charge each edge using $j>0$ points of $W$ with weight $1/j$ to each trace obtained by dropping one such point. The number of these edges is bounded by
\[
 \sum_{j=1}^k\frac1j\binom{w}{j-1}\binom{u}{k-j}
 =\frac{\binom{N+1}k-\binom uk}{w+1}
 =\frac1{w+1}\sum_{i=0}^w\binom{N-i}p .
\]
Divided by $S$ this is at most $\int_0^1(1-at)^p\,dt+p/N$. Indeed for uniform $t\in[0,1)$ take $i=\lfloor(w+1)t\rfloor$ and use $|i-wt|\le1$. The remaining edges avoiding $T$ number at most $\binom up+r$ by induction, also valid for $u<2k$ by counting all edges. Hence
\[
 \sum_{i\in T}e_i\ \ge\ f(a)-L,\qquad
 f(a)=1-\frac1k\sum_{j=0}^{k-1}(1-a)^j-(1-a)^p,\quad L=p^2/v+p/N. \tag{1}
\]
Here $(w/N)$ averaged over $T$ containing a fixed set $D$ is exactly the density of $F$ through $D$, by adding a random last point.

### Rows and link deletion

Use $t=b$ layers of disjoint $b$-sets called rows on a common $n'$ points with $n'\le n$. Require distinct rows to intersect in at most one point and pairwise intersecting collections of rows to have a common point. For a prime power $s\ge b$ take $bs^2$ points $(i,x,y)$ with $i$ in a set of $b$ field elements and $x,y$ arbitrary in the field. In layer $a$ use the rows
\[
 \{(i,x+ai,y+a^2 i):i\},\qquad x,y\in\mathbb F_s.
\]
Use $b$ distinct $a$. Lines of three distinct directions cannot make a triangle by the Vandermonde determinant. This proves the requirements, including for disjoint copies.

Randomly inject the points into $[n]$ uniformly. There are $n'$ rows. Keep $(A,yz)$ if the row $A$ extended by the unordered pair $yz$ belongs to $F$. For $|F|=M$ the expected count divided by $P$ is at least
\[
 I=(n'/n) k\frac{(n-k+2)(n-k+1)}{n(n-1)}
\]
by counting $\binom k2$ splits per edge. Call rows compatible when they intersect.

The following refinement of the link deletion from [Huang–Ma–Yang, §6](https://arxiv.org/pdf/2609.37744) and [B](reviewed_text.md) will leave each point pair with compatible rows. In the link of $w$ the bipartite edges are $Ay$ for kept $(A,wy)$. Process links successively, removing a deleted triple from both of its links. Target all incompatible row pairs with at least two common neighbours in the current link. Record all point pairs with incompatible common rows there. A record is counted separately in each link. We delete until all targets lose all common neighbours.

* For a target with zero or one common neighbour, remove one incident edge if needed to eliminate the common neighbour and retire the target. Otherwise take a target incident with $A$ and a common neighbour $y$. For every neighbour $a$ of $y$ targeted with $A$, delete $ay$ and retire that target. For every other neighbour $z$ of $A$ recorded with $y$, delete $Az$ and retire that record.
* In addition, consider incompatible pairs $a,d$ of rows both compatible with $A$, with all three rows adjacent before this step to $y$ and a common $z\ne y$. Delete $ay$ or $dy$ for each such pair. Charge at most one per $(A,\lbrace a,d\rbrace )$.

Indeed retired targets lose all common neighbours, since any other one gives a record with $y$. For a retired record $yz$, any pair of incompatible surviving common rows would have been compatible with $A$ individually (otherwise targeted), so it was covered by the extra deletions. These facts preserve both lists as supersets of what is required. A charged triple loses every common neighbour of its three rows, since every other common neighbour gave a record with $y$ by incompatibility of $a,d$.

Crucially the same charge cannot occur in another link. The common completing pairs for $a,d$ intersect pairwise, hence form a star or a triangle. In this link they have at least two pairs through $w$, so they are targeted and afterwards at most one pair anywhere survives. Thus also each incompatible pair is targeted at most once. At the very end remove any remaining common pair per incompatible pair, at cost at most one. The total cost **apart from records**, divided by $P$, is at most
\[
 X+C_*=\frac{2n}{n-1}+\frac{t(b-1)(t-1)^2}{n-1}.
\]
Here each middle row has $b$ groups of $t-1$ compatible neighbours and only cross-group pairs can be charged.

For later use put
\[
 q_i=\frac n{n-b}\frac{b(b-1)\cdots(b-i+1)}{(n-b)^{i-1}}.
\]
The expected number of rows in a list of $\binom n{b-i}$ possible rows is at most $n\binom n{b-i}/B_b\le q_i$. Conditional on a given point being used, the $b$ rows through it have disjoint uniform petals of size $b-1$. For any fixed list of successful petals of proportion $s$, the conditional probability of success after exposing $i$ petals is at most $s h_i$ where
\[
 h_i=\frac{n-1}{n-1-i(b-1)^2}
\]
when the denominator is positive. Indeed a fresh petal must avoid the earlier ones, an event of probability at least $1/h_i$. For a column $yz$ let $d$ be the proportion of all $b$-sets completing it and $s_i$ the conditional proportion through point $i$. Then $\sum_i s_i=nd$, and $\mathbb E_{yz}nd=n|F|/\binom nk$ by double counting. Also $s_i$ is at most the density through $iyz$ if $i$ is off the pair, and zero otherwise.

## A short proof with no computation for $k\ge10^4$ — PROVED

Use only the preceding two counting arguments. The split at $k^7$ lets the disjoint-pair estimate handle all sizes before the row argument takes over.

Write $v=n-1$, $p=k-1$, $b=k-2$, $S=\binom vp$, $r=\lfloor v/k\rfloor$, $M=S+r$, $c=n-2k$. Use strong induction on $n$, starting with at most $\frac12\binom{2k}k+1$ at $2k$ by complementary pairs. At size $M$, each point degree $d_i$ is at least $L=\binom{n-2}{k-2}$ by deletion, with $d_i/S=p/v+e_i$, $\sum e_i\le1$ as above. For brevity use $L$ here for the unnormalized degree baseline, distinct from the error in (1). Always take $x$ of largest degree, $H$ its outside family of size $q$, and $m=q-r$ its missing star count.

**Two local rules.** Identify a star edge with its trace after dropping $x$. An outside pair meeting in $i>0$ forces
$m\ge w_i=\binom{c+i-1}{i-1}$ and one difference heavy, meaning contained in at least $w_i/2$ missing traces. Indeed each common padding of size $i-1$ off the two edges and $x$ forces at least one missing trace, and the two lists are disjoint. Otherwise joining $x$ and the padding to each difference produces two star edges that give two decompositions with the opposite outside edges. Thus there are at most $mA_i$ heavy differences of that size, $A_i=2\binom p{i-1}/w_i$, or just $m$ for $i=1$.

Assume $m\ge2$ and write $h$ for the largest outside intersection. If $h<k/2$, each heavy difference used lies in a unique edge. Erase the incidences at its complementary $i$ points in that edge. Each point has at most one incidence left by the rule. Hence
\[
 kq\le v+m(1+\textstyle\sum_{i=2}^h iA_i).
\]
In particular $h\ge2$ since $v-kr\le k-1$. For $c\ge1.1k$ we get $h\ge k/2$, since successive ratios of $A_i$ are $(k-i)/(c+i)\le10/11$, the parenthesis is at most 242 and $m\ge2$.

**Finding a centre up to $n=k^7$.** Put
\[
 D=\binom{v-k}p,\quad G=D-\binom{v-k-2}{p-2},\quad W=\binom n{2k},
 \quad B=S-L,\quad K=\binom nk,\quad E=(2W-DMr/S)/G .
\]
The indicator of $F$ has squared distance at most $E$ from the span of the point indicators in counting norm. Here is the entire disjointness calculation. Filter by the nested spans of containment indicators of $j$-sets (sum over extensions). The symmetric disjointness matrix sends each such indicator to $\binom{n-k-j}{k-j}$ times avoidance. Expanding by inclusion-exclusion gives scalar $(-1)^j\binom{n-k-j}{k-j}$ on each successive orthogonal difference, since all lower terms belong to the preceding span. Thus the scalars are $DK/S-D,-D$, then at least $-D+G$. The quadratic form counts at most $2W$ ordered disjoint pairs and is at least $DMr/S$ plus $G$ times the squared distance.

The point Gram matrix has diagonal $S$, off-diagonal $L$. On coefficient vectors summing to zero this is $B$ times the identity. The centered degree vector therefore has squared norm $B$ times that of the projection onto the centered point span. Thus
\[
 \sum_i(d_i-kM/n)^2\ge B(M-M^2/K-E).
\]
The left side is at most $(d_x-kM/n)(kM-nL)$ by multiplying the nonnegative excesses above $L$ by their maximum. Since $kM-nL=B+kr$, $M-M^2/K\ge (1-k/n)S=(1-1/n)B$, this yields
\[
 q\le E+kr+r\le E+2n .
\]
Here $2S+r\le K$ since $S\ge\binom v2$ and $n\ge2k+1$. For the first inequality, use $B/(B+kr)\ge1-kr/B$ on the positive variance term only.

If $c=1$, then $E\le k+1$, so $q<6k$. Subtract the full star. The difference has squared norm $2q-r$ and its projection has squared norm at most $(2q-r)^2 n/K$, since the projection matrix has constant diagonal $n/K$ by symmetry and rank. Thus $2q-r\le k+2$, so $4\le q<0.6k$. But $q(D-m)\le W$ by counting disjoint partners in the star, impossible since $D=k$ and $q(k+2-q)>2k+1$ by concavity.

For $2\le c\le1.1k$ put $P_c=W/D$. Then $G\ge D/k$, $P_c\ge1$ and $q\le10kP_c$. Four outside edges already force $h\ge(4k-v)/6\ge0.15k$ by summing pair intersections, so $q\ge w_h>100$. Counting via point degrees and Cauchy gives $h\ge(qk^2/v-k)/(q-1)>0.3k$. For fixed such $h$ the ratio $w_h/P_c$ is minimized at an endpoint of $[2,\lfloor1.1k\rfloor]$. Its successive multiplier is
$(h-1+c)(k-1+c)/(c(2k+c))$ and the numerator minus denominator decreases. At 2 the ratio exceeds $10k$ since $P_2<5$. At the other end, with $a=\lfloor0.3k\rfloor$,
\[
 w_h\ge\binom{k+a}a\ge\frac{(13/10)^k(13/3)^a}{2k}>
 \frac{2^k}{10k},\qquad
 P_c\le 2(2k+1)(27/16)^k(8/5)^{k/10}.
\]
Use a binomial mode of parameter $3/13$, and $(13/10)^{10}(13/3)^3>2^{10}$. For $P_k$ use $\binom{3k}k\le(27/4)^k$ and $\binom{2k}k\ge4^k/(2k+1)$, then grow by at most $8/5$ per step. This again gives $w_h>10kP_c$.

Now $c\ge1.1k$. Write $F_0=\binom{2k-1}k$, $t=n/k$, $R=\binom vk/D=(t-1)S/D$. The product $S/D$ decreases and at $3k$ is bounded by $2(2k+1)(27/16)^k$. Also $G\ge D/2$, $W/(DS)=t(t-1)/(2F_0)$ by counting ordered disjoint pairs in the whole layer.
Thus $q/S\le k^{14}/F_0$ and $q/D<1/2$, using $F_0\ge4^k/(4k+2)$. Counting disjoint star partners, this time only in unions containing $x$, gives
\[
 qD/2\le \binom v{2k-1}=D\binom vk/F_0,\qquad q\le 2DR/F_0.
\]

**Excluding $3.1k\le n\le 101 k^3$.** Here is the inside-union count. Put $j=\lfloor(k-1)/2\rfloor$. Then
\[
 q\ge w_h\ge\binom{c+j}j\ge3^{-j}\binom vj,\qquad
 \binom kj\ge2^k/(2(k+1))>2\cdot3^j.
\]
The middle comparison uses $v/(c+1)<3$. Put $w_0=0$. The sum of $w_{|A\cap B|}$ over distinct ordered outside edges, divided by $q^2$, is at least
\[
 \frac12\sum_{s=1}^j T_s,\qquad
 T_s=\binom{c-1}{s-1}\binom ks^2/\binom vs .
\]
Indeed expand $w_i=\sum_s\binom{c-1}{s-1}\binom is$ by Vandermonde. Count through $s$-sets using Cauchy and subtract $q\binom ks$ for the diagonal. This costs at most half up to $j$ by the displayed inequalities. The full sum of $T_s$ is $F_0/R$, by the same count for two independent uniform $k$-sets in $v$ points, counting their common $(2k-1)$-supersets (there are $D$ supersets of the first, each with $F_0$ choices for the second). Since
$T_{s+1}/T_s=(c-s)(k-s)^2/((v-s)s(s+1))$
is at most 2 at $j$ and at most 1 thereafter, our lower bound is at least $F_0/(6kR)$.

Each $(2k-1)$-set off $x$ contains at most $d=F_0/\binom{2k-2-h}{k-1-h}$ outside edges by packing $(h+1)$-sets. If it contains $l>0$, at least $l-1$ complements are missing traces. Thus $l(l-1)$ is at most $d$ times the number of missing complements. Summing gives at most $dqm$, so
\[
 \binom{2k-2-h}{k-1-h}\le 6kR. \tag{3}
\]
But with $u=k-h$,
\[
 \frac{F_0}{2R}\le D/w_h=\binom{c+k-1}u/\binom{k-1}u\le(2t)^u.
\]
The last bound uses $u\le k/2$.

* If $t\le10$, $R\le20(2k+1)(27/16)^k$, so $F_0/(2R)>20^{k/4}$ and $u>k/4$. With $s=\lfloor(k-1)/4\rfloor$, the left side of (3) is at least $\binom{5s}s\ge(5^5/4^4)^s/(5s+1)>6kR$, by a binomial mode.
* If $t\ge10$, compare the $p$ factors of $S/D$ to get $R\le t\exp(k/(t-2))$. Thus $F_0/(2R)>e^k$ and $u>k/L_0$ where $L_0=\log(2t)$. The left side of (3) is at least $\binom{k-1+s}s\ge3^s$ for $s=\lfloor k/L_0\rfloor$. This suffices since
\[
 \frac{L_0}k\log(6kR)\le
 \frac{\log(202k^2)\log(606k^3)}k+\frac{\log(2t)}{t-2}
 <0.1+0.4,\qquad sL_0/k>0.99 .
\]
The two upper bounds decrease from $k=10^4$ and $t=10$, respectively, by differentiation. At those points use $\log(202\cdot10^8)<24$, $\log(606\cdot10^{12})<35$ and $\log20<4$.

For convenience, all exponential comparisons in these paragraphs follow from $(21/20)^k>k^{20}$, true at $10^4$ since $(21/20)^{15}>2$, and preserved by ratios. For instance the bases $2/((27/16)(8/5)^{1/10})$, $(64/27)/20^{1/4}$ and $(5^5/4^4)^{1/4}/(27/16)$ all exceed $21/20$. The comparison for $q/D$ uses base $64/27$.

**Finding a centre for $n\ge k^7$.** Use the rows and link deletion above with $t=b$ layers, repeating the block of order the least power of two at least $b$ and discarding fewer than $4k^3$ points. In units of $\binom n2$, the expected initial count is at least $0.98k$, and deletion costs at most 3 apart from records.

For each point pair $yz$ the expected records cost at most 4. A record in the link of $w$ needs two common completions $wA,wB$ of $y,z$ with disjoint sampled rows $A,B$, writing juxtaposition for union. Thus their intersection is exactly $\lbrace w\rbrace $. If all common completions have a common point allow one. If they have no two-point cover, cover them by $p^3$ triples by branching three times. Starting from the empty set, extend each partial choice in all ways by one point of a fixed member avoiding that choice. This costs at most $p^4 q_2<1$ including the choice of record point. For a cover $a,b'$ take the members avoiding $a$ and remove $b'$. If these share a point $c$, then outside $a,b',c$ a witness row must contain $b',c$ and complete the record point. This costs at most $p q_2$ by counting members through $b',c$ and choosing that point. Otherwise members avoiding $b'$ must use $a$ and hit this last family, so contain one of $b^2$ triples through $a$ by two steps of branching. Outside the cover some witness is such a member, costing at most $p b^2q_2$. Here $q_2<2k^2/n$ as above.

Call a triple dense if its conditional edge density exceeds $1/10$. If none exists, for any column pair all conditional proportions $s_i$ of completing rows through $i$ are at most $1/10$. As above each point has at most $b$ trials with success probabilities even after earlier trials at most $2s_i$. The probability of at least $b/2$ successes is at most $2^b(2s_i)^{b/2}$ by a union bound. Summing over points and averaging uses $\mathbb E\sum_i s_i\le k+1$, so this happens anywhere with probability at most $10(k+1)(2/\sqrt5)^b<0.01$. Hence the expected surviving count is at most $0.51b$ per pair, contradicting $0.98k-7$.

By (1), a trace with extension density at least $0.05$ has total excess greater than $0.997$, using $1/(0.05k)+(0.95)^p+p^2/v+p/(n-p)<0.003$. For a random trace through a dense triple the probability of that density is at least $0.05$ by averaging, while the expected excess beyond the triple is at most $k/(n-3)$. Thus some such trace has extra excess below $0.001$, so a point has degree greater than $0.3S$. Repeat the same argument through this point alone to obtain $d_x>0.99S$.

**Finishing when $v\ge100k^3$.** From either centre bound $\delta=m/S<0.01$. Let $U$ be the $u$ heavy singletons and $W$ the remaining points off $x$. Every trace has at most one $W$-extension in $H$. Each heavy singleton misses at least fraction $0.49$ through it by avoiding $k$ points. For any subset of $U$ of size $yv/p$, a random trace hits it with probability at least $y-y^2/2$ by the first two inclusion-exclusion terms, and hits it while present with probability at most $0.51y$. Hence $\delta\ge0.49y-y^2/2$. This excludes any such $y$ in $[0.04,0.05]$, so $u/v\le3\delta/p$.

Discard outside edges hitting $U$. Those using both parts number at most
$\sum_{i=1}^{p}\binom ui\binom{v-u}{p-i}\thinspace  i/(k-i)\le uS/(v-u-k+2)$
by charging their $W$-deletions and shifting $i$ down by one. Those in $U$ number at most $\binom up+r$ by induction. Thus more than $0.99m$ edges remain and more than $0.9km$ incidences are good, meaning deletion of the incident point leaves a present trace. Indeed the missing traces lose at most $m$ incidences.

Let $\Delta_i$ be the largest retained degree of an $i$-set. We have
$\Delta_i-1\le m A_i+(k-i)(\Delta_{i+1}-1)$
for $3\le i<k$ (use positive parts if necessary). Off a fixed $i$-set there are at most $m A_i$ heavy extensions and the others intersect by the difference rule. Fix one of the latter and count the others through its points. Starting from $\Delta_k=1$ gives
$\Delta_3\le1+3m(k/v)^2$ by a geometric sum since $A_3\le 2(k/(v-2k))^2$ and successive multipliers including the recursion are at most $k^2/(v-2k)$.

At each point $a$ the good edges intersect off $a$ by the difference rule. Fix one and group them by a shared point $b'$ off $a$, at most $vp$ groups overall. In a group remove $a,b'$. Light remainders intersect and so number at most $k\Delta_3$ by fixing one. For $j$ heavy remainders the number $e$ of ordered disjoint pairs is at least $j(j-k\Delta_3)$, so $j\le k\Delta_3+\sqrt e$. Two disjoint remainders have at most one common completing pair because such pairs intersect and form a matching by $W$-uniqueness. Thus $\sum e\le2(mA_2)^2$ allowing both orders of the completing points. Cauchy yields
\[
 0.9km< 2vpk\Delta_3+\sqrt{2vp}\,m A_2<0.2km,
\]
using $m\ge w_5\ge v^4/30$, $A_2\le3k/v$. This contradiction eliminates $m\ge2$.

**Equality and induction.** For $m=0$ the outside edges form a matching. For $m=1$ some two meet, and every meeting is in one point with the unique missing trace $Y$ as a difference. Just one edge can contain $Y$, and it can meet only one other edge since meetings must use its point off $Y$. The outside union thus has size $(r+1)k-1$, forcing $k\mid n$. Both types work. A repeated union through $x$ would need a meeting pair and its missing partner. Off $x$ it would require more than one meeting pair. At size $M+1$ all one-edge deletions would have the same centre since two nearly full stars need at least $S+B-2>M+1$ edges. Deleting through that centre forces the original star to be full, leaving an impossible outside matching of size $r+1$.

**What is needed from the Johnson scheme?** Only the disjointness action on constants and points and a lower bound on the orthogonal remainder. The containment count above proves these with elementary linear algebra. One can even avoid eigenvalue terminology. Orthogonally split a function by the nested spans. A piece at level $j$ sums to zero through every smaller set. By inclusion-exclusion its disjointness sum through a test $j$-set (summing the output over inputs containing that test set) is $(-1)^j\binom{n-k-j}{k-j}$ times its sum through the test set. It has no higher output terms by the containment formula. This gives the same quadratic bound by counting. No rectangular singular-value estimate, stability theorem or full scheme decomposition is needed.


## Baseline and attribution

**PROVED** in [B](reviewed_text.md), subject to review. The exact avoiding maximum for $n\ge 2k+1$ is
$M=S+r$, where $v=n-1$, $S=\binom v{k-1}$ and $r=\lfloor v/k\rfloor$, in all the ranges of B. The two equality types are a full star plus an outside matching of size $r$, and, only if $k\mid n$, the exchange described at the end of B.

**COMPUTED**. The old missing ranges start in column two and run to infinity. Column three is the nominal $\lceil4k^7/5\rceil$ in B. That argument also requires $k\ge32$, so this column by itself gives no proved endpoint for a gap. For $k\ge32$ there were no gaps.

| $k$ | First missing $n$ in B | Nominal start |
|---:|---:|---:|
| 4 | 24 | 13108 |
| 5 | 39 | 62500 |
| 6 | 82 | 223949 |
| 7 | 161 | 658835 |
| 8 | 279 | 1677722 |
| 9 | 1404 | 3826376 |
| 10 | 3040 | 8000000 |
| 11 | 6533 | 15589737 |
| 12 | 13954 | 28665447 |
| 13 | 29646 | 50198814 |
| 14 | 62702 | 84330804 |
| 15 | 132102 | 136687500 |
| 16 | 277378 | 214748365 |
| 17 | 580695 | 328270939 |
| 18 | 1212507 | 489776026 |
| 19 | 2525831 | 715097392 |
| 20 | 5250649 | 1024000000 |
| 21 | 10894305 | 1440870833 |
| 22 | 22565282 | 1995486311 |
| 23 | 46666288 | 2723860358 |
| 24 | 96370690 | 3669177140 |
| 25 | 198754408 | 4882812500 |
| 26 | 409414783 | 6425448141 |
| 27 | 842412857 | 8368282563 |
| 28 | 1731556155 | 10794342810 |
| 29 | 3555739806 | 13799901048 |
| 30 | 7295139595 | 17496000000 |
| 31 | 14954541911 | 22010091289 |

**CONDITIONAL** on the literature check. The fixed $k$ result is due independently to [Huang, Ma and Yang](https://arxiv.org/pdf/2609.37744) and Yilin Liu (manuscript of 27 September 2026, with a Lean package). Credit to Liu also for $m\ge\binom{c+h-1}c$ and the local lemma with fewer than $n-2k+1$ missing star edges for $n\ge2k+1$. These details about Liu come from the novelty notes supplied with the text. See also [Das and Tran, Theorem 1.2](https://arxiv.org/pdf/1412.7885) on stability for few disjoint pairs, and [Balogh et al., Proposition 5.2](https://arxiv.org/pdf/1802.08018) on supersaturation.

**COMPUTED**. For $9\le k\le31$, the first missing size already gives $Q>S/2$ in B's `single`, so the spectral bridge fails. For $4\le k\le8$, at the first missing size the same routine gives $1480,4471,733653,276445347,125022282141$ respectively. For 4 the centre estimate has already failed badly. For 5 through 8 the estimate is still useful but the inside-union certificate fails. The first sizes with $Q>S/2$ are $24,56,129,290,642$. These are tests of the implications with the preceding bound assumed. A failed test is no obstruction to the theorem itself.

**COMPUTED**. On the other side of the gap, B's dense-triple test uses $s=k-6$ surviving rows. For $4\le k\le7$ this is at most one, insufficient even for the witness count dividing by $s(s-1)$. For every $8\le k\le31$ its binomial estimate
\[
 (k+1)\sum_{i=0}^4\binom{k-2}i(0.62)^{k-3-i}(0.38)^i
\]
exceeds $0.214$ against an available probability of $1-4.03/5=0.194$. This failure persists however large $n$ is. The new proof bypasses that test. At the first still uncovered sizes for $k=7,8,9$, even the new cost $2+b(b-1)^3/(n-1)+p^5 q_3+h$ already exceeds $k$ with the respective parameters $h=2,2,3$ used in the last section. Here $p^5q_3$ is one of the entries in the maximum bounding record costs. Thus simply starting the last section earlier cannot close those gaps.

## From the spectral endpoint to infinity for $10\le k\le31$ — PROVED with exact arithmetic

Start strong induction at the first missing size in the baseline table. Assume $|F|=M$. We prove that some star lacks at most one edge, so equality and nonextension follow as in the short proof.

### Locating large degrees

For a fixed $D$ of size at most $p$ take $\sum_{i\in D}e_i\le z$. If $f(A)\ge L+z$ and $f(1)>L+z$, the chord of the increasing concave $f$ on $[A,1]$ gives the density bound
\[
 U(z,A,j)=A+\frac{(1-A)j}{f(1)-L-z},
 \qquad j=(p-|D|)/(n-|D|). \tag{2}
\]
Indeed the additional excess on $T\setminus D$ has mean at most $j$. For all interval estimates below one can use the first missing size for $n$ in $L,j$ and all other error terms.

**COMPUTED**. No point has normalized degree $z\in[0.141,0.845]$. For a singleton use (2) with that $z$ (it exceeds its excess by $p/v$). Split at $0.2,0.5,0.8$. For right endpoint $s$ take $u_0=j/(f(1)-L-s-j)$ and $A=z-(1-z)u_0$. At both endpoints $0<A<1$ and $f(A)>z+L$, so throughout by concavity. The upper bound is at most $z$, strictly improvable by slightly lowering $A$.

Suppose henceforth every degree is below $0.141 S$. Apply (2) to triples with $z=0.181,0.322$, respectively, taking $A$ the first thousandth passing the test. Call the bounds $D_1,D_2$. For a pair $y,z'$ with $e_y+e_{z'}\le0.04$ every triple containing that pair has density at most $D_1$, and every triple containing $y$ has density at most $D_2$. The fraction of exceptional pairs is at most $50/n$.

In the row argument use $n'/n\ge0.984$, substituting $0.984$ in $I$. The short integer check `design` either repeats one size or adds squares of allowed field orders until a full run of the smallest square's length is attained. All larger sums then follow by adding that square. It tests the loss at the largest $n$ in each block with fixed $\lfloor n/b\rfloor$.

### Bounding the records

Put $\eta=n/(n-b^2)$. For ordered disjoint rows from two lists the bound is the product of the two first moments times $\eta$, since conditioning independent rows on disjointness costs at most $\eta$ by the union bound.

Fix a point pair $yz$. Its common completing $p$-sets form an intersecting family $\mathcal I$. A record at $w$ requires two members $wA,wB$ with disjoint sampled rows. Let $\tau$ be the minimum size of a set meeting all members. The expected number of records for this pair is at most the **maximum** of the following bounds. All explanations use the original family before any deletions.

* For $\tau\le1$ allow one. For $\tau\ge4$ use $p^5 q_3$. Indeed every member contains one of at most $p^4$ four-sets. Start at the empty set and, while the chosen points do not cover, branch on the $p$ points of a member avoiding them. Allow $p$ choices of $w$ per completion and divide by $B_b$ when sampling.
* For $\tau=3$ start branching on a minimum cover, then twice more on avoiding members. There are at most $3p^2$ triples. Call a triple frequent if more than $p B_{b-3}$ members contain it. The members containing no frequent triple cost at most $3p^4 q_3$ by the preceding first moment argument. Every frequent triple meets every member (otherwise count through one point of a disjoint member), and two frequent triples meet (repeat the bound using one triple). If all share a point, allow one more record. Otherwise there are at most $3p$ frequent triples through any point. They meet a fixed frequent triple avoiding the point, and at most $p$ contain any fixed pair by choosing a member avoiding that pair. Thus there are at most $9p$ in all. In a record supported by two frequent triples they must intersect exactly at $w$. The sum of the list bounds over $w$ for rows containing the other two points is at most $27p q_2$, the maximum at most $3p q_2$. Hence in this case use
\[
 3p^4 q_3+\max(1,\eta(27p q_2)(3p q_2)/2).
\]
* For $\tau=2$ let $a,b'$ be a cover. Removing $a$ from members using only $a$ of the cover, and likewise for $b'$, gives two nonempty cross-intersecting families of $b$-sets. First suppose one has a common point $c$, say every member of $\mathcal I$ avoiding $a$ uses $b',c$. If a member avoids $b',c$, then use $1+(2p+b)q_2$. Allow one at $a$. At $b'$ or $c$ some witness must avoid $a$ and its row contains the other point and meets the fixed member. Elsewhere a witness avoiding $a$ uses both $b',c$, giving at most $b$ possible other choices of $w$ per member.
* In the remaining case with such a $c$, every member contains at least two of $a,b',c$. Records occur only there. At $a$ a row through $b'$ must complete $ay$ (one row avoids $c$). For a nonexceptional $yz$ its probability among rows through $b'$ is at most $D_2$, by the triple $ab'y$. Use the exposure factors $h_i$ above. The same calculation applies at the other points. Use $3(1-\prod_{i=0}^{t-1}(1-h_iD_2))$, or 3 for exceptional pairs.
* Finally suppose neither cross-intersecting family has a common point. Each family is covered by at most $b^2$ pairs by branching twice on the opposite family. In either family at most $b B_{b-2}$ sets use any given point, by meeting an opposite set avoiding it. For $w$ outside the cover a record needs one witness from each side through $w$. On the first side, for a pair in the branching list, allow $2 B_{b-2}+n B_{b-3}$ choices of the set and $w$ (on or off that pair). On the second side use the point bound. This costs at most $\eta b q_2 b^2(2q_2+nq_3)$.
  
  To this add $\max(1+b^3q_3,2(2bq_2+b^3q_3))$ for records at the cover points. A record there needs the row itself in the corresponding side. Call a pair popular on one side if more than $b B_{b-3}$ sets of that side contain it. Sets containing no popular pair cost at most $b^3q_3$ per side by branching. If one side lacks popular pairs, allow one on the other side. Otherwise every popular pair meets all opposite sets and hence every opposite popular pair. At most $b$ popular pairs on a side use a given point, by an opposite set avoiding it. So each side has at most $2b$ popular pairs, proving the claim.

### Upper bound after deletion

Write $Y$ for the preceding maximum for nonexceptional pairs. For a fixed such pair let $d$ be the proportion of all $b$-sets completing it, and $s_i$ the conditional proportion through point $i$. Thus $\sum_i s_i=nd$ and $s_i\le D_1$. Across all pairs the mean of $nd$ is $nM/\binom nk\le k+10^{-4}$.

Surviving rows for the pair lie through some point. Bound their count by $h$ plus the sum over points $i$ of $(Z_i-h)_+$, with $Z_i$ counting **initial** successes through $i$. It is dominated by a sum of independent indicators of parameters $h_j s_i$, $0\le j<t$, by the same exposure bound (couple each trial by a fresh uniform variable). Replacing the parameters by their mean can only increase the expected positive part. Indeed equalizing two increases the product with fixed sum, whose coefficient is the nonnegative second difference of the payoff. Repeating on the largest and smallest gives convergence by decreasing squared deviations.

Put $\bar h=\sum h_j/t$. Since $g(s)=\mathbb E(\mathrm{Bin}(t,\bar h s)-h)_+$ is convex with $g(0)=0$, bound this expectation by $s_i g(D_1)/D_1$. Convexity follows by differentiating the binomial sum twice, giving the mean second difference on $t-2$ trials times $t(t-1)\bar h^2$. Use $h=4$ through $k=13$, then $\lceil b/2\rceil$. Allow $t$ survivors on exceptional pairs.

**COMPUTED**. The routine `matching` checks $h_{t-1}D_2<1$ and
\[
 I>X+C_*+Y+h+(k+10^{-4})g(D_1)/D_1+(50/n)(t-h+3)
\]
for $10\le k\le31$. For $k=10$ the margin is greater than $0.039$. Use the first missing $n$ throughout since all errors decrease or stay fixed, and $I$ increases. In particular $n q_3$ decreases. This contradicts the lower bound from deletion. Hence some point has degree greater than $0.845 S$.

### Finishing near a star

Let $x$ be that point, $H$ the edges avoiding it, $m=|H|-r$ the number of missing star traces and $\delta=m/S<0.155$. We use B's missing-trace rule, branching degree recursion and two-point buckets, with one change. **Discard entire outside edges meeting the exceptional points before forming buckets.** This removes the dependence on their number from the pair count.

Suppose $m\ge2$. As in B let $c=n-2k$, $w_i=\binom{c+i-1}{i-1}$ and declare a $(k-i)$-set heavy if at least $w_i/2$ missing traces contain it. Two outside edges meeting in $i$ points force one difference heavy and $m\ge w_i$, by padding both differences with the same $i-1$ fresh points. B's small-intersection test through four gives $m\ge w_5$.

Take $U$ the $u$ heavy singletons off $x$ and $W$ the other points off $x$. Each trace has at most one $W$-extension in $H$. Each point of $U$ belongs to at least fraction $\alpha=(1-k(k-2)/(v-k+1))/2$ of its possible missing traces, by avoiding $k$ points. For **any subset** of $U$ of size $yv/p$, a uniform trace hits the subset with probability at least $1-(1-y/p)^p$. The probability of hitting and being present is at most $(1-\alpha)y$ by summing incidences. Thus
\[
 \delta\ge G(y)=1-(1-y/p)^p-(1-\alpha)y .
\]
With $a=0.62$, $G>0.155$ at $a$ and $a+p/v$. By concavity this excludes $pu/v\ge a$ (take the first possible subset size). Hence $u/v\le s\delta/p$ for $s=a/G(a)$.

Apply the weighted count before (1) with $v$ points and $w=v-u$. Omitting the all $W$ term, the number of edges meeting both parts is at most $\binom{v+1}k/(w+1)-\binom wp/k$. Since $\binom wp/S\ge1-pu/(v-p+1)$, and edges in $U$ number at most $\binom up+r$ by induction or direct counting, at least $(1-\ell)m$ edges remain entirely in $W$, where
\[
 \ell=\frac{s}{pk}\left(\frac1{1-a/p}+\frac{pv}{v-p+1}\right)+\frac{s}{p}(a/p)^{p-1}.
\]
Of their point incidences at least $(k(1-\ell)-1)m$ are good (dropping the point leaves a present trace), since each missing trace is used at most once.

Here and in the two extensions below we use the following bound. Put $A_i=2\binom p{i-1}/w_i$. Let $\Delta_3$ be the largest retained degree of a triple and $X'$ an upper bound for $v\Delta_3/m$. Then the good count divided by $pm$ is at most
\[
 Y-(Y-Z)\lambda+\sqrt{2v\lambda}\,A_2/p,\qquad
 Y=pX',\quad Z=2bX'/p, \quad 0\le\lambda\le1. \tag{L}
\]
Indeed at each point the good link (delete the point from its good edges) is intersecting by the difference rule. If there is no common point it has size at most $p^2\Delta_3$ by branching twice on avoiding members. Otherwise fix a common point and delete that too, forming one group of $b$-sets per such link (include empty links here). Let $\lambda$ be the fraction of points using groups.

Light remainders in a group intersect and number at most $b\Delta_3$ by fixing one. For $j$ heavy remainders the number $e$ of ordered disjoint pairs is at least $j(j-b\Delta_3)$, so $j\le b\Delta_3+\sqrt e$. Two disjoint remainders have at most one common completing pair because such pairs intersect and form a matching by $W$-uniqueness. Thus $\sum e\le2(mA_2)^2$, allowing both orders of the completing points. Cauchy over the $\lambda v$ groups gives (L).

As proved by the elementary recursion in the short proof, take $X'=v(D'_3+1/w_5)$ with $D'_k=0$, $D'_i=A_i+(k-i)D'_{i+1}$ for $i\ge3$. This uses the **original** missing traces throughout. Now (L) implies
\[
 (k(1-\ell)-1)/p\le pX'+\sqrt{8v}/(c+1).
\]
**COMPUTED**. `local_check` verifies the strict reverse and the preliminary tests. For the subset test on the whole interval $[a,a+p/v_{\min}]$ use the minimum $\alpha$. The remaining tests weaken with increasing $v$ since $v/w_i$ decreases for $i\ge2$ and $s$ decreases. This proves $m\le1$ and finishes the induction.

## Extending the spectral range for $5\le k\le8$ — PROVED with exact arithmetic

Continue B's induction up to the last size before $Q>S/2$, i.e. through $55,128,289,641$ respectively. At each of the new sizes B's test `possible` with $l=1,t=Q$ forbids an intersection of size $k-1$ in $H$. Consequently every trace has at most one extension. Suppose $m\ge2$. As in B write $h$ for the maximum intersection. The small-intersection test gives $3\le h\le k-2$.

Here are two improvements to the degree and bucket estimates. Use the notation $\Delta_i,w_i,A_i$ of the short proof. First, off a fixed $h$-set the $j$ remainders are **disjoint**. For $j\ge2$ their missing degrees sum to at least $jw_h/2$ by adding the inequalities for all pairs. Any missing trace uses at most $\lfloor p/(k-h)\rfloor$ remainders. Thus $\Delta_h\le mD_h$ with $D_h=2\lfloor p/(k-h)\rfloor/w_h$ (also true for $j\le1$). For $k=5$, $h=3$, two remainders fit together in just one trace. Thus $m\ge jw_3/2-\binom j2$, so use
\[
 D_3=2/(w_3-\lfloor(v-3)/2\rfloor+1).
\]
For $3\le i<h$ let $P_i$ bound the number of $(k-i)$-sets in $p$ points meeting pairwise in at most $h-i$. Take $j=\max(0,i+h-k)$ and $P_i=\lfloor\binom pj/\binom{i-1}j\rfloor$. Their complements of size $i-1$ have pairwise intersections at most $i+h-k-1$, so pack their $j$-sets. In the degree recursion, any missing trace now contains at most $P_i$ of the remainders under consideration. Thus put $D_i=2P_i/w_i+(k-i)D_{i+1}$. We have $\Delta_3\le mX/v$ with $X=v(D_3+1/w_h)$, omitting $1/w_h$ for $h=3$.

Second, apply (L) with $W$ all $v$ points and $X'=X$. There are at least $kq-m\ge pm$ good incidences. Dividing by $pm$ and completing a square in $\sqrt\lambda$ gives, with $Y=pX$, $Z=2bX/p$,
\[
 1\le Y-(Y-Z)\lambda+\sqrt{2v\lambda}\,A_2/p
 \le Y+\frac{2v A_2^2}{4p^2(Y-Z)} .
\]
**COMPUTED**. For all $n,h$ in question the right side is at most $0.877,0.785,0.630,0.409$, respectively, by `small` in the verifier. This finishes each step by equality and nonextension as before.

## Restarting without induction for $7,8,9$ — PROVED with exact arithmetic

Here are explicit upper endpoints on three gaps. No hypothesis at $n-1$ is used. Apply the row construction, deletion and record bounds of the first proof, with $b=t=k-2$, using just copies of field order $5,7,7$ for $k=7,8,9$ respectively. Below $n$ denotes a lower cutoff when evaluating errors. Freeze every upper bound at the indicated cutoff for larger sizes. In particular never take a difference of two varying upper bounds.

**Coarse estimate.** Write $I_0$ for $I$ with $n'/n$ replaced by $1-bs^2/n$ for field order $s$. Let $Y_0$ be the maximum of the record bounds with 3 in the triangle case (the case where every completion contains at least two of a triple). For any family, initial expected count in units of $P$ is at least $I_0|F|/S$. Each column retains at most $t$. Thus
\[
 |F|/S\le (t+X+C_*+Y_0)/I_0.
\]
On arbitrarily small ground sets of size $u$, use $3.5\binom up$ by [Füredi's bound, Pikhurko and Verstraëte (1)](https://mathweb.ucsd.edu/~jverstra/generalizedc4.pdf), immediate also below $2k$.

**Stages.** Here are the parameters for `ends643c.py`. The first row gives an auxiliary upper bound. Each other row proves the exact theorem from the cutoff on.

|$k$|cutoff|$\mu$|$B$|$d$|$z_{\max}$|$\epsilon$|$h$|$J$|$l$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|7|125000|1.16|1.5|.22|1|.02|2|80|.07|
|7|1000000|1|1.16|.229|.82|.006|2|175|.032|
|8|60000|1|1.42|.215|.82|.02|2|95|.05|
|9|20000|1|1.44|.19|.82|.04|3|100|.08|

In the first row work with $\lceil\mu S\rceil$ edges, in the others with $M$. Thus $|F|/S\in[\mu,\mu+10^{-6}]$. Use $e_i=d_i/S$ without subtracting any baseline. Their sum is at most $K=k(\mu+10^{-6})$. Take $a_0=8$ for $k=7$, otherwise 3. The coarse estimate at the cutoff divided by $a_0$ gives $|F|\le BS$ for all sizes at least that large, except for row two where row one gives this. Thus the trace proof of (1) works with
\[
 f(a)=\mu-k^{-1}\sum_{i=0}^{k-1}(1-a)^i-B(1-a)^p,\qquad
 L=p/(n-p)+(3.5-B)/a_0^p.
\]
Indeed the excess over $B\binom up$ for $u<n/a_0$ costs at most the last term times $S$ (for integral $u<n/a_0$, $u\le(n-1)/a_0$). In (2) multiply $j$ by $K$.

The same exclusion test on $[d,z_{\max}]$, splitting at every hundredth, passes. At the auxiliary endpoint $z=1$ the preliminary $A$ is 1, but $f(1)>1+L+jK$ (here $j=(p-1)/(n-1)$), so (2) is strictly below 1 for $A$ just below 1. If all $e_i<d$, define good column pairs by excess sum at most $\epsilon$, so at most fraction $\beta=2K/(n\epsilon)$ are exceptional. Form $D_1,D_2$ at $d+\epsilon,2d+\epsilon$ as before, with mesh $1/10000$ for $A$.

We sharpen the triangle record estimate on good pairs. At $a$ we need a success through **each** of $b',c$, meaning a row through the specified point completing $ay$. The probability that $b',c$ are joined in a row or their incident rows meet is at most $(t(b-1)+1)^2/(n-1)$ by counting points at distance at most two in the graph of row adjacency on points. Otherwise, condition on their positions, and expose the two groups of petals in order. If either point is unused, a record is impossible. Each trial has conditional probability at most $D_2 H$ where
\[
 H=\frac{n-1}{n-1-(b-1)(1+(2t-1)(b-1))}.
\]
This allows for avoiding the other point and all previously exposed petals. Thus take the triangle entry in $Y$ to be
$3((1-(1-HD_2)^t)^2+(t(b-1)+1)^2/(n-1))$.
Use $Y_0$ for exceptional pairs.

To improve the upper bound on surviving rows define
$G(x)=\mathbb E(\mathrm{Bin}(t,h_{t-1}x)-h)_+/x$.
This is increasing by convexity as before. Write $s_i$ for the completing proportions for a good column, $s_*=\sum_i s_i/b$. The sum of any $J$ of the proportions is at most $s_*+E_0$, $E_0=\binom J2(b-1)/(n-1)$, by counting completing rows through their union plus pair overlaps, dividing by $\binom{n-1}{b-1}$. If at most $J$ proportions exceed $l$, the expected excess over $h$ is at most
$(s_*+E_0)G(D_1)+b s_*G(l)$.
Otherwise $s_*\ge Jl-E_0$ and the excess is at most $t-h$. Averaging over all columns (zeroing excess on bad ones), an upper bound is
\[
 E_*=\frac Kb\max\left(G(D_1)+bG(l),\frac{t-h}{Jl-E_0}\right)+E_0G(D_1).
\]
Thus the contradiction is
$\mu I_0>X+C_*+Y+h+E_*+\beta(t-h+\max(0,Y_0-Y))$.
This forces a degree greater than $z_{\max}S$, impossible in the auxiliary stage, and gives $\delta<0.18$ otherwise.

**Local check.** Use the same heavy singleton set $U$ as before. If a subset has size $yv/p$, let $J'$ count its points in a random trace. Then
\[
 2\delta\ge\mathbb E\min(J',2)-(1-\alpha)y
 \ge 2-2(1-y/p)^p-y(1-y/p)^{p-1}-(1-\alpha)y=2G_2(y).
\]
For the second inequality compare to independent trials. Start with zero-one weights on the population, sample $p$ distinct positions and run independent Bernoulli trials with their weights. Averaging two weights preserves the mean payoff when just one is sampled and decreases it weakly when both are sampled by concavity. Equalizing gives the binomial comparison. $G_2$ is concave by the same binomial second-difference calculation. At $a=0.85$ and $a+p/v$ it exceeds $0.18$. Therefore $u/v\le s\delta/p$ with $s=a/G_2(a)$, and $u/v<a/p$.

The count in the proof of (1), now on $v$ points with $w=v-u$, bounds edges using both parts by
$\binom{v+1}k/(w+1)-\binom wp/k$, omitting the all $W$ term of that **sum**. Since $\binom wp/S\ge1-pu/(v-p+1)$, including the edges entirely in $U$ by Füredi costs at most $\ell m$ in total, where
\[
 \ell=\frac{s}{pk}\left(\frac1{1-a/p}+\frac{pv}{v-p+1}\right)+3.5(s/p)(a/p)^{p-1}.
\]
Use the simple recursion of the short proof for the retained family, starting at $D'_k=0$, $D'_i=A_i+(k-i)D'_{i+1}$. The small-intersection test gives $m\ge w_4$. Set $X'=v(D'_3+1/w_4)$. Inequality (L) now gives
\[
 (k(1-\ell)-1)/p \le p X'+\sqrt{8v}/(c+1)
\]
by bounding both linear terms by $pX'$ and $\lambda$ by one. The strict reverse holds, as verified at the cutoffs. This proves the result without crossing any gap by induction.

## Reproduction — COMPUTED

Run with Python 3.10 or later in this directory. The proof for $k=10^4$ and above requires no runs. For the combined result I reran [verify643.py](../scripts/astra/verify643.py) and [verify643b.py](../scripts/astra/verify643b.py), obtaining A's 19885 parameter pairs and B's 3855 terminal intervals. For the new bounds [verify643c.py](../scripts/astra/verify643c.py) imports the pointwise and small-intersection tests in B, and [ends643c.py](../scripts/astra/ends643c.py) uses the record bounds in the new verifier. The decisions use integers and rational numbers. Expected output follows.

~~~text
$ python3 verify643c.py
4 first unclosed 24 upper thousandths 0
5 first unclosed 56 upper thousandths 877
6 first unclosed 129 upper thousandths 785
7 first unclosed 290 upper thousandths 630
8 first unclosed 642 upper thousandths 409
10..31 all n, minimum matching margin > 0.039
$ python3 ends643c.py
7 1000000 margin thousandths 26
8 60000 margin thousandths 78
9 20000 margin thousandths 70
~~~

The zero for 4 is an empty scan. The three margins in the second run round down.

**COMPUTED**. Additional falsification checks are independent of the main scripts. `round643c.py` checks the tight $k=10$ matching margin with rounder constants and checks the reductions in the short proof. `stress643c.py` checks the field construction, intersecting links, weights, and capped hypergeometric expectations. Its deletion test enumerates all graphs of kept pairs on three points for four labelled rows with every row incompatibility relation, then adds 3000 random systems on eight points. It checks the invariants after each pivot and rejects repeated charges across links. `records643c.py` checks cover splits, including all choices of one triple per complementary pair on six points, and exposure bounds. `local643c.py` builds outside families, covers conflicts by missing traces and tests the strengthened degree bounds and group counts. These tests do not establish any unproved cases.

~~~text
$ python3 round643c.py
k=10 rounded margin > 1/50
round comparisons 10000..20000
$ python3 stress643c.py
row tests 13264
intersecting links 6000
weighted counts and capped hits 37200
pivot instances and extra charges 265144 1827
$ python3 records643c.py
cover cases 36 26 392 542 1197 843
exposure tests 300
$ python3 local643c.py
outside families 500
~~~

**CONDITIONAL**. The explicit uniform extension is new as far as I found. I searched for Erdős #643 with distinct unions, all $n$, generalized 4-cycles, the Erdős–Füredi conjecture, Huang–Ma–Yang and Liu with Lean. I checked the [historical statement](https://mathweb.ucsd.edu/~erdosproblems/erdos/newproblems/CommonUnionAndIntersection.html), the papers linked above and the [public description of Liu's formalization](https://isitsolved.com/claims/1460). The [registry page](https://palomar-registry.org/entry?id=PALOMAR-2026-11-23-000012&version=1) returned a JavaScript shell. The [live problem page](https://www.erdosproblems.com/643) was inaccessible. I did not independently inspect Liu's manuscript or run the Lean package, and could not check unindexed work.
