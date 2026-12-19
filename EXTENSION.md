# From 32 down to 10, and a short proof for large k

[PROOF.md](PROOF.md) proves the exact value and the extremal families for every $k\ge32$ and every
$n\ge2k+1$. This file does two further things.

- For $k\ge10^4$ it gives a **second, independent proof** of the same theorem which uses **no
  computation at all**: no finite verification, no program, and nothing from PROOF.md except its
  Lemmas 1, 2, 3, 4, 6, 7, 11 and 16, whose proofs there use no computation either. It is
  [Section 2](#2-a-proof-with-no-computation-for-large-k).
- It lowers the uniform threshold from $k\ge32$ to $k\ge10$, and extends the finite ranges for
  $k=5,\dots,9$. [Section 6](#6-what-is-left) lists exactly what is still open here, and
  [EXTENSION_K4.md](EXTENSION_K4.md) closes those gaps for $k=4,\dots,9$.

Status: the proof of this file was found by GPT-6.3 Astra and refereed by one Claude session, which
accepted it and asked for one missing reason and seven corrections of the text. All of them are
worked in here. See [referees/review_C.md](referees/review_C.md) and
[referees/README.md](referees/README.md). It has one referee, where the result of PROOF.md has two.
No human expert has checked it, and none of it is formalized.

| Section | Content |
|---|---|
| [1](#1-what-is-proved) | what is proved, and what each part rests on |
| [2](#2-a-proof-with-no-computation-for-large-k) | the proof for $k\ge10^4$, with no computation |
| [3](#3-all-n-for-k-from-10-to-31) | all $n$ for $10\le k\le31$ |
| [4](#4-the-ends-for-small-k) | the ends $55,128,289,641$ for $k=5,6,7,8$ |
| [5](#5-restarting-without-induction) | restarting without induction for $k=7,8,9$ |
| [6](#6-what-is-left) | the remaining gaps |
| [7](#7-remarks) | remarks and sources |

Throughout, *admissible*, *type 1*, *type 2*, *trace*, *missing*, *heavy*, *outside edge* and the
quantities

$$v=n-1,\quad p=k-1,\quad b=k-2,\quad c=n-2k,\quad S=\binom vp,\quad r=\left\lfloor\frac vk\right\rfloor,\quad M=S+r$$

$$N=\binom nk,\quad B=\binom{n-2}{k-1},\quad D=\binom{v-k}p,\quad G=D-\binom{v-k-2}{p-2},\quad J=\binom{2k-1}k,\quad K=\binom vk,\quad \Pi=\binom n2$$

$$w(h)=\binom{c+h-1}{h-1},\qquad \eta_i=\frac{2\binom p{i-1}}{w(i)},\qquad \tau=\frac nk$$

are those of [PROOF.md](PROOF.md), Sections 1, 3, 4, 6 and 8. As there, $\mathcal H$ is the family of
outside edges at the point $x$, $q=|\mathcal H|$, $m$ is the number of missing traces, and
$q=m+r$ when $|\mathcal F|=M$. We write $\delta=m/S$.

## 1. What is proved

> **Theorem 2.** Let $k\ge10$ and $n\ge2k+1$. Every admissible family of $k$-element subsets of
> $[n]$ has at most
>
> $$\binom{n-1}{k-1}+\left\lfloor\frac{n-1}k\right\rfloor$$
>
> members, and equality holds exactly for the families of type 1 and type 2.

The proof is in three parts, and only the first is new here.

| $k$ | Where the proof is |
|---|---|
| $k\ge10^4$ | [Section 2](#2-a-proof-with-no-computation-for-large-k) of this file, self-contained and computation-free |
| $32\le k\le9999$ | [PROOF.md](PROOF.md) |
| $10\le k\le31$ | [Section 3](#3-all-n-for-k-from-10-to-31) of this file for $n$ above the endpoint of the next table, and the two earlier texts [referees/reviewed_text_base_range.md](referees/reviewed_text_base_range.md) and [referees/reviewed_text.md](referees/reviewed_text.md) for $n$ below it. Those two texts are **not rewritten here**. They are the versions that reviews A, B1 and B2 read |

The endpoints below $k=32$ are those of the table in [PROOF.md](PROOF.md), Section 12, where they
are stated without proof for the same reason. They are

$$23,\quad38,\quad81,\quad160,\quad278\qquad(k=4,\dots,8),\qquad\left\lfloor k\sqrt{\binom{2k}k/2}\right\rfloor\qquad(9\le k\le31),$$

which is $1403$ for $k=9$, $3039$ for $k=10$ and $14954541910$ for $k=31$. Section 3 starts at the
next integer and has no upper limit, so the two ranges join for $10\le k\le31$. Sections 4 and 5
raise the endpoints for $k=5,\dots,9$ but leave gaps.

**What the short proof costs and buys.** It is shorter than PROOF.md and needs no program,
but it is not stronger: it proves the same statement on a smaller set of $k$. The two proofs share
the elementary lemmas and the idea of random rows, and they differ in how the centre is found. PROOF.md
chooses a point of maximum degree and controls all degrees at once by the spectrum, while Section 2 uses a
trace with many extensions, which gives a point of degree above $0.99S$ directly and needs no finite
check at the joints of the ranges. For $10\le k\le31$ that second route is what makes an unbounded
range possible at all: the test of PROOF.md, Section 9.3 fails for every $k\le31$, however large $n$
is (see [Section 7](#7-remarks)).

## 2. A proof with no computation for large k

Let $k\ge10^4$ throughout this section. We use strong induction on $n\ge2k$. At $n=2k$ an admissible
family contains at most one complementary pair in full, so it has at most $\frac12\binom{2k}k+1$
members, which is the asserted value there. Let $n\ge2k+1$, assume the bound for all $n'$ with
$2k\le n' < n$, and let $\mathcal F$ be admissible with $|\mathcal F|=M$. By Lemmas 3 and 4 of
PROOF.md it is enough to find a point $x$ with $m\le1$. Those two lemmas and Lemmas 1, 2, 6, 7, 11
and 16 are the only things quoted from PROOF.md, and all eight are proved there without any
computation.

### 2.1 Large degrees from many extensions

Deleting a point $i$ leaves an admissible family on $n-1$ points, so by induction
$d_i\ge M-\binom{n-2}{k-1}-\lfloor\frac{n-2}k\rfloor\ge S-B=\binom{n-2}{k-2}$. Write

$$\frac{d_i}S=\frac pv+e_i,\qquad e_i\ge0,\qquad \sum_{i=1}^ne_i=1-\frac pv+\frac{kr}S\le1,$$

where the identity is $\sum_id_i=kM$ and the last step is $krv\le v^2\le pS$.

Fix a $(k-1)$-set $T$ and let $W$ be the set of its *extensions*, that is of the points $y\notin T$
with $T\cup\lbrace y\rbrace\in\mathcal F$. Put $w=|W|$, $N_1=n-p$, $u_1=N_1-w$ and $a=w/N_1$.

**Lemma 17.** $\displaystyle\sum_{i\in T}e_i\ge f(a)-\varepsilon_0$, where

$$f(a)=1-\frac1k\sum_{j=0}^{k-1}(1-a)^j-(1-a)^p,\qquad \varepsilon_0=\frac{p^2}v+\frac p{N_1}.$$

*Proof.* Let $A$ be an edge that avoids $T$ and meets $W$ in $j\ge1$ points, and give each of the
$j$ traces $A\setminus\lbrace y\rbrace$ with $y\in A\cap W$ the weight $1/j$. Each such trace $T'$
is a $(k-1)$-set disjoint from $T$, and it has at most one extension in $W$: two of them would be
two common completions of the disjoint sets $T$ and $T'$, and by Lemma 1 these intersect, while
single points do not. So $T'$ receives weight from at most one edge, and the number of edges
that avoid $T$ and meet $W$ is at most

$$\sum_{j=1}^k\frac1j\binom w{j-1}\binom{u_1}{k-j}=\frac1{w+1}\sum_{j=1}^k\binom{w+1}j\binom{u_1}{k-j}=\frac{\binom{N_1+1}k-\binom{u_1}k}{w+1}=\frac1{w+1}\sum_{i=0}^w\binom{N_1-i}p .$$

Since $N_1\le v$, we have $\binom{N_1-i}p/S\le(1-i/N_1)^p$. For uniform $t\in[0,1)$ the index
$i=\lfloor(w+1)t\rfloor$ is uniform on $\lbrace0,\dots,w\rbrace$ and satisfies $|i-wt|\le1$, while
$y\mapsto(1-y/N_1)^p$ has slope at most $p/N_1$ in absolute value. Hence the last sum, divided by
$S$, is at most

$$\int_0^1(1-at)^p\thinspace\mathrm dt+\frac p{N_1}=\frac1k\sum_{j=0}^{k-1}(1-a)^j+\frac p{N_1}.$$

The edges that avoid $T\cup W$ form an admissible family on $u_1$ points, so by induction there are
at most $\binom{u_1-1}{k-1}+\lfloor\frac{u_1-1}k\rfloor\le\binom{u_1}p+r$ of them. For $u_1 < 2k$ the
same bound holds because $\binom{u_1}k\le\binom{u_1}p$ there. And $\binom{u_1}p/S\le(1-a)^p$. Finally at least
$M-\sum_{i\in T}d_i$ edges avoid $T$, and $\sum_{i\in T}d_i=S(p^2/v+\sum_{i\in T}e_i)$ while
$M/S=1+r/S$. Collecting the four estimates gives the lemma. $\square$

The function $f$ is increasing and concave on $[0,1]$, with $f(1)=1-1/k$. One consequence will be
used twice: if $D_0$ is a set of at most $p$ points, then the average of $w/N_1$ over the
$(k-1)$-sets $T\supseteq D_0$ is exactly the density of $\mathcal F$ through $D_0$, because drawing
$T\supseteq D_0$ and then a point outside $T$ at random produces a uniform $k$-set through $D_0$.

### 2.2 Rows and link deletion

Let $s$ be the least power of two with $s\ge b$, so $s < 2b$. On $bs^2 < 4k^3$ points, written
$(i,\xi,\upsilon)$ with $i$ in a fixed set of $b$ elements of $\mathbb F_s$ and
$\xi,\upsilon\in\mathbb F_s$, and for $b$ distinct $\alpha\in\mathbb F_s$, take the *rows*

$$\lbrace(i,\xi+\alpha i,\upsilon+\alpha^2i):i\rbrace,\qquad \xi,\upsilon\in\mathbb F_s .$$

The rows with a fixed $\alpha$ form a *layer*, a partition of the $bs^2$ points into $s^2$ sets of
$b$ points. Two rows of different layers meet in at most one point, because
$\xi-\xi'=(\alpha'-\alpha)i$ determines $i$. Three rows of three different layers that meet
pairwise have a common point: as lines with the directions $(1,\alpha,\alpha^2)$, which are
independent by the Vandermonde determinant in any characteristic, they cannot be coplanar, and
three pairwise meeting lines are coplanar or concurrent. Taking $\lfloor n/(bs^2)\rfloor$ disjoint
copies of this block and discarding the fewer than $4k^3$ remaining points keeps all of this and
gives $n'$ points carrying $n'$ rows in $b$ layers, with $n'\ge n-4k^3$.

Now inject these $n'$ points into $[n]$ uniformly at random. Each single row is a uniformly
distributed $b$-set, rows of one block and layer are disjoint, and a row meets at most $b(b-1)$
other rows. Call two rows *compatible* when they meet. Keep the pair $(A,yz)$, for a row $A$ and two
points $y,z\notin A$, when $A\cup\lbrace y,z\rbrace\in\mathcal F$, and we then say that $A$ *completes*
$yz$. Counting the $\binom k2$ splits of each edge, the expected number of kept pairs is at least

$$\Pi\cdot I,\qquad I=\frac{n'}n\cdot k\cdot\frac{(n-k+2)(n-k+1)}{n(n-1)} . \qquad (2.1)$$

In the *link* of a point $\omega$, the row $A$ is joined to the point $y$ when $(A,\omega y)$ is
kept. The deletion procedure of PROOF.md, Lemma 16 is applied to each link, with one change that
makes its cost explicit: in a step at the row $A$ and the common neighbour $y$ one also deletes, for
every pair of incompatible rows $a,d$ that are both compatible with $A$ and are both joined to $y$
and to a common point $z\ne y$, one of the edges $ay$, $dy$. The two invariants and the charging
are those of Lemma 16, and the same three facts are needed: a retired target has no common
neighbour left, because any other one would have been recorded with $y$, a retired record is safe,
because a surviving incompatible pair of its common rows would have been compatible with $A$
individually and so was covered by the extra deletions, and a charged triple loses every common
neighbour of its three rows. The charge cannot recur in another link either: the common completing
pairs of $a$ and $d$ intersect pairwise by Lemma 1, so they form a star or a triangle, and in this
link two of them pass through $\omega$, so the pair is targeted and at most one such pair survives
anywhere. Each incompatible pair of rows is therefore targeted at most once, and removing one
remaining common pair per incompatible pair at the end costs at most one more. Apart from the
records the total cost, divided by $\Pi$, is at most

$$X_0+C_1,\qquad X_0=\frac{2n}{n-1},\qquad C_1=\frac{b(b-1)^3}{n-1}, \qquad (2.2)$$

since a middle row has $b$ groups of $b-1$ compatible neighbours and only cross-group pairs are
charged. After the deletions, for every pair $yz$ the rows that still complete it are pairwise
compatible, hence at most $b$ in number.

Two expectations are used repeatedly. For $1\le i\le3$ put

$$\mu_i=\frac n{n-b}\cdot\frac{b(b-1)\cdots(b-i+1)}{(n-b)^{i-1}} .$$

Then the expected number of rows inside any list of $\binom n{b-i}$ possible $b$-sets — for instance
the rows through $i$ fixed points — is at most $n\binom n{b-i}/\binom nb\le\mu_i$. And if a point is
used, the $b$ rows through it have disjoint uniform *petals* of $b-1$ further points, so for a fixed
set of successful petals of proportion $\varsigma$ the conditional probability of success after $i$
petals have been exposed is at most $\varsigma\varphi_i$ with

$$\varphi_i=\frac{n-1}{n-1-i(b-1)^2}$$

whenever the denominator is positive, because a fresh petal must avoid the earlier ones.

### 2.3 The two local rules

Fix a point $x$ with $|\mathcal F|=M$ and suppose $m\ge2$. Let $h$ be the largest intersection of two
different outside edges. By Lemma 2, an intersection of $i\ge1$ points forces $m\ge w(i)$ and makes
one of the two differences heavy, and by Lemma 2(3) there are at most $m\eta_i$ heavy sets of $k-i$
points for $i\ge2$, and exactly $m$ for $i=1$.

Suppose $h < k/2$. Each heavy set of $k-i$ points with $i\le h$ then lies in at most one outside
edge, since two edges containing it would meet in at least $k-i > k/2 > h$ points. Erase, for each
such heavy set that occurs as a difference, the incidences of the $i$ remaining points of its edge.
Every point keeps at most one incidence, because for two outside edges through it one difference is
heavy and the erasure then removes that edge's incidence there. Hence

$$kq\le v+m\Bigl(1+\sum_{i=2}^hi\eta_i\Bigr). \qquad (2.3)$$

With $h=1$ this reads $(k-1)m\le v-kr\le k-1$, so $h\ge2$. If $c\ge1.1k$, then successive quotients
of the $\eta_i$ are $(k-i)/(c+i)\le10/11$, the bracket in (2.3) is below $242$, and
$(k-242)w(2)\le(k-242)m\le k-1$ is false. So $h\ge k/2$.

### 2.4 A centre up to $n=k^7$

Let $x$ be a point of maximum degree and put $E=(2\binom n{2k}-DMr/S)/G$. By Lemma 7 of PROOF.md the
squared distance of the indicator of $\mathcal F$ from the span of the point indicators is at most
$E$. Writing $\delta_1\le E$ for that squared distance, the same lemma gives
$\sum_i(d_i-kM/n)^2=B(M-M^2/N-\delta_1)\ge B(M-M^2/N-E)$. Multiplying the nonnegative
excesses $d_i-\binom{n-2}{k-2}$ by the largest of them bounds the left side by
$(d_x-kM/n)(kM-n\binom{n-2}{k-2})$, and $kM-n\binom{n-2}{k-2}=B+kr$, while
$M-M^2/N\ge(1-k/n)S=(1-1/n)B$ because $2S+r\le N$. Using $B/(B+kr)\ge1-kr/B$ on the positive term
only,

$$q\le E+kr+r\le E+2n. \qquad (2.4)$$

**The case** $c=1$. Here $D=k$, $G=2$ and $\binom n{2k}=2k+1$, so $E\le k+1$ and $q < 6k$ by (2.4).
Subtract the indicator of the full star at $x$, which lies in the span of the point indicators. The
difference has squared norm $2q-r$, and its projection has squared norm at most $(2q-r)^2n/N$,
because the projection has the constant diagonal $n/N$. Since $2q-r\le12k$ and $N=\binom{2k+1}k$ we
have $(2q-r)^2n/N < 1$, so $2q-r\le k+2$ and therefore $4\le q < 0.6k$ if $q\ge4$. But
$q(D-m)\le\binom v{2k-1}=2k$ by Lemma 6, and $q(k+2-q) > 2k$ for $3\le q\le k-1$ by concavity. So
$q\le3$, and in fact $q\le2$, which is $m\le0$.

**The case** $2\le c\le1.1k$. Put $P_c=\binom n{2k}/D$. Then $G\ge D/k$, $P_c\ge1$, and (2.4) gives
$q\le10kP_c$. Four outside edges have $4k$ incidences with $v < 3.1k$ points, so some two of them
meet in more than $(4k-v)/6\ge0.15k$ points and $q > m\ge w(h) > 100$. Averaging over all pairs by
Cauchy–Schwarz then gives $h\ge(qk^2/v-k)/(q-1) > 0.3k$. For a fixed such $h$ the quotient
$w(h)/P_c$ is a product over $i\le c$ of factors whose numerator minus denominator decreases in $i$,
so it is smallest at $c=2$ or at $c=\lfloor1.1k\rfloor$. At $c=2$ it exceeds $10k$, since $P_2 < 5$.
At the other end, with $\alpha=\lfloor0.3k\rfloor$ and the mode of the binomial distribution with
parameter $3/13$,

$$w(h)\ge\binom{k+\alpha}\alpha\ge\frac{(13/10)^k(13/3)^\alpha}{2k} > \frac{2^k}{10k},\qquad P_c\le2(2k+1)\Bigl(\frac{27}{16}\Bigr)^k\Bigl(\frac85\Bigr)^{k/10},$$

using $(13/10)^{10}(13/3)^3 > 2^{10}$ for the first and $\binom{3k}k\le(27/4)^k$,
$\binom{2k}k\ge4^k/(2k+1)$ and a factor of at most $8/5$ per step beyond $n=3k$ for the second.
Again $w(h) > 10kP_c$, which contradicts $q > m\ge w(h)$ and $q\le10kP_c$. So $m\le1$.

**The third case.** Let $c\ge1.1k$, that is $\tau\ge3.1$. Put $\Theta=K/D=(\tau-1)S/D$. The quotient $S/D$
decreases in $n$ and is at most $2(2k+1)(27/16)^k$ at $n=3k$. Also $G\ge D/2$ and
$\binom n{2k}=\tau(\tau-1)DS/(2J)$. With $J\ge4^k/(4k+2)$, (2.4) gives $q/S\le k^{14}/J$ and
$q/D < 1/2$. Then $D-m > D/2$ and Lemma 6, applied to the $2k$-sets through $x$, gives

$$\frac{qD}2\le\binom v{2k-1}=\frac{DK}J,\qquad\text{so}\qquad q\le\frac{2D\Theta}J. \qquad (2.5)$$

All the exponential comparisons of this subsection and the next follow from $(21/20)^k > k^{20}$,
which holds at $k=10^4$ because $(21/20)^{15} > 2$, and is preserved by taking quotients: the bases
$2/((27/16)(8/5)^{1/10})$, $(64/27)/20^{1/4}$ and $(5^5/4^4)^{1/4}/(27/16)$ all exceed $21/20$.

### 2.5 Excluding $3.1k\le n\le101k^3$

Let $j=\lfloor(k-1)/2\rfloor$. By 2.3 we have $h\ge k/2$, so $h-1\ge j$ and

$$q > m\ge w(h)\ge\binom{c+j}j\ge3^{-j}\binom vj,\qquad \binom kj\ge\frac{2^k}{2(k+1)} > 2\cdot3^j,$$

the middle step because $v/(c+1) < 3$ here. Hence $q\binom ks\ge2\binom vs$ for every $s\le j$. Now
expand $w(i)=\sum_s\binom{c-1}{s-1}\binom is$ by Vandermonde and count the ordered pairs of
different outside edges through $s$-sets by Cauchy–Schwarz, subtracting the diagonal $q\binom ks$,
and the last display shows that the diagonal costs at most half for $s\le j$. So the sum of
$w(|A\cap B|)$ over ordered pairs of different outside edges, divided by $q^2$, is at least
$\frac12\sum_{s\le j}T_s$ with $T_s=\binom{c-1}{s-1}\binom ks^2/\binom vs$. The full sum
$\sum_{s=1}^kT_s$ equals $J/\Theta$, by the same count applied to all $K$ $k$-sets in $X$ and to
their common $(2k-1)$-supersets, and since
$T_{s+1}/T_s=(c-s)(k-s)^2/((v-s)s(s+1))$ is at most $2$ at $s=j$ and at most $1$ beyond, the first
$j$ terms carry at least $1/(k+3)$ of the whole sum. So the left side is at least $J/(6k\Theta)$.

On the other side, every $(2k-1)$-set off $x$ contains at most $\gamma(h)=J/\binom{2k-2-h}{k-1-h}$
outside edges, by packing $(h+1)$-sets as in Lemma 11, and if it contains $l > 0$ of them, at least
$l-1$ of the complements are missing traces, so $l(l-1)\le\gamma(h)\cdot(\text{missing complements})$.
Summing over all $(2k-1)$-sets bounds the same quantity by $\gamma(h)qm$. Comparing the two bounds
and using $m < q$ gives

$$\binom{2k-2-h}{k-1-h}\le6k\Theta. \qquad (2.6)$$

Put $d=k-h\le k/2$. Since $\binom{c+k-1}{k-1}/\binom{c+h-1}{h-1}=\prod_{i=0}^{d-1}(1+c/(k-1-i))$ and
$k-1-i\ge k/2$, we get $D/w(h)\le(2\tau)^d$, and with (2.5) and $w(h)\le m < q$,

$$(2\tau)^d\ge\frac D{w(h)}\ge\frac Dq\ge\frac J{2\Theta}. \qquad (2.7)$$

- If $\tau\le10$, then $\Theta\le20(2k+1)(27/16)^k$, so $J/(2\Theta) > 20^{k/4}$ and $d > k/4$. With
  $s=\lfloor(k-1)/4\rfloor$ the left side of (2.6) is at least $\binom{5s}s\ge(5^5/4^4)^s/(5s+1)$,
  by a binomial mode, and this exceeds $6k\Theta$.
- If $\tau\ge10$, compare the $p$ factors of $S/D$ to get $\Theta\le\tau e^{k/(\tau-2)}$, so
  $J/(2\Theta) > e^k$ and $d > k/\ell$ with $\ell=\ln(2\tau)$. For $s=\lfloor k/\ell\rfloor$ the left
  side of (2.6) is at least $\binom{k-1+s}s\ge3^s$, and this is enough because

  $$\frac\ell k\ln(6k\Theta)\le\frac{\ln(202k^2)\ln(606k^3)}k+\frac{\ln(2\tau)}{\tau-2} < 0.1+0.4,\qquad \frac{s\ell}k > 0.99 .$$

  Both upper bounds decrease, the first in $k$ from $10^4$ and the second in $\tau$ from $10$. At
  those points use $\ln(202\cdot10^8) < 24$, $\ln(606\cdot10^{12}) < 35$ and $\ln20 < 4$.

So (2.6) is false and $m\le1$ in this range.

### 2.6 A centre for $n\ge k^7$

Here we no longer take a point of maximum degree. Use the rows of 2.2. By (2.1) the expected number
of kept pairs per point pair is at least $0.98k$, because $n'/n\ge1-4k^3/n$, and by (2.2) the
deletion costs at most $X_0+C_1 < 3$ apart from the records. A *record* of the point pair $yz$ is a
point $\omega$ in whose link $y$ and $z$ have two incompatible, that is disjoint, common rows $A,B$,
equivalently $\lbrace\omega\rbrace\cup A$ and $\lbrace\omega\rbrace\cup B$ are both common
completions of $\lbrace y\rbrace$ and $\lbrace z\rbrace$ and $A\cap B=\emptyset$.

**The expected number of records of one pair is at most four.** Let $\mathcal I$ be the family of
common completions of $\lbrace y\rbrace$ and $\lbrace z\rbrace$. Its members have $p$ points and
intersect pairwise by Lemma 1. Let $\zeta$ be the least size of a set that meets every member.

- $\zeta\le1$: only the common point can be a record, so allow one.
- $\zeta\ge3$: branching three times — start from the empty set and extend every partial choice by
  each point of a member that avoids it — covers $\mathcal I$ by at most $p^3$ triples. A record
  needs a witness through its record point, the witness contains one of the triples, and its row is
  the witness minus the record point, so the cost is at most $p^4\mu_2 < 1$, which includes the
  choice of the record point.
- $\zeta=2$: let $\lbrace g_1,g_2\rbrace$ be a cover and consider the members that avoid $g_1$, with
  $g_2$ removed from each.
  - Suppose they have a common point $g_3$ and that some member of $\mathcal I$ avoids both $g_2$
    and $g_3$. Then allow one record at $g_1$. At $g_2$ and at $g_3$ some witness must avoid
    $g_1$, so its row contains the
    other of the two points and meets the fixed member, which costs at most $2p\mu_2$. For a record
    point $\omega\notin\lbrace g_1,g_2,g_3\rbrace$, take its two witnesses
    $\lbrace\omega\rbrace\cup A$, $\lbrace\omega\rbrace\cup B$ and let
    $\lbrace\omega\rbrace\cup A$ be one that avoids $g_1$, which exists because $A$ and $B$ are
    disjoint. Then $A$ contains $g_2$ and $g_3$, so the expected number of such rows $A$ is at most
    $\mu_2$. Fix $A$. Let $\omega'$ be another record point with the same row $A$, and let
    $\lbrace\omega'\rbrace\cup B'$ be its second witness. Then
    $\lbrace\omega\rbrace\cup A$ and $\lbrace\omega'\rbrace\cup B'$ are common completions, so they
    meet. Now $A\cap B'=\emptyset$ and $\omega'\notin A$, so $\omega\in B'$. Also $B'$ avoids $g_2$,
    being disjoint from $A$, hence $\lbrace\omega'\rbrace\cup B'$ contains $g_1$, and
    $g_1\in B'$ because $\omega'\ne g_1$, and $\omega\ne g_1$. So every record point with row $A$
    lies in $\lbrace\omega'\rbrace\cup(B'\setminus\lbrace g_1\rbrace)$, a set of $b$ points, and the
    cost is at most $b\mu_2$. In total at most $1+(2p+b)\mu_2$.
  - Otherwise every member contains at least two of $g_1,g_2,g_3$. Two witnesses of one record
    point meet only in that point, while each of them contains two of the three points and so they
    share one of $g_1,g_2,g_3$. Hence only those three points can be records, and we allow three.

Since $\mu_2 < 2k^2/n\le2/k^5$, every case is below $4$.

**Dense triples.** Call a triple of points *dense* if the density of $\mathcal F$ through it exceeds
$1/10$. Suppose no triple is dense. Fix a point pair $yz$, let $\varsigma_i$ be the conditional
proportion of $b$-sets through the point $i$ that complete $yz$, so $\varsigma_i\le1/10$ for every
$i$ off the pair and $\sum_i\varsigma_i=nd(yz)$, where $d(yz)$ is the proportion of all $b$-sets
that complete $yz$. Averaged over the pairs, $nd(yz)$ is at most $nM/N\le k+1$. This is an upper bound
and not an identity, the missing factor being $\binom{n-b}2/\binom n2$. Each point carries at most
$b$ trials, with conditional success probability at most $2\varsigma_i$ by the exposure bound of
2.2, so the probability that at least $b/2$ of them succeed is at most $2^b(2\varsigma_i)^{b/2}$ by
a union bound over the sets of $\lceil b/2\rceil$ trials. Summing over the points and averaging over
the pairs, this happens anywhere with probability at most $10(k+1)(2/\sqrt5)^b < 0.01$, so the
expected number of surviving rows per pair is at most $0.51b$. This contradicts $0.98k-7$.

So a dense triple $T_0$ exists. By Lemma 17 a $(k-1)$-set with extension density at least $0.05$ has
$\sum_{i\in T}e_i > 0.997$, because $f(0.05)\ge1-20/k-0.95^p$ and
$20/k+0.95^p+\varepsilon_0 < 0.003$. A random $(k-1)$-set through $T_0$ has extension density at
least $0.05$ with probability at least $0.05$, since the mean of that density is above $1/10$ and it
never exceeds $1$, while the expected value of $\sum_{i\in T\setminus T_0}e_i$ is at most
$k/(n-3)$. So some such $T$ has extension density at least $0.05$ and
$\sum_{i\in T\setminus T_0}e_i < 0.001$, whence $\sum_{i\in T_0}e_i > 0.996$ and some point has
degree above $0.3S$. Repeating the argument with that single point in place of $T_0$ gives a point
$x$ with

$$d_x > 0.99S. \qquad (2.8)$$

### 2.7 Finishing when $v\ge100k^3$

By (2.5) or (2.8) we have $\delta=m/S < 0.011$ in the whole range $n > 101k^3$. Suppose $m\ge2$. By
2.3 and $w(5)\le m$ — the largest intersection is at least $5$, since the bracket of (2.3) is below
$1.01$ and $(k-1.01)w(i) > k-1$ for $i\le4$ — we have

$$m\ge w(5)\ge\frac{v^4}{30},\qquad \eta_2\le\frac{3k}v .$$

Let $U$ be the set of points $\neq x$ that are heavy as singletons and $W$ the other points off $x$,
and $u=|U|$. Every trace has at most one extension to an outside edge by a point of $W$, as in
Section 8 of PROOF.md. Each point of $U$ lies in at least the fraction $0.49$ of the traces through
it as a missing trace, because $w(k-1)/\binom{v-1}{k-2}\ge1-k(k-2)/(v-k+2)\ge0.98$. For a set
$Z\subseteq U$ of $yv/p$ points a uniform trace meets $Z$ with probability at least $y-y^2/2$, by
the first two terms of inclusion and exclusion, and it meets $Z$ and is present with probability at
most $0.51y$, by summing over the points of $Z$. Hence $\delta\ge0.49y-y^2/2$, which is false for
$y\in[0.04,0.05]$. Taking $Z$ of the first possible size excludes $pu/v\ge0.04$, and then
$\delta\ge0.465pu/v$ gives

$$\frac uv\le\frac{3\delta}p .$$

Discard the outside edges that meet $U$. Every such edge that also meets $W$ has at least one
incidence at a point of $U$, and the number of those incidences is at most

$$\sum_{i=1}^p\frac i{k-i}\binom ui\binom{v-u}{p-i}\le\frac{uS}{v-u-k+2}$$

by shifting $i$ down by one, exactly as in (8.2) of PROOF.md, which is at most $3m/p$ here. The
edges inside $U$ number at most $\binom up+r$ by induction. Both bounds together are below
$0.01m$, so more than $0.99m$ edges
remain, and since the missing traces absorb at most $m$ incidences, more than $0.9km$ of the
incidences of the remaining edges are *good*: deleting the point leaves a present trace.

Let $\Delta_i$ be the largest number of remaining edges through a common set of $i$ points. Off a
fixed $i$-set there are at most $m\eta_i$ heavy extensions, and any two of the others meet beyond the
$i$-set. Fixing one of them and counting the others through its $k-i$ further points gives
$\Delta_i\le1+m\eta_i+(k-i)(\Delta_{i+1}-1)$, so with $\Delta_k=1$ and
$\eta_i\le2(k/(v-2k))^{i-1}$,

$$\Delta_3\le1+3m\Bigl(\frac kv\Bigr)^2 .$$

At each point $\alpha$ the good edges with $\alpha$ removed intersect pairwise, by the rule for
differences. Fix one of them and group the good pairs $(\alpha,A)$ by a point $\beta\ne\alpha$ of
$A$ in that fixed edge. There are at most $vp$ groups. Inside a group remove $\alpha$ and $\beta$
from each edge. The light remainders intersect pairwise, so fixing one of them bounds their number
by $k\Delta_3$. For $j$ heavy remainders, the number $e$ of ordered disjoint pairs among them is at
least $j(j-k\Delta_3)$, so $j\le k\Delta_3+\sqrt e$, and two disjoint heavy remainders have at most
one common completing pair, because such pairs intersect by Lemma 1 and the rule for $W$ makes them
a matching. Hence $\sum e\le2(m\eta_2)^2$ over all groups, and Cauchy–Schwarz gives

$$0.9km < 2vpk\Delta_3+\sqrt{2vp}\,m\eta_2 < 0.2km,$$

because $2vp\Delta_3/m\le60p/v^3+6pk^2/v\le0.07$ and
$\sqrt{2vp}\eta_2/k\le3\sqrt{2p/v} < 10^{-4}$. This contradiction shows $m\le1$.

### 2.8 Assembly, and where $10^4$ comes from

For $c=1$ and for $2\le c\le1.1k$ the point of 2.4 has $m\le1$. For $3.1k\le n\le101k^3$ this is
2.5. For $101k^3 < n\le k^7$ the bound (2.5) gives $\delta < 0.011$ at the point of maximum degree,
and 2.7 applies. For $n\ge k^7$ the bound (2.8) gives $\delta < 0.011$ at the point of 2.6, and 2.7
applies again. In every case Lemmas 3 and 4 of PROOF.md finish the induction step, which also
settles the equality cases. $\square$

The threshold $10^4$ is set by the constants $0.05$ and $0.003$ of the dense-triple step in 2.6:
the argument needs $20/k+0.95^{k-1}+\varepsilon_0$ to stay below $0.003$, and the other displays of
this section still hold at $k=500$, $700$ and $1000$ on a grid of $n$ up to $k^7$. That is an
observation, not a proof, and the section is written for $k\ge10^4$ only. Nothing else in it is
tight.

## 3. All n for k from 10 to 31

The spectral route of PROOF.md, Sections 4 to 6 stops at about $n=k\sqrt{\binom{2k}k/2}$, and the
random partitions of Section 9 need $k\ge32$. For $10\le k\le31$ the following argument starts at
the first $n$ that the earlier text leaves open and has no upper limit, so the ranges join. We use
strong induction on $n$ from there on and show that some point has $m\le1$.

**Locating large degrees.** Let $D_0$ be a set of at most $p$ points with $\sum_{i\in D_0}e_i\le z$.
If $f(A)\ge\varepsilon_0+z$ and $f(1) > \varepsilon_0+z$, then the chord of the increasing concave
$f$ over $[A,1]$ bounds the density of $\mathcal F$ through $D_0$ by

$$A+\frac{(1-A)j_0}{f(1)-\varepsilon_0-z},\qquad j_0=\frac{p-|D_0|}{n-|D_0|}, \qquad (3.1)$$

because by Lemma 17 the additional excess on $T\setminus D_0$, whose mean is at most $j_0$, has to
make up the difference. All error terms may be taken at the first open $n$.

The program finds, for each $k$, that no point has normalized degree $z\in[0.141,0.845]$: for a
singleton, (3.1) with that $z$ returns a bound below $z$ itself. The interval is split at $0.2$,
$0.5$ and $0.8$, and on each piece it suffices to test the two endpoints, by concavity. Suppose then
that every degree is below $0.141S$. Applying (3.1) to triples with $z=0.181$ and $z=0.322$ gives
bounds $\rho_1$ and $\rho_2$: a pair $y,z'$ with $e_y+e_{z'}\le0.04$ has every triple through it of
density at most $\rho_1$ and every triple through $y$ of density at most $\rho_2$, and at most the
fraction $50/n$ of the pairs is *exceptional*, that is fails $e_y+e_{z'}\le0.04$.

**Rows.** The design of 2.2 is used with the field orders $8,9,11,13,16,17,19,23,25,27,29,31$ that
are at least $b$. A short integer check adds squares of allowed orders until a full run of the
smallest square's length is reached, after which every larger number of points is attainable, and it
tests the loss at the largest $n$ of each block with a fixed $\lfloor n/b\rfloor$. The outcome is
$n'/n\ge0.984$, which is what is substituted in $I$.

**Records.** Put $\theta_1=n/(n-b^2)$. Conditioning two independent rows on being disjoint costs at
most $\theta_1$ by a union bound. For a fixed pair $yz$, the expected number of records is at most
the maximum of the bounds below, which refine 2.6 by using the density bounds $\rho_1,\rho_2$ in the
case $\zeta=2$.

- $\zeta\le1$: one. $\zeta\ge4$: $p^5\mu_3$, by branching four times.
- $\zeta=3$: branch on a minimum cover and twice more, which gives at most $3p^2$ triples. Call a
  triple *frequent* if more than $p\binom n{b-3}$ members of $\mathcal I$ contain it. The members
  with no frequent triple cost at most $3p^4\mu_3$. Every frequent triple meets every member, and
  two frequent triples meet. If they all share a point, allow one more record, and otherwise there
  are at most $9p$ of them, since at most $3p$ pass through any point and at most $p$ contain any
  fixed pair. Two frequent triples supporting one record meet exactly at the record point, so the
  cost is at most $3p^4\mu_3+\max(1,\theta_1(27p\mu_2)(3p\mu_2)/2)$.
- $\zeta=2$ with a cover $g_1,g_2$: as in 2.6, with the correction that a row determines at most $b$
  record points. If one of the two cross-intersecting families has a common point $g_3$ and some
  member avoids $g_2$ and $g_3$, the cost is $1+(2p+b)\mu_2$. If every member contains two of
  $g_1,g_2,g_3$, records occur only at those three points, and at $g_1$ a row through $g_2$ must
  complete $g_1y$, which for a nonexceptional pair has conditional probability at most $\rho_2$ by
  the triple $g_1g_2y$. With the exposure factors $\varphi_i$ this gives
  $3(1-\prod_{i=0}^{b-1}(1-\varphi_i\rho_2))$, and $3$ for exceptional pairs. If neither family has
  a common point, each is covered by at most $b^2$ pairs and at most $b\binom n{b-2}$ of its sets
  use any given point, which costs at most $\theta_1b\mu_2b^2(2\mu_2+n\mu_3)$ outside the cover,
  plus $\max(1+b^3\mu_3,2(2b\mu_2+b^3\mu_3))$ at the cover points, by the same argument with
  *popular* pairs in place of frequent triples.

**Surviving rows.** Write $\mathcal R$ for that maximum on nonexceptional pairs. For such a pair let
$\varsigma_i$ again be the conditional proportions, so $\sum_i\varsigma_i=nd(yz)$,
$\varsigma_i\le\rho_1$, and the mean of $nd(yz)$ over the pairs is at most $k+10^{-4}$. Bound the
number of surviving rows by $\sigma$ plus $\sum_i(Z_i-\sigma)^+$, where $Z_i$ counts the initial
successes through the point $i$. By the exposure bound, $Z_i$ is dominated by a sum of independent
indicators with parameters $\varphi_j\varsigma_i$, $0\le j < b$, and replacing these parameters by
their mean $\bar\varphi$ only increases the expected positive part, because equalizing two of them
increases the coefficient of their product, which is a nonnegative second difference of the payoff.
Since $g(\varsigma)=\mathbb E(\mathrm{Bin}(b,\bar\varphi\varsigma)-\sigma)^+$ is convex with
$g(0)=0$, the expectation is at most $\varsigma_ig(\rho_1)/\rho_1$. Take $\sigma=4$ up to $k=13$ and
$\sigma=\lceil b/2\rceil$ beyond, and allow $b$ survivors on exceptional pairs. The program checks
$\varphi_{b-1}\rho_2 < 1$ and

$$I > X_0+C_1+\mathcal R+\sigma+(k+10^{-4})\frac{g(\rho_1)}{\rho_1}+\frac{50}n(b-\sigma+3)$$

for $10\le k\le31$, at the first open $n$, since every error decreases and $I$ increases with $n$.
For $k=10$ the margin is above $0.039$. This contradicts the deletion bound, so some point $x$ has
degree above $0.845S$.

**Finishing near a star.** Now $\delta < 0.155$, which is far more than 2.7 allows, so the final
count is done with two changes: the outside edges that meet the exceptional points are discarded
before the groups are formed, which removes their number from the count, and the heavy-singleton
step is run with the exact constant

$$\alpha=\frac12\Bigl(1-\frac{k(k-2)}{v-k+1}\Bigr)$$

in place of $0.49$. For a subset of $U$ of size $yv/p$ a uniform trace meets it with probability at
least $1-(1-y/p)^p$ and meets it while present with probability at most $(1-\alpha)y$, so
$\delta\ge g_1(y)=1-(1-y/p)^p-(1-\alpha)y$. The program checks $g_1 > 0.155$ at $y=0.62$ and at
$y=0.62+p/v$, which by concavity excludes $pu/v\ge0.62$ and gives $u/v\le s_0\delta/p$ with
$s_0=0.62/g_1(0.62)$. The weighted count in the proof of Lemma 17, used on $v$ points with
$w=v-u$, then bounds the edges meeting both parts, and with $\binom wp/S\ge1-pu/(v-p+1)$ and the
inductive bound $\binom up+r$ inside $U$, at least $(1-\ell_0)m$ edges stay inside $W$, where

$$\ell_0=\frac{s_0}{pk}\left(\frac1{1-0.62/p}+\frac{pv}{v-p+1}\right)+\frac{s_0}p\Bigl(\frac{0.62}p\Bigr)^{p-1}.$$

At least $(k(1-\ell_0)-1)m$ incidences are good. With $\beta_k=0$,
$\beta_i=\eta_i+(k-i)\beta_{i+1}$ and $X'=v(\beta_3+1/w(5))$, so that $\Delta_3\le1+mX'/v$, the
group count of 2.7 in the form

$$\frac{\text{good}}{pm}\le pX'-(pX'-2bX'/p)\lambda+\sqrt{2v\lambda}\thinspace\frac{\eta_2}p,\qquad 0\le\lambda\le1, \qquad (3.2)$$

where $\lambda$ is the fraction of points whose good link has a common point, gives

$$\frac{k(1-\ell_0)-1}p\le pX'+\frac{\sqrt{8v}}{c+1},$$

and the program verifies the strict reverse at the first open $n$. The other tests weaken as $v$
grows, because $v/w(i)$ decreases for $i\ge2$ and $s_0$ decreases. So $m\le1$, and with Lemmas 3 and
4 the induction closes. The program is
[scripts/astra/verify643c.py](scripts/astra/verify643c.py). See
[scripts/README.md](scripts/README.md).

## 4. The ends for small k

For these $k$ the spectral induction of the earlier text can be carried four to five steps further,
to $n=55,128,289,641$, which are the last sizes before its centre bound exceeds $S/2$. At each new
size the earlier text's pointwise test forbids an intersection of $k-1$ points among the outside
edges, so every trace has at most one extension, and its small-intersection test leaves
$3\le h\le k-2$. Two sharper estimates then close the step.

First, off a fixed $h$-set the remainders of the outside edges through it are **disjoint**, so for
$j\ge2$ of them the missing degrees add up to at least $jw(h)/2$, while a missing trace can use at
most $\lfloor p/(k-h)\rfloor$ remainders. Hence $\Delta_h\le m\cdot2\lfloor p/(k-h)\rfloor/w(h)$.
For $k=5$ and $h=3$ two remainders fit into one trace, which gives the better
$2/(w(3)-\lfloor(v-3)/2\rfloor+1)$. For $3\le i < h$, at most
$P_i=\lfloor\binom pj/\binom{i-1}j\rfloor$ sets of $k-i$ points inside $p$ points meet pairwise in at
most $h-i$ points, where $j=\max(0,i+h-k)$, because the complements of size $i-1$ have pairwise
intersections at most $i+h-k-1$ and their $j$-sets can be packed. So a missing trace contains at
most $P_i$ of the remainders at level $i$, and the recursion becomes
$\Delta_i\le m(2P_i/w(i)+(k-i)\cdot{}\ldots)$, giving $\Delta_3\le mX/v$ with $X=v(D_3+1/w(h))$,
where the last term is omitted for $h=3$.

Second, (3.2) with $W$ the whole of $X$ and at least $kq-m\ge pm$ good incidences, after completing
the square in $\sqrt\lambda$, gives

$$1\le pX-\Bigl(pX-\frac{2bX}p\Bigr)\lambda+\sqrt{2v\lambda}\thinspace\frac{\eta_2}p\le pX+\frac{2v\eta_2^2}{4p^2(pX-2bX/p)} .$$

For every $n$ and $h$ in question the right side is at most $0.877$, $0.785$, $0.630$ and $0.409$
for $k=5,6,7,8$, which is the contradiction. The sizes $56,129,290,642$ are exactly where the
exclusion of an intersection of $k-1$ points fails, so this is where the method stops.

## 5. Restarting without induction

The three bounds $n\ge10^6$ for $k=7$, $n\ge60000$ for $k=8$ and $n\ge20000$ for $k=9$ use **no
hypothesis at $n-1$**, so they do not silently cross the gap below them. The rows, the deletion and
the record bounds of 2.2 and 2.6 are used with $b$ layers and copies of field order $5,7,7$
respectively. Every upper bound is frozen at the cutoff, and a difference of two varying upper bounds is
never taken.

Writing $I_0$ for $I$ with $n'/n$ replaced by $1-bs^2/n$ and $\mathcal R_0$ for the maximum of the
record bounds with $3$ in the case where every member contains two of a triple, every family
satisfies $|\mathcal F|/S\le(b+X_0+C_1+\mathcal R_0)/I_0$, since each pair retains at most $b$ rows.
On a ground set of $N_2$ points with $N_2 < n/a_0$, where $a_0=8$ for $k=7$ and $a_0=3$ otherwise,
this is replaced by Füredi's bound: an admissible family there has at most $3.5\binom{N_2}p$
members. That bound is quoted from a secondary source (Pikhurko and Verstraëte) and is the only
external input anywhere in this repository. It is needed only in this section, and the coarse
estimate above could replace it for $N_2$ above $375$, $698$ and $1029$ respectively, with
$\binom{N_2}k\le\binom{N_2}p$ below that.

With $|\mathcal F|\le\Phi S$ available from the coarse estimate, the proof of Lemma 17 runs with

$$f(a)=\mu-\frac1k\sum_{i=0}^{k-1}(1-a)^i-\Phi(1-a)^p,\qquad \varepsilon_0=\frac p{n-p}+\frac{3.5-\Phi}{a_0^p},$$

where $\mu S$ is the size under consideration and $e_i=d_i/S$ is used with no baseline subtracted,
so $\sum_ie_i\le k(\mu+10^{-6})$. The parameters of the four stages, one auxiliary and three final,
are in [scripts/astra/ends643c.py](scripts/astra/ends643c.py). Two estimates are sharpened for this
range: the record bound in the triangle case, where the two cover points are required to be joined
by a row or to have meeting rows, which has probability at most $(b(b-1)+1)^2/(n-1)$, and the bound
on surviving rows, where the proportions are grouped so that either at most $j_1$ of them exceed a
threshold, in which case their sum is controlled by $\binom{j_1}2(b-1)/(n-1)$, or the mean is large
enough to use $b-\sigma$ directly. The resulting inequality holds at each cutoff, which forces a
degree above $0.82S$. The local finish is that of Section 3, with the concave comparison

$$2\delta\ge2-2(1-y/p)^p-y(1-y/p)^{p-1}-(1-\alpha)y$$

in place of $g_1$, obtained by comparing the number of points of a random trace in a subset of $U$,
capped at two, with independent trials. Averaging two weights of the population preserves the payoff
when one position is sampled and decreases it when both are, by concavity. A degree above $0.82S$
means $\delta < 0.18$, and the inequality of Section 3 then gives $m\le1$. The verification is
[scripts/astra/ends643c.py](scripts/astra/ends643c.py), whose margins at the three cutoffs are
$0.026$, $0.078$ and $0.070$. No hypothesis at $n-1$ is used anywhere in this section.

## 6. What is left

The gaps in the table below are closed by [EXTENSION_K4.md](EXTENSION_K4.md). Its Part I covers
$k=5,\dots,9$ from $n=56,129,290,642,1404$ on and $k=4$ from $n=126$ on, and its Part II covers
$k=4$ with $24\le n\le125$. The table records what this file and the earlier texts prove on their
own.

| $k$ | Proved, here and in the earlier texts | Still open in these explicit bounds |
|---:|---|---|
| $\ge10$ | all $n\ge2k+1$ | none |
| 9 | $19$ to $1403$, and $n\ge20000$ | $1404$ to $19999$ |
| 8 | $17$ to $641$, and $n\ge60000$ | $642$ to $59999$ |
| 7 | $15$ to $289$, and $n\ge10^6$ | $290$ to $999999$ |
| 6 | $13$ to $128$ | $n\ge129$ |
| 5 | $11$ to $55$ | $n\ge56$ |
| 4 | $9$ to $23$ | $n\ge24$ |

We expect the formula and the classification to hold throughout the open ranges, and for each fixed
$k\ge4$ they are known for all sufficiently large $n$ (Huang, Ma and Yang, and Liu), with no explicit
threshold. For $k=4,5,6$ we have no effective cutoff at all. The open ranges are limits of the
method, not places where anything is known to fail: no counterexample is known in them, and the
searches reported in [referees/review_A.md](referees/review_A.md),
[referees/review_B1.md](referees/review_B1.md) and
[referees/review_C.md](referees/review_C.md) found none.

Why the gaps sit where they do. Below, the spectral centre bound of the earlier text becomes weaker
than $S/2$ at $24,56,129,290,642$ for $k=4,\dots,8$, and for $9\le k\le31$ already at the first open
$n$. Above, the dense-triple step of PROOF.md, Section 9.3 is what fails: for $4\le k\le7$ it leaves
at most one surviving row, too few even for the witness count, and for $8\le k\le31$ its binomial
estimate

$$(k+1)\sum_{i=0}^4\binom{k-2}i(0.62)^{k-3-i}(0.38)^i$$

exceeds $0.214$, against the $1-4.03/5=0.194$ that is available. That failure does not improve as
$n$ grows, which is why Sections 3 and 5 replace the step rather than restart it earlier: at the
first open $n$ for $k=7,8,9$ even the cost of Section 5 already exceeds $k$.

For $k=3$ the formula is false for some $n$. See the remark in PROOF.md, Section 12.

## 7. Remarks

**Two proofs.** For $k\ge10^4$, Section 2 and PROOF.md prove the same statement there by different
routes. Section 2 is shorter, needs no computation, and has one referee, while PROOF.md covers $k\ge32$
and has two. Neither has been read by a human expert.

**What the computations do.** Sections 3, 4 and 5 are verified in exact arithmetic by
[scripts/astra/verify643c.py](scripts/astra/verify643c.py) and
[scripts/astra/ends643c.py](scripts/astra/ends643c.py), which build on
[scripts/astra/verify643b.py](scripts/astra/verify643b.py). The ranges for $k\le31$ of the latter
are checked a second time by an independently written program,
[scripts/referee/small_k.py](scripts/referee/small_k.py). Section 2 needs no program.
[scripts/README.md](scripts/README.md) says which program supports which claim.

**Sources of the ideas.** Those of PROOF.md, Section 12 apply here too. In addition:

- Lemma 17 and the chord bound (3.1) are the way large degrees are produced without the spectrum.
  The underlying count — every $(k-1)$-set has at most one extension in common with a fixed one —
  is Lemma 1, which is the switching argument of Huang, Ma and Yang and of Liu.
- The row design with pairwise meeting rows through a common point replaces the independent random
  partitions of PROOF.md, Section 9. The link deletion is again that of Huang, Ma and Yang, with the
  explicit cost (2.2).
- The notation and all quoted lemmas are those of PROOF.md. The references are in
  [README.md](README.md#references).
