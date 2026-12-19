# #643 | Distinct disjoint unions on at most three times the edge size

*This is the text as it was submitted for review, by GPT-6.3 Astra (OpenAI). Edited for publication: file names were changed to those used in this repository, and links to programs that this repository does not carry were turned into plain names. Braces inside math were written as `\lbrace` and `\rbrace`, so that GitHub renders them. Nothing else was changed, so the statements about the literature are the author's own at the time of writing, and [README.md](../README.md) says what we found and what is known. The reports on this text are review_A.md. For how to run the programs see [scripts/README.md](../scripts/README.md).*

**PROVED** (finite arithmetic checked below). Let $k\ge6$ and $2k+1\le n\le3k$. Call a family of distinct $k$-sets admissible if the unions of its unordered disjoint pairs are all different. Its maximum size is
\[
 \binom{n-1}{k-1}+2 .
\]
Thus the page's **forcing threshold** is $f(n;k)=\binom{n-1}{k-1}+3$. At $n=2k$ the maximum is $\frac12\binom{2k}k+1$ by taking one member of each complementary pair and one extra. At smaller $n$ no disjoint pair exists.

**PROVED**. In the stated range the only maximum families, up to permutation, are

1. a full star at $x$ and two disjoint edges avoiding $x$,
2. only for $n=3k$, the same construction with one star edge $\lbrace x\rbrace \cup Y$ removed and a third outside edge $Y\cup\lbrace v\rbrace $ inserted. Here $Y$ consists of the $k-1$ points outside the first two edges and $x$, and $v$ belongs to one of those two edges.

**CONDITIONAL** (literature scope). The explicit simultaneous range is new as far as I found. The formula and types are those in [Huang, Ma and Yang, Thm 1.2](https://arxiv.org/pdf/2609.37744), stated for sufficiently large $n$ for each fixed $k$. See [README.md](../README.md) for what was searched and what is known. Nothing from their proof is required here.

## Proof — PROVED

Write $n=2k+c$, $1\le c\le k$, and put
\[
 N=\binom nk,\quad S=\binom{n-1}{k-1},\quad B=\binom{n-2}{k-1},
 \quad W=\binom nc,\quad D=\binom{n-k-1}{k-1}.
\]
Consider an admissible family of size $M=S+2$. It spans **at most $W$ disjoint pairs** since each has a different $c$-set as the complement of its union. We first find a point in almost all the edges. Then we count the star edges that would have to be absent if too many edges avoided that point.

### 1. A spectral estimate

Use the unnormalised Euclidean norm on functions on the $N$ sets. Let $A$ sum a function over sets disjoint from the argument, $f$ be the family indicator, and $g$ its orthogonal projection onto the span of the $n$ point indicators. Constants belong to this span. Put
\[
 V=M-M^2/N,\quad G=D-\binom{n-k-3}{k-3},\quad E=(2W-2D)/G,\quad t=4E/B .
\]
Then $\|f-g\|^2\le E$.

Indeed, for $0\le j\le k$ let $U_j$ be spanned by $u_J(X)=1_{J\subseteq X}$ for $|J|=j$. These spaces are nested by summing over one-point extensions, and $U_k$ is the whole space. Excluding $J$ gives
\[
 Au_J=\binom{n-k-j}{k-j}\sum_{I\subseteq J}(-1)^{|I|}u_I .
\]
Symmetry therefore gives eigenvalue $(-1)^j\binom{n-k-j}{k-j}$ on $U_j\ominus U_{j-1}$ for $j\ge1$. The magnitudes decrease, the eigenvalue on constants is $D_0=\binom{n-k}k$, and $D_0+D=ND/S$. Thus
\[
 2W\ge f^TAf\ge (D_0+D)M^2/N-DM+G\|f-g\|^2
 = 2DM/S+G\|f-g\|^2 .
\]
This proves the estimate.

### 2. Locating the center

Write $d_i$ for point degrees. The Gram matrix of the point indicators has diagonal $S$ and off-diagonal $S-B$. Consequently
\[
 g(X)=M/N+\sum_{i\in X} b_i,\qquad
 b_i=(d_i-kM/n)/B,\quad
 \sum b_i=0,\quad V-E\le B\sum b_i^2\le V .
\]
For distinct $i,j$, compare the $B$ pairs obtained by adjoining $i$ or $j$ to the same $(k-1)$-set outside them. The differences of $f$ take values in $\lbrace -1,0,1\rbrace $ and have mean $b_i-b_j$. The sum of squared deviations from the mean is at most $2E$ by applying $(a-b)^2\le2a^2+2b^2$ to the projection errors on these disjoint pairs of inputs. With $\delta=|b_i-b_j|\le1$, it is at least $B\delta(1-\delta)$ since the second moment is at least the absolute mean. Thus $\delta\le t$ or $\delta\ge1-t$.

Sections 5 and 6 verify
\[
 0\le t<1/3,\qquad nBt^2/4<V-E,\qquad
 2(n-2)B(1-t)^2/n>V,\qquad kM<(n-1)B(1-t). \tag{1}
\]
Closeness within $t$ is an equivalence relation since $2t<1-t$. There are at most two classes by the bound 1 on the full diameter. There cannot be just one, since the variance in an interval of length $t$ is at most $t^2/4$ (compare with its midpoint). If both classes have size at least two, $\sum b_i^2=n^{-1}\sum_{i<j}(b_i-b_j)^2$ contradicts the third inequality. A lone low point would force total degree at least $(n-1)B(1-t)$.

Hence a high point $x$ satisfies $nd_x-kM\ge(n-1)B(1-t)$. Using $(n-1)B=(n-k)S$, the number $q=M-d_x$ of outside edges satisfies
\[
 q\le Q_0=\left\lfloor\frac{2(n-k)+4(n-1)E}{n}\right\rfloor .
\]
Precisely $m=q-2$ star edges are missing.

We can reduce an integer upper bound $Q$ on $q$ in two ways.

* The vector $f-1_{x\in X}$ has $2q-2$ nonzero entries of absolute value one. The projection onto $U_1$ has constant diagonal $n/N$ by symmetry and trace (the Gram matrix is nonsingular). Each projected coordinate vector has norm $\sqrt{n/N}$. The triangle inequality and orthogonality give
\[
 E\ge (2q-2)-(2q-2)^2 n/N .
\]
Thus for $H=1-(2Q-2)n/N>0$ use $q\le 1+\lfloor E/(2H)\rfloor$.
* Each outside edge has $D$ disjoint partners in the full star, of which at most $m$ are missing. Thus $q(D-q+2)\le W$. When $D-Q+2>0$ use $q\le\lfloor W/(D-Q+2)\rfloor$.

### 3. The cost of two outside edges

For two outside edges $A_1,A_2$ meeting in $h$ points there are
\[
 w(h)=\binom{c+h-1}c
\]
sets $U$ of size $2k$ containing their union and $x$ (zero if $h=0$). For each such $U$, at least one of $U\setminus A_i$ must be missing. For fixed $i$ these complements are distinct across $U$. The two lists are disjoint since one contains $A_2\setminus A_1$ and the other avoids it. Therefore
\[
 m\ge w(h). \tag{2}
\]
For a total $a$ spread among $b$ boxes write
\[
 J(a,b)=b\binom{\lfloor a/b\rfloor}{2}+(a\bmod b)\lfloor a/b\rfloor .
\]
This minimizes the sum of binomial coefficients of order two of the occupancies, by transferring from larger to smaller whenever they differ by at least two. Any $z$ outside edges have a pair meeting in at least
\[
 h_z=\left\lceil J(zk,n-1)/\binom z2\right\rceil
\]
points by counting pairs through each point. If $q\ge z\ge4$ this forces $q\ge 2+w(h_z)$. Iterate starting at $z=4$.

### 4. A stronger counting test for small cases

For a remaining candidate $q$ set $P=\binom q2$ and $aP+b=J(qk,n-1)$ with $0\le b<P$. The number of pairs of outside edges counted with multiplicity over all $2k$-sets $U$ containing $x$ is at least
\[
 Z=P w(a)+b\binom{c+a-1}{c-1} .
\]
Indeed the sum of their intersection sizes is at least $aP+b$, and $w$ has nonnegative nondecreasing first differences. Put $L=\max\lbrace 0\le h<k:w(h)\le m\rbrace $ over integers and
\[
 R(v)=\max\{1\le j\le q:J(jk,v)\le L\binom j2\}.
\]
At most $R(v)$ outside edges lie in any $v$ points by (2) and counting intersections.

Let $T$ count disjoint pairs consisting of an outside edge and a **missing** star edge. If $U$ contains $j$ outside edges then at least $j-1$ of their complements in $U$ are missing. Also $j\le d=R(2k-1)$. Hence $2\binom j2$ is at most $d$ times the number of missing complements there. Each disjoint pair counted by $T$ determines its $U$, so $T\ge\lceil2Z/d\rceil$. Two distinct missing edges have union of size at least $k+1$, so at most $R(k+c-1)$ outside edges avoid both. Counting pairs of missing partners of each outside edge yields the necessary condition
\[
 J(\lceil2Z/d\rceil,q)\le\binom m2 R(k+c-1). \tag{3}
\]

### 5. Finite verification — COMPUTED

For $6\le k<200$, all $1\le c\le k$, [verify643.py](../scripts/astra/verify643.py) verifies (1), then rules out $q\ge4$. It reduces $Q$ only while a displayed upper bound strictly improves it. It raises $z$ by (2) only when this strictly increases the lower bound under $q\ge4$. If the interval remains nonempty, every individual $q$ in it violates (3). All arithmetic is integral or rational. The proof does not rely on the experimental MILP.

Run python3 verify643.py in this directory. Expected output is

~~~text
parameter pairs 19885
pairs needing local count 14
individual q checks 558
OK
~~~

### 6. Uniform tail — PROVED

Suppose $k\ge200$. Put $P_c=W/D$. Then
\[
 P_c=\prod_{i=1}^c\frac{2k+i}{k+i-1}\le(2+1/k)^c<2^{c+1}.
\]
Since $G/D=1-(k-1)(k-2)/((k+c-1)(k+c-2))\ge c/(2k)$, we have $E\le4kP_c/c$. Also $N\ge4^k/(2k+1)$ by the largest term of the binomial sum, $B/N=k(n-k)/(n(n-1))\ge2/9$, and $2N/9\le V\le N/4$ since $1/3\le M/N\le2/3$. Thus
\[
 t\le 144k(2k+1)2^{-k}<1/n^2
\]
(the stronger inequality with $1/(9k^2)$ holds at 200 and the ratio of the two sides decreases). These bounds imply the first three inequalities in (1) directly. For the last, $(n-1)B-kM=cS-2k>B/n$ since $S\ge N/3$.

Since $Q_0\le2+4E$ and $E<B/(4n^2)$, the first reduction has $H>9/10$, so $q\le1+5E/9$. For $c=1$ we have $E=k+1$, hence $q\le k-1$. If $3\le q\le k-1$, concavity gives $q(k-q+2)\ge3(k-1)>2k+1=W$, impossible.

For $c\ge2$, we have $q\le3kP_c/c$. Now $D/P_c$ at $c=2$ is at least $k^2/10$ and increases with $c$ up to $k$, since the successive ratio is $(k+c)^2/((c+1)(2k+c+1))>1$. Thus $q\le D/2$, and the second reduction gives $q\le 2P_c$.

Suppose $q\ge4$. Among any four outside edges some pair meets in at least $k/6$ points, since the sum of pair intersections is at least $4k-(n-1)$. As $w(h)\ge h$, (2) excludes $4\le q\le20$. For $q\ge21$ the largest pair intersection $h$ satisfies, by Cauchy–Schwarz on their degrees on the $n-1$ available points,
\[
 h\ge \frac{q k^2/(n-1)-k}{q-1}>
 \frac{(q-3)k}{3(q-1)}\ge 3k/10 .
\]
For any such fixed $h$ we claim $\binom{c+h-1}c/P_c>2$ throughout $1\le c\le k$. Its minimum is at an endpoint. Indeed the factor at step $i$ is $(h-1+i)(k+i-1)/(i(2k+i))$, with numerator minus denominator $(h-1)(k-1)+i(h-k-2)$ decreasing in $i$. The endpoint $1$ is immediate.

For the endpoint $k$, set $u=\lfloor3k/10\rfloor$. In a binomial distribution of $k+u$ trials with success probability $3/13$, $u$ is a mode, since $\lfloor3(k+u+1)/13\rfloor=u$ (or compare adjacent terms). Hence
\[
 \binom{k+h-1}k\ge\binom{k+u}k
 \ge\frac{(13/10)^k(13/3)^u}{k+u+1}
 >\frac{2^k}{5(2k+1)} .
\]
Here $(13/10)^{10}(13/3)^3>2^{10}$. Also $\binom{3k}k\le(27/4)^k$ by the binomial probability at $1/3$, while $\binom{2k-1}k\ge4^k/(2(2k+1))$. Thus the ratio at $k$ is at least $(32/27)^k/(10(2k+1)^2)>2$, increasing from $k=200$. This proves the claim and contradicts $q-2\ge w(h)>2P_c$.

### 7. Equality and nonextension — PROVED

We have $q=2$ or $3$. In the former case (2) forces disjointness and the star is full. In the latter there is just one missing edge $\lbrace x\rbrace \cup Y$. Some two outside edges intersect since $n-1<3k$. Every intersecting pair meets in exactly one point by (2). Its union with $x$ gives the unique potential double decomposition involving those two outside edges as the respective parts avoiding $x$. Thus one member of the pair must be $Y$ plus the intersection point. There can be at most one outside edge containing $Y$, since $k-1>1$. Both other edges cannot meet that special edge, as they would then contain its same point outside $Y$ and intersect each other. So there is exactly one intersecting pair. Their three-edge union has size $3k-1$, forcing $n=3k$ and type 2.

Both types work. For a repeated union containing $x$ two distinct outside edges must lie in that union. This never occurs in type 1. In type 2 it occurs only for the intersecting pair and its unique possible union with $x$, where a necessary partner is missing. A repeated union avoiding $x$ would require four outside edges.

Finally, if there were an admissible family of size $S+3$, every single-edge deletion would have one of the displayed forms. All their centers agree. Indeed two such subfamilies with different centers would together contain at least $S+B-2>S+3$ edges, by counting the union of the two stars less at most two omissions. Deleting a star edge now shows the original family contained the full star, since even after deletion at most one is missing. Its three outside edges must be disjoint by the same union argument, impossible. Larger families contain a subfamily of size $S+3$. This completes the proof.


## Additional falsification tests — COMPUTED

Run python3 stress643.py. This separate checker scans individual $q$ from 4 through the looser $2+4E$ for $6\le k\le12$ and tests the maximum possible $T$ by binary search. It avoids the interval jumps in the proof checker. It also forms both proposed types on their applicable sizes for $k=6$, tests uniqueness of each disjoint union and checks every possible extra edge for a collision. These checks are supplementary.

~~~text
small inequalities OK
blocked additions 43394
~~~
