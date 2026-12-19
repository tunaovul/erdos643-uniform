# Disjoint pairs with distinct unions: the proof

This file proves the theorem stated in [README.md](README.md). It is self-contained. We assume elementary linear algebra and probability, and the inequalities of Cauchy–Schwarz and Markov. A finite number of cases is checked by a program, and [Section 11](#11-the-finite-part) says exactly which cases and which inequalities. No human expert has checked the proof, and it is not formalized. [EXTENSION.md](EXTENSION.md) lowers the threshold $k\ge32$ to $k\ge10$ and proves the same theorem for $k\ge10^4$ without any computation. It has one referee, where this file has two.

| Section | Content |
|---|---|
| [1](#1-the-theorem) | definitions, the theorem, the two constructions |
| [2](#2-overview) | overview, in one page |
| [3](#3-missing-traces) | missing traces, and five elementary lemmas |
| [4](#4-a-spectral-estimate) | a spectral estimate |
| [5](#5-the-range-from-2k1-to-3k) | the range $2k+1\le n\le3k$ |
| [6](#6-a-centre-for-n-above-3k) | a centre for $n > 3k$ |
| [7](#7-counting-inside-unions) | counting inside unions, $3k < n\le k^3$ |
| [8](#8-the-local-argument) | the local argument for $n > k^3$ |
| [9](#9-random-partitions) | random partitions, $n\ge\frac45k^7$ |
| [10](#10-end-of-the-proof) | end of the proof |
| [11](#11-the-finite-part) | the finite part |
| [12](#12-remarks) | remarks: small $k$, where 32 comes from, sources |

## 1. The theorem

Let $k\ge3$ and $n\ge2k+1$ be integers and $[n]=\lbrace1,\dots,n\rbrace$. All families below consist of $k$-element subsets of $[n]$, and their members are also called *edges*.

A family $\mathcal F$ is *admissible* if different pairs of disjoint edges have different unions. In detail: if $A,A',B,B'\in\mathcal F$ with $A\cap A'=B\cap B'=\emptyset$ and $A\cup A'=B\cup B'$, then $\lbrace A,A'\rbrace=\lbrace B,B'\rbrace$. Every subfamily of an admissible family is admissible.

Put $r=\lfloor(n-1)/k\rfloor$. We consider two constructions.

- **Type 1.** Take a point $x$, all $k$-sets that contain $x$ (the *full star* at $x$), and $r$ pairwise disjoint $k$-sets that avoid $x$.
- **Type 2.** This exists only if $k$ divides $n$. Start from a family of type 1. Since $n-1=kr+(k-1)$, the $r$ disjoint sets leave out a set $Y$ of exactly $k-1$ points other than $x$. Remove the edge $\lbrace x\rbrace\cup Y$ and add the edge $Y\cup\lbrace a\rbrace$, where $a$ is a point of one of the $r$ disjoint sets.

Both have $\binom{n-1}{k-1}+r$ edges.

> **Theorem 1.** Let $k\ge32$ and $n\ge2k+1$. Every admissible family of $k$-element subsets of $[n]$ has at most
>
> $$\binom{n-1}{k-1}+\left\lfloor\frac{n-1}k\right\rfloor$$
>
> members. Equality holds exactly for the families of type 1 and type 2.

In the notation of Erdős, $f(n;k)$ is the least number of edges that forces two different disjoint pairs with the same union, so $f(n;k)$ is this maximum plus 1.

*Proof that both types are admissible.* Suppose that $\lbrace A,A'\rbrace\ne\lbrace B,B'\rbrace$ are two pairs of disjoint edges with the same union $\Omega$. Then the four edges are different, because $A=B$ would give $A'=\Omega\setminus A=B'$.

Suppose first that $x\in\Omega$. Exactly one edge of each pair contains $x$, say $A'$ and $B'$. Then $A$ and $B$ are two different edges inside $\Omega\setminus\lbrace x\rbrace$, which has $2k-1$ points. So $A$ and $B$ avoid $x$ and intersect. In type 1 there are no such edges. In type 2 the only intersecting pair of edges that avoid $x$ consists of $Y\cup\lbrace a\rbrace$ and the edge $C$ with $a\in C$ from the matching. Their union has $2k-1$ points, so $\Omega=Y\cup C\cup\lbrace x\rbrace$. But then the partner of $C$ is $\Omega\setminus C=Y\cup\lbrace x\rbrace$, and this set is not in the family.

Now suppose that $x\notin\Omega$. Then all four edges avoid $x$. The edge $B$ lies in $A\cup A'$ and differs from both, so it meets both. The same holds for $B'$. This gives four intersecting pairs among edges that avoid $x$, but there is at most one. ∎

It remains to prove the upper bound and that there are no other extremal families.

## 2. Overview

**The goal.** Let $M=\binom{n-1}{k-1}+r$, and let $\mathcal F$ be admissible with exactly $M$ members. It is enough to find a point $x$ such that **at most one** $k$-set through $x$ is missing from $\mathcal F$. Two short lemmas (Lemmas 3 and 4) then show that $\mathcal F$ has type 1 or 2, and that no admissible family has $M+1$ members.

**The price of an intersection.** Fix a point $x$. Let $m$ be the number of $k$-sets through $x$ that are missing from $\mathcal F$, and $q$ the number of edges that avoid $x$. Since $|\mathcal F|=M$, we have $q=m+r$. The basic observation is this. If two edges $A,B$ avoid $x$ and share $h\ge1$ points, then they lie together with $x$ in many sets $\Omega$ of $2k$ points. For each such $\Omega$ the complements $\Omega\setminus A$ and $\Omega\setminus B$ both contain $x$, and they cannot both be in $\mathcal F$. So every intersecting pair of outside edges costs missing edges at $x$, at least $\binom{n-2k+h-1}{h-1}$ of them. On the other hand, more than $r$ outside edges cannot be pairwise disjoint. We play these two facts against each other.

**Finding a centre.** We first need some point $x$ for which $m$ is small compared with $\binom{n-1}{k-1}$. There are two methods, for different sizes of $n$.

- *Not too large* $n$. An admissible family has at most $\binom n{2k}$ disjoint pairs, one for each possible union. A family of this size with so few disjoint pairs must be close to a star. This follows from the eigenvalues of the disjointness relation.
- *Large* $n$. Here $\binom n{2k}$ is too large for this to say anything. We cut $[n]$ at random into blocks of $k-2$ points, do this $k-2$ times independently, and look at the triples (block, two further points) that form an edge. After a small number of deletions every pair of points belongs only to blocks that pairwise meet. Counting shows that for many pairs almost all possible blocks remain, and this forces dense triples of points. The dense triples meet pairwise and lead to a common point $x$.

**From a rough to an exact statement.** Suppose $m\ge2$ for this $x$. For moderate $n$ we count, over all sets of $2k-1$ points, the pairs of outside edges in this set. There are too many of them for the number of missing edges. For $n > k^3$ we look at one point $a$ at a time, and at the outside edges through $a$. They pairwise meet outside $a$, up to a small error, and this limits their number so strongly that the total is smaller than it has to be.

| Range of $n$ | Where $x$ comes from | How $m\le1$ follows | Sections |
|---|---|---|---|
| $2k+1\le n\le3k$ | spectral estimate | short count | 4, 5 |
| $3k < n\le k^3$ | spectral estimate and induction on $n$ | counting inside unions | 4, 6, 7 |
| $k^3 < n < \frac45k^7$ | spectral estimate and induction on $n$ | local argument | 4, 6, 8 |
| $n\ge\frac45k^7$ | random partitions | local argument | 8, 9 |

The spectral method works up to about $n=k\sqrt{\binom{2k}k/2}$. The method of random partitions starts at $\frac45k^7$. The two ranges overlap from $k=32$ on, and this is where the number 32 comes from.

## 3. Missing traces

From now on $k\ge4$ and $n\ge2k+1$, and

$$v=n-1,\qquad c=n-2k\ge1,\qquad r=\lfloor v/k\rfloor\ge2,\qquad S=\binom v{k-1},\qquad M=S+r .$$

For an integer $h\ge1$ put

$$w(h)=\binom{c+h-1}{h-1}=\binom{c+h-1}{c},\qquad\text{and}\qquad w(0)=0 .$$

So $w(1)=1$, $w(2)=c+1\ge2$, and $w$ is strictly increasing.

Let $\mathcal F$ be admissible and $x\in[n]$. Put $X=[n]\setminus\lbrace x\rbrace$, a set of $v$ points. The edges that avoid $x$ are called *outside edges*. Let $\mathcal H$ be the set of outside edges and $q=|\mathcal H|$. A *trace* is a $(k-1)$-element subset $Y$ of $X$. There are $S$ traces. A trace $Y$ is *present* if $Y\cup\lbrace x\rbrace\in\mathcal F$, and *missing* otherwise. Let $m$ be the number of missing traces. Then $|\mathcal F|=S-m+q$. In particular

$$q=m+r\qquad\text{if }|\mathcal F|=M. \qquad (3.1)$$

**Lemma 1 (common completions).** Let $A,B$ be different disjoint sets with $|A|=|B|=a$, where $1\le a < k$. Let $\mathcal I$ be the family of all sets $Z$ of $k-a$ points outside $A\cup B$ with $A\cup Z\in\mathcal F$ and $B\cup Z\in\mathcal F$. Then any two members of $\mathcal I$ intersect.

*Proof.* Let $Z,Z'\in\mathcal I$ be disjoint. Then $\lbrace A\cup Z,B\cup Z'\rbrace$ and $\lbrace A\cup Z',B\cup Z\rbrace$ are two pairs of disjoint edges with the same union. They are different, because $A\cup Z$ is neither $A\cup Z'$ nor $B\cup Z$. This contradicts admissibility. ∎

The members of $\mathcal I$ are called the *common completions* of $A$ and $B$.

**Heavy sets.** Let $1\le h < k$. A set $T\subseteq X$ with $k-h$ points is *heavy* if at least $w(h)/2$ missing traces contain it. For $h=1$ this means that $T$ is a missing trace.

**Lemma 2 (missing traces).** Let $A,B$ be different outside edges with $|A\cap B|=h\ge1$.

1. $m\ge w(h)$.
2. At least one of $A\setminus B$ and $B\setminus A$ is heavy.
3. For every $h$ with $1\le h < k$ there are at most $2m\binom{k-1}{h-1}/w(h)$ heavy sets of $k-h$ points. For $h=1$ there are exactly $m$.

*Proof.* We have $|A\cup B|=2k-h$, so $X\setminus(A\cup B)$ has $c+h-1$ points. Let $Z$ be a set of $h-1$ of these points. Then $\Omega=A\cup B\cup Z\cup\lbrace x\rbrace$ has $2k$ points. If $\Omega\setminus A$ and $\Omega\setminus B$ were both in $\mathcal F$, then $\lbrace A,\Omega\setminus A\rbrace$ and $\lbrace B,\Omega\setminus B\rbrace$ would be two different disjoint pairs with union $\Omega$. So at least one of the traces $(B\setminus A)\cup Z$ and $(A\setminus B)\cup Z$ is missing. There are $w(h)$ choices of $Z$, and the $2w(h)$ traces obtained in this way are all different: those of the second kind contain the nonempty set $A\setminus B$, and those of the first kind are disjoint from it. This proves (1). Moreover at least $w(h)/2$ missing traces are of the same kind, which gives (2). For (3), count the pairs (heavy set of $k-h$ points, missing trace that contains it). Each trace contains $\binom{k-1}{k-h}=\binom{k-1}{h-1}$ sets of $k-h$ points. ∎

**Lemma 3 (the last step).** Let $|\mathcal F|=M$, and suppose that $m\le1$ for the point $x$. Then $\mathcal F$ has type 1 or type 2.

*Proof.* If two different outside edges meet in $h\ge1$ points, then $w(h)\le m\le1$, so $h=1$ and $m=1$.

If $m=0$, then the $q=r$ outside edges are pairwise disjoint and the star at $x$ is full. This is type 1.

Let $m=1$ and let $Y$ be the missing trace. There are $r+1$ outside edges, and $k(r+1) > v$, so some two of them intersect. By Lemma 2 with $h=1$, every intersecting pair $A,B$ has $A\setminus B=Y$ or $B\setminus A=Y$. Two different outside edges that contain $Y$ would share $k-1\ge2$ points, which is impossible. So exactly one outside edge contains $Y$, say $A_0=Y\cup\lbrace a\rbrace$, and every intersecting pair has the form $\lbrace A_0,B\rbrace$ with $A_0\cap B=\lbrace a\rbrace$. If there were two such edges $B$, they would both contain $a$ and form an intersecting pair without $A_0$. So there is exactly one intersecting pair $\lbrace A_0,B\rbrace$. The $r$ outside edges other than $A_0$ are therefore pairwise disjoint, they cover $kr$ points, and none of these points is in $Y$. Hence $kr+(k-1)\le v$. By the definition of $r$ also $v\le kr+(k-1)$. So $v=kr+k-1$, which means that $k$ divides $n$, and $Y$ is the set of points of $X$ that the $r$ disjoint edges leave out. This is type 2. ∎

**Lemma 4 (nothing larger).** Suppose that for every admissible family on $[n]$ with exactly $M$ members there is a point $x$ with $m\le1$. Then every admissible family on $[n]$ has at most $M$ members, and those with $M$ members have type 1 or 2.

*Proof.* The second statement is Lemma 3. For the first one let $\mathcal F$ be admissible with $|\mathcal F|\ge M+1$. We may remove edges and assume $|\mathcal F|=M+1$. For each edge $e$ the family $\mathcal F\setminus\lbrace e\rbrace$ has a point $x_e$ at which at most one $k$-set is missing. Suppose that two different points $x,y$ occur in this way. At most one $k$-set through $x$ and at most one through $y$ is missing from $\mathcal F$, so

$$|\mathcal F|\ge2S-\binom{n-2}{k-2}-2=S+\binom{n-2}{k-1}-2 .$$

But $\binom{n-2}{k-1}\ge n-2 > \frac{n-1}k+3\ge r+3$ for $k\ge4$ and $n\ge2k+1$, so $|\mathcal F| > M+1$, a contradiction. Hence $x_e=x$ is the same point for all $e$. Let $e$ be an edge that contains $x$. It is missing from $\mathcal F\setminus\lbrace e\rbrace$, so no other $k$-set through $x$ is. Therefore $\mathcal F$ contains the full star at $x$. By Lemma 2(1) its $r+1$ outside edges are pairwise disjoint. This is impossible, because $k(r+1) > v$. ∎

So we have to prove the hypothesis of Lemma 4 for all $k\ge32$ and $n\ge2k+1$. The next lemma says that $m\ge2$ forces outside edges with a large intersection.

**Lemma 5 (small intersections).** Let $|\mathcal F|=M$ and let $1\le i < k/2$. Suppose that any two outside edges meet in at most $i$ points. Put

$$L(i)=1+\sum_{j=2}^i\frac{2j}{w(j)}\binom{k-1}{j-1}. \qquad (3.2)$$

Then $(k-L(i))m\le v-kr\le k-1$.

*Proof.* Consider the incidences $(p,A)$ with $p\in A\in\mathcal H$. There are $kq$ of them. Let $1\le h\le i$ and let $T$ be a heavy set of $k-h$ points. It lies in at most one outside edge, because $k-h > k/2 > i$. If it lies in the outside edge $A$, delete the $h$ incidences $(p,A)$ with $p\in A\setminus T$. Do this for all $h\le i$ and all heavy $T$. By Lemma 2(3) we delete at most $L(i)m$ incidences.

Every point $p$ is now in at most one remaining incidence. Indeed, let $p\in A\cap B$ for two outside edges, and let $h=|A\cap B|$, so $1\le h\le i$. By Lemma 2(2) one of $A\setminus B$, $B\setminus A$ is heavy, say $A\setminus B$. Then the incidences of $A$ with all points of $A\cap B$ were deleted. So $kq-L(i)m\le v$. Insert $q=m+r$. ∎

We use this as follows. Let $m\ge2$, and let $h$ be the largest intersection of two different outside edges. Lemma 5 with $i=1$ gives $h\ge2$, because $(k-1)m\le k-1$ is false. If $h=i$ with $2\le i < k/2$, then $m\ge w(i)$ by Lemma 2(1). So

$$h\ne i\quad\text{whenever}\quad(k-L(i))w(i) > k-1. \qquad (3.3)$$

**Lemma 6 (unions through the centre).** Let $D=\binom{v-k}{k-1}$, $K=\binom vk$ and $J=\binom{2k-1}k$. Then

$$q(D-m)\le\binom v{2k-1}=\frac{DK}J .$$

*Proof.* Each outside edge $A$ is disjoint from $D$ traces, and at least $D-m$ of them are present. Every present trace $Y$ disjoint from $A$ gives the disjoint pair $\lbrace A,Y\cup\lbrace x\rbrace\rbrace$, whose union is a $2k$-set that contains $x$. Different pairs have different unions, and there are $\binom v{2k-1}$ such sets. The identity follows from $\binom vk\binom{v-k}{k-1}=\binom v{2k-1}\binom{2k-1}k$. ∎

## 4. A spectral estimate

Besides $v,c,r,S,M,D$ we use

$$N=\binom nk,\qquad B=\binom{n-2}{k-1},\qquad G=D-\binom{v-k-2}{k-3}. $$

Since $D=\binom{v-k}c$ and $\binom{v-k-2}{k-3}=\binom{v-k-2}c$, we have $0 < G\le D$. We also note that

$$S=\frac knN,\qquad(n-1)B=(n-k)S,\qquad\binom{n-k}k=\frac{n-k}kD=\frac{ND}S-D. \qquad (4.1)$$

Let $\mathcal F$ be any family of $s$ sets with $k$ points, admissible or not. Let $f$ be its indicator function on the set of all $N$ $k$-sets, and let $d_i$ be the number of edges that contain the point $i$. We use the usual scalar product $\langle f,g\rangle=\sum_Af(A)g(A)$. For $I\subseteq[n]$ let $u_I(A)=1$ if $I\subseteq A$ and $u_I(A)=0$ otherwise. Let $\delta$ be the squared distance from $f$ to the linear span of the $n$ functions $u_{\lbrace i\rbrace}$.

**Lemma 7.** Let $e$ be the number of disjoint pairs in $\mathcal F$. Then

$$2e\ge\frac{Ds(s-S)}S+G\delta\qquad\text{and}\qquad\sum_{i=1}^n\Bigl(d_i-\frac{ks}n\Bigr)^2=B\Bigl(s-\frac{s^2}N-\delta\Bigr).$$

*Proof.* For $0\le j\le k$ let $U_j$ be the span of all $u_I$ with $|I|=j$. If $|I| < j$, then $\sum u_{I'}=\binom{k-|I|}{j-|I|}u_I$, where the sum is over all $I'\supseteq I$ with $j$ points. So $U_0\subseteq U_1\subseteq\dots\subseteq U_k$. The space $U_0$ consists of the constants, and $U_k$ is the space of all functions.

Let $\mathsf A$ be the symmetric operator that maps $g$ to the function $A\mapsto\sum g(A')$, summed over all $A'$ disjoint from $A$. Then $(\mathsf Au_I)(A)$ counts the $k$-sets that contain $I$ and are disjoint from $A$. This is $\binom{n-k-j}{k-j}$ if $I\cap A=\emptyset$, and 0 otherwise. By inclusion and exclusion,

$$\mathsf Au_I=\binom{n-k-j}{k-j}\sum_{I'\subseteq I}(-1)^{|I'|}u_{I'}\qquad(|I|=j).$$

So $\mathsf A$ maps $U_j$ to itself, and for $g\in U_j$ the function $\mathsf Ag-\lambda_jg$ is in $U_{j-1}$, where $\lambda_j=(-1)^j\binom{n-k-j}{k-j}$. If $g\in U_j$ is orthogonal to $U_{j-1}$, then so is $\mathsf Ag$, because $\mathsf A$ is symmetric and preserves $U_{j-1}$. Hence $\mathsf Ag=\lambda_jg$.

By (4.1), $\lambda_0=ND/S-D$. Further $\lambda_1=-D$. For even $j$ we have $\lambda_j\ge0$, and for odd $j\ge3$ we have $\lambda_j=-\binom{n-k-j}c\ge-\binom{n-k-3}c=-D+G$. Write $f=f_0+f_1+f_2$ with $f_0\in U_0$, $f_1\in U_1$ orthogonal to $U_0$, and $f_2$ orthogonal to $U_1$. Then $f_0=s/N$ has squared norm $s^2/N$, the squared norm of $f_2$ is $\delta$, and the three squared norms add up to $\langle f,f\rangle=s$. Therefore

$$2e=\langle f,\mathsf Af\rangle\ge\frac{ND}S\cdot\frac{s^2}N-Ds+G\delta=\frac{Ds(s-S)}S+G\delta .$$

For the second statement put $e_i=d_i-ks/n$, so $\sum_ie_i=0$. The functions $u_{\lbrace i\rbrace}$ have scalar products $\langle u_{\lbrace i\rbrace},u_{\lbrace i\rbrace}\rangle=S$ and $\langle u_{\lbrace i\rbrace},u_{\lbrace j\rbrace}\rangle=\binom{n-2}{k-2}=S-B$ for $i\ne j$. So the function $g=\frac1B\sum_ie_iu_{\lbrace i\rbrace}$ satisfies $\langle g,u_{\lbrace j\rbrace}\rangle=\frac1B(Se_j-(S-B)e_j)=e_j$, and it is orthogonal to the constants. Also $\langle f-f_0,u_{\lbrace j\rbrace}\rangle=d_j-\frac sNS=e_j$. So $f_1=g$, and the squared norm of $f_1$ is $\frac1B\sum_ie_i^2$. It equals $s-s^2/N-\delta$. ∎

An admissible family has at most one disjoint pair for each set of $2k$ points, so $e\le\binom n{2k}$. For an admissible family with $s=M=S+r$ members the lemma gives

$$\delta\le E:=\frac1G\left(2\binom n{2k}-\frac{DMr}S\right). \qquad (4.2)$$

In particular $E\ge0$. We also use the abbreviation

$$\Lambda=M-\frac{M^2}N,\qquad\text{so that}\qquad\sum_{i=1}^n\Bigl(d_i-\frac{kM}n\Bigr)^2=B(\Lambda-\delta). \qquad (4.3)$$

## 5. The range from $2k+1$ to $3k$

**Proposition 8.** Let $k\ge32$ and $2k+1\le n\le3k$, and let $\mathcal F$ be admissible with $|\mathcal F|=M$. Then there is a point $x$ with $m\le1$.

In this range $1\le c\le k$ and $r=2$.

### 5.1 Locating the point

Put $b_i=(d_i-kM/n)/B$ and $t=4E/B$. Suppose that the following four inequalities hold. We verify them in 5.3.

$$t < \tfrac13,\qquad\frac{nBt^2}4 < \Lambda-E,\qquad\frac{2(n-2)}nB(1-t)^2 >\Lambda,\qquad kM < (n-1)B(1-t). \qquad (5.1)$$

*Differences of degrees.* Let $i\ne j$ and $d=|b_i-b_j|$. Consider the $B$ sets $Z$ of $k-1$ points outside $\lbrace i,j\rbrace$, and let $\varphi(Z)=f(Z\cup\lbrace i\rbrace)-f(Z\cup\lbrace j\rbrace)\in\lbrace-1,0,1\rbrace$. The sum of $\varphi(Z)$ is $d_i-d_j$, since edges that contain both points or none of them do not contribute. So $\varphi$ has mean $b_i-b_j$. In particular $d\le1$. By the proof of Lemma 7, the orthogonal projection of $f$ to $U_1$ is the function $g(A)=M/N+\sum_{l\in A}b_l$. Hence $g(Z\cup\lbrace i\rbrace)-g(Z\cup\lbrace j\rbrace)=b_i-b_j$, and since $(y-z)^2\le2y^2+2z^2$,

$$\sum_Z(\varphi(Z)-(b_i-b_j))^2\le2\sum_A(f(A)-g(A))^2=2\delta\le2E .$$

The left side is $\sum_Z\varphi(Z)^2-Bd^2$, and $\sum_Z\varphi(Z)^2=\sum_Z|\varphi(Z)|\ge Bd$. So $d(1-d)\le2E/B=t/2$. If $t < d < 1-t$, then $d(1-d) > t(1-t)\ge\frac23t$, which is a contradiction. Therefore $d\le t$ or $d\ge1-t$.

*Classes.* Call $i$ and $j$ close if $|b_i-b_j|\le t$. This is an equivalence relation, because $2t < 1-t$. There are at most two classes, because three classes would give a difference of at least $2(1-t) > 1$.

- There is more than one class. Otherwise all $b_i$ lie in an interval of length $t$. Their sum is 0, so $\sum b_i^2\le nt^2/4$. But $B\sum b_i^2=\Lambda-\delta\ge\Lambda-E$ by (4.3), against the second inequality in (5.1).
- One of the two classes has only one point. Otherwise $\sum b_i^2=\frac1n\sum_{i < j}(b_i-b_j)^2\ge\frac1n2(n-2)(1-t)^2$. But $B\sum b_i^2\le\Lambda$, against the third inequality.
- This one point $x$ has the larger degree. The other points are close to each other, so they all have larger degree than $x$ or all have smaller degree. In the first case each of them has degree at least $d_x+B(1-t)\ge B(1-t)$, and $kM=\sum d_i\ge(n-1)B(1-t)$, against the fourth inequality.

So $d_x-d_i\ge B(1-t)$ for all $i\ne x$. Summing over $i$ we get $nd_x-kM\ge(n-1)B(1-t)$. With $q=M-d_x$ and $(n-1)B=(n-k)S$ this becomes $nq\le(n-k)(M-S)+(n-1)Bt$, that is

$$q\le\frac{2(n-k)+4(n-1)E}n. \qquad (5.2)$$

From now on $x$ is this point. Note that $q=m+2\ge2$.

### 5.2 Two more bounds

*A better upper bound.* The indicator $g_x$ of the full star at $x$ lies in $U_1$, and $f-g_x$ has $q+m=2q-2$ entries $\pm1$ and zeros elsewhere. Let $\Pi$ be the orthogonal projection to $U_1$. It commutes with permutations of $[n]$, so all its diagonal entries are equal. The dimension of $U_1$ is $n$, because the matrix of the scalar products $\langle u_{\lbrace i\rbrace},u_{\lbrace j\rbrace}\rangle$ has the eigenvalues $B$ and $nS-(n-1)B=kS$. So the diagonal entries are $n/N$, and $\Pi$ maps each unit vector to a vector of length $\sqrt{n/N}$. Thus $\Pi(f-g_x)$ has length at most $(2q-2)\sqrt{n/N}$, and

$$E\ge\delta\ge(2q-2)-(2q-2)^2\frac nN. \qquad (5.3)$$

*A lower bound.* For $z\ge2$ let $h_z$ be the smallest integer that is at least $\binom z2^{-1}$ times the minimum of $\sum_p\binom{a_p}2$ over all integers $a_p\ge0$, $p\in X$, with $\sum_pa_p=zk$. If $q\ge z$, take any $z$ outside edges and let $a_p$ be the number of them that contain $p$. Then $\sum_p\binom{a_p}2$ is the sum of the sizes of all pairwise intersections, so some two of the $z$ edges share at least $h_z$ points. By Lemma 2(1),

$$q=m+2\ge2+w(h_z)\qquad\text{if }q\ge z. \qquad (5.4)$$

### 5.3 The cases with $k < 200$

For $32\le k < 200$ and all $n$ in the range the program checks (5.1), and it derives $q\le3$ from (5.2), (5.3), (5.4) and Lemma 6. See [Section 11](#11-the-finite-part), part A. Then $m=q-2\le1$.

### 5.4 The cases with $k\ge200$

*Estimates.* Put $P_c=\binom n{2k}/D$. Then

$$P_c=\frac{\binom{2k+c}c}{\binom{k+c-1}c}=\prod_{i=1}^c\frac{2k+i}{k+i-1}\le\Bigl(2+\frac1k\Bigr)^c < 2^{c+1},\qquad\frac GD=1-\frac{(k-1)(k-2)}{(k+c-1)(k+c-2)}\ge1-\frac{k-1}{k+c-1}\ge\frac c{2k} .$$

So $E\le2P_cD/G\le4kP_c/c$. Further $N\ge\binom{2k}k\ge4^k/(2k+1)$. With $\rho=k/n\in[\frac13,\frac12)$ we have $B/N=\rho(1-\rho)\frac n{n-1}$, so $\frac29\le B/N\le\frac13$. Finally $M/N=\rho+2/N$ lies between $\frac13$ and $\frac23$, so $\frac29N\le\Lambda\le\frac14N$. Together

$$t=\frac{4E}B\le\frac{16kP_c}{cB}\le\frac{16k\cdot2^{c+1}}c\cdot\frac{9(2k+1)}{2\cdot4^k}\le144k(2k+1)2^{-k} < \frac1{9k^2}\le\frac1{n^2}.$$

Here we used $2^c/c\le2^k$. The last strict inequality holds at $k=200$ and then for all larger $k$.

*The four inequalities.* The first one is clear. For the second, $\frac14nBt^2+E\le\frac B{4n^3}+\frac B{4n^2} < \frac29N\le\Lambda$. For the third, the left side is at least $\frac49(1-\frac2n)(1-t)^2N >\frac14N\ge\Lambda$. For the fourth, $(n-1)B-kM=(n-k)S-kS-2k=cS-2k$, and $(n-1)Bt\le B/n\le N/(3n)$, while $S\ge N/3$. So the difference of the two sides is at least $\frac N3-2k-\frac N{3n} > 0$.

*First bound for* $q$. By (5.2), $q < 2+4E$. Since $E=tB/4\le N/(12n^2)$, we get $(2q-2)\frac nN\le(2+8E)\frac nN < \frac1{10}$. So (5.3) gives $E\ge\frac9{10}(2q-2)$, that is $q\le1+\frac59E$.

*The case* $c=1$. Here $D=k$, $G=2$ and $\binom n{2k}=2k+1$, so $E\le k+1$ and $q\le1+\frac59(k+1)\le k-1$. Lemma 6 gives $q(k+2-q)\le\binom{2k}{2k-1}=2k$. The left side is a concave function of $q$ with the value $3(k-1) > 2k$ at $q=3$ and at $q=k-1$. So $q\le2$.

*The case* $c\ge2$. Now $q\le1+\frac{20kP_c}{9c}\le\frac{3kP_c}c$. The quotient $D/P_c$ equals $\frac{k^2(k+1)}{4(2k+1)}\ge\frac{k^2}{10}$ for $c=2$, and it increases with $c$: when $c$ is replaced by $c+1\le k$, it is multiplied by $\frac{(k+c)^2}{(c+1)(2k+c+1)}$, and $(k+c)^2-(c+1)(2k+c+1)=k^2-2k-2c-1 > 0$. Therefore $q\le\frac{30D}{kc}\le\frac D2$. Then $D-m > D/2$, and Lemma 6 gives $q\cdot\frac D2\le\binom v{2k-1}\le\binom n{2k}=P_cD$, so

$$q\le2P_c .$$

Suppose that $q\ge4$. Four outside edges have $4k$ incidences with the $n-1 < 3k$ points of $X$. Since $\binom a2\ge a-1$, the sum of their six pairwise intersections is at least $4k-(n-1) > k$. So some two outside edges share $h > k/6$ points, and $q > m\ge w(h)\ge h > 33$. Now average over all outside edges. By Cauchy–Schwarz the sum of all $\binom q2$ pairwise intersections is at least $\frac12\bigl(\frac{(qk)^2}{n-1}-qk\bigr)$, so the largest intersection $h$ satisfies

$$h\ge\frac{qk^2/(n-1)-k}{q-1} >\frac{k(q-3)}{3(q-1)}\ge\frac{3k}{10},$$

where the last step uses $q\ge21$.

We claim that $w(h) > 2P_c$ for this $h$. For fixed $h\le k-1$ consider

$$\frac{w(h)}{P_c}=\prod_{i=1}^c\frac{(h-1+i)(k-1+i)}{i(2k+i)}$$

as a function of $c\in\lbrace1,\dots,k\rbrace$. The numerator of the $i$-th factor minus its denominator is $(h-1)(k-1)-i(k+2-h)$, which decreases in $i$. So the factors are first at least 1 and then at most 1, and the product is smallest at $c=1$ or at $c=k$. At $c=1$ it equals $\frac{hk}{2k+1} > 2$. Let $c=k$ and $u=\lfloor3k/10\rfloor$. Then $h\ge u+1$ and $w(h)\ge\binom{k+u}k$. The number $u$ is a most likely value of the binomial distribution with $k+u$ trials and success probability $\frac3{13}$, because $\frac3{13}(k+u+1)-1\le u\le\frac3{13}(k+u+1)$. So

$$\binom{k+u}k\ge\frac1{k+u+1}\Bigl(\frac{13}{10}\Bigr)^k\Bigl(\frac{13}3\Bigr)^u >\frac{2^k}{5(2k+1)}. \qquad (5.5)$$

For the last step write $k=10a+\rho$ with $0\le\rho\le9$. Then $(\frac{13}{20})^k(\frac{13}3)^u$ is the product of $\bigl((\frac{13}{20})^{10}(\frac{13}3)^3\bigr)^a\ge1$ and $(\frac{13}{20})^\rho(\frac{13}3)^{\lfloor3\rho/10\rfloor} > 0.27$ (the smallest value occurs at $\rho=3$), and $0.27\cdot5(2k+1) > 1.3k+1\ge k+u+1$. On the other hand $\binom{3k}k\le(\frac{27}4)^k$, because $\binom{3k}k(\frac13)^k(\frac23)^{2k}\le1$, and $\binom{2k-1}k=\frac12\binom{2k}k\ge\frac{4^k}{2(2k+1)}$. So at $c=k$ we have $P_k=\binom{3k}k/\binom{2k-1}k\le2(2k+1)(\frac{27}{16})^k$, and

$$\frac{w(h)}{P_k} >\frac1{10(2k+1)^2}\Bigl(\frac{32}{27}\Bigr)^k > 2 .$$

The last inequality holds at $k=200$ and then for all larger $k$. This proves the claim. But then $q > m\ge w(h) > 2P_c\ge q$, a contradiction. So $q\le3$ and $m\le1$. ∎

## 6. A centre for n above 3k

We say that **the bound holds for** $n'$ if every admissible family of $k$-subsets of $[n']$ has at most $\binom{n'-1}{k-1}+\lfloor\frac{n'-1}k\rfloor$ members.

**Lemma 9.** Let $n\ge2k+2$ and suppose that the bound holds for $n-1$. Let $\mathcal F$ be admissible with $|\mathcal F|=M$, and let $x$ be a point of maximum degree. Then

$$q\le\frac2G\binom n{2k}+n-1 .$$

*Proof.* The edges that avoid a point $i$ form an admissible family on $n-1$ points. So $M-d_i\le\binom{n-2}{k-1}+\lfloor\frac{n-2}k\rfloor$, that is

$$d_i\ge d_0:=\binom{n-2}{k-2}+\epsilon,\qquad\epsilon=r-\Bigl\lfloor\frac{n-2}k\Bigr\rfloor\in\lbrace0,1\rbrace .$$

Let $T=\sum_i(d_i-d_0)=kM-nd_0$. Since $kS-n\binom{n-2}{k-2}=B$, we have $T=B+kr-n\epsilon$. If $\epsilon=1$, then $k$ divides $n-1$ and $kr=n-1$, so $T=B-1 > 0$. In all cases $0 < T\le B+kr$.

Put $z=d_x-d_0$. All numbers $d_i-d_0$ are between 0 and $z$, so $\sum_i(d_i-d_0)^2\le zT$. Their mean is $T/n$. By (4.3) and (4.2),

$$zT-\frac{T^2}n\ge B(\Lambda-\delta)\ge B(\Lambda-E).$$

Since $d_0+T/n=kM/n$, we get $d_x\ge\frac{kM}n+\frac{B(\Lambda-E)}T$, that is

$$q\le\Bigl(1-\frac kn\Bigr)M-\frac{B(\Lambda-E)}T. \qquad (6.1)$$

Let $\Lambda_0=(1-\frac kn)S=\frac{n-1}nB$. Then $\Lambda-\Lambda_0=r\bigl(1-\frac{2S+r}N\bigr)\ge0$, because $N-2S=\frac cnN=\frac ckS\ge\frac{n-1}k\ge r$.

Suppose first that $\Lambda\ge E$. Then $\frac{B(\Lambda-E)}T\ge\frac B{B+kr}(\Lambda_0-E)$, and (6.1) gives

$$q\le\Bigl(1-\frac kn\Bigr)r+\frac{kr}{B+kr}\Lambda_0+E\le r+kr+E .$$

Here $kr\le n-1$. Moreover $E\le\frac2G\binom n{2k}-r$, because $\frac{DMr}{SG}\ge r$. This proves the claim in this case.

Suppose now that $\Lambda < E$. Since $x$ has maximum degree, $d_x\ge kM/n$, so $q\le(1-\frac kn)M=\Lambda+\frac{Mr}N < E+r\le\frac2G\binom n{2k}$. ∎

Put

$$P=\frac KJ=\frac{\binom vk}{\binom{2k-1}k},\qquad R=\frac1D\left(\frac2G\binom n{2k}+n-1\right).$$

If $R < 1$ and Lemma 9 applies, then $m\le q\le RD$, and Lemma 6 gives

$$q\le\frac P{1-R}. \qquad (6.2)$$

**How these quantities behave.** We have $K=\frac{n-k}kS$ and $\binom n{2k}=\frac n{2k}\binom v{2k-1}=\frac{n(n-k)}{k^2\binom{2k}k}DS$. Hence

$$R=\frac{n-1}D+\frac{2n(n-k)}{k^2\binom{2k}k}\cdot\frac SD\cdot\frac DG. \qquad (6.3)$$

When $n$ increases, $D$ and $P$ increase, and the quotients $\frac SD=\prod_{i=0}^{k-2}\frac{v-i}{v-k-i}$ and $\frac DG$ decrease. The latter holds because $\frac GD=1-\frac{(k-1)(k-2)}{(v-k)(v-k-1)}$.

For $n > 3k$ we therefore get, by comparison with $n=3k$,

$$\frac SD\le\frac{\binom{3k-1}{k-1}}{\binom{2k-1}{k-1}}=\frac23\cdot\frac{\binom{3k}k}{\binom{2k}k}\le(2k+1)\Bigl(\frac{27}{16}\Bigr)^k,\qquad\frac GD\ge\frac34,\qquad D\ge J\ge\frac{4^k}{2(2k+1)}. \qquad (6.4)$$

**Large** $k$. Let $k\ge300$ and $3k < n\le k^7$. By (6.3) and (6.4),

$$R\le\frac{2(2k+1)k^7}{4^k}+\frac83k^{12}(2k+1)^2\Bigl(\frac{27}{64}\Bigr)^k < \frac12 ,$$

so (6.2) gives

$$q\le2P\qquad(k\ge300,\ 3k < n\le k^7). \qquad (6.5)$$

Here and below we compare exponentials with polynomials in $k$. In each case the inequality holds at $k=300$, and from $k$ to $k+1$ the quotient of the two sides changes by a factor of at least $g(300/301)^{e}$, where $g$ is the quotient of the exponential bases and $e$ the degree of the polynomial factors. This factor is larger than 1 each time. [Section 11](#11-the-finite-part) has a table of these comparisons.

**Proposition 10.** Let $k\ge32$ and $k^3 < n\le\lceil\frac45k^7\rceil$, and suppose that the bound holds for $n-1$. If $\mathcal F$ is admissible with $|\mathcal F|=M$, then a point $x$ of maximum degree satisfies $q\le0.001S$.

*Proof.* For $k\ge300$ we have $\frac{2P}S=\frac{2(n-k)}{kJ}\le\frac{2k^6}J < 0.001$. For $32\le k < 300$ the program checks $R < 1$ and $\frac P{1-R}\le0.001S$ for every $n$ in the range, see [Section 11](#11-the-finite-part), part C. ∎

## 7. Counting inside unions

For $0\le h < k$ put

$$\gamma(h)=\frac J{\binom{2k-2-h}{k-1-h}}. $$

**Lemma 11.** If any two outside edges meet in at most $h$ points, then every set $\Omega\subseteq X$ of $2k-1$ points contains at most $\gamma(h)$ outside edges.

*Proof.* Fix a set $I\subseteq\Omega$ of $h+1$ points. The $\binom{2k-2-h}{k-1-h}$ sets of $k$ points with $I\subseteq A\subseteq\Omega$ pairwise share more than $h$ points. (If $h=k-1$, there is only one such set.) So for every permutation $\sigma$ of $\Omega$ at most one of their images under $\sigma$ is an outside edge. Average over all $\sigma$. If $\Omega$ contains $j$ outside edges, then each image is an outside edge with probability $j/J$, so $\binom{2k-2-h}{k-1-h}\cdot j/J\le1$. ∎

**Lemma 12.** Suppose that $q\ge1$ and that any two outside edges meet in at most $h$ points. Then

$$\sum_{s=1}^k\binom{c-1}{s-1}\binom ks\max\left(0,\frac{\binom ks}{\binom vs}-\frac1q\right)\le\gamma(h)\frac mq. \qquad (7.1)$$

*Proof.* Let $Z=q^{-2}\sum w(|A\cap B|)$, where the sum is over all ordered pairs of different outside edges. We show that $Z$ lies between the two sides of (7.1).

*Upper bound.* For a set $\Omega\subseteq X$ of $2k-1$ points let $j(\Omega)$ be the number of outside edges in $\Omega$. For each such edge $A$ the set $\Omega\setminus A$ is a trace. At most one of these $j(\Omega)$ traces is present, because two of them would give two disjoint pairs with the union $\Omega\cup\lbrace x\rbrace$. So at least $j(\Omega)-1$ of them are missing. A pair $(A,Y)$ of an outside edge and a missing trace with $A\cap Y=\emptyset$ determines $\Omega=A\cup Y$, and there are at most $qm$ such pairs. So $\sum_\Omega\max(0,j(\Omega)-1)\le qm$. On the other hand, two different outside edges with $h'=|A\cap B|$ lie together in $\binom{v-2k+h'}{h'-1}=w(h')$ sets $\Omega$ if $h'\ge1$, and in none if $h'=0$. Therefore, using Lemma 11,

$$q^2Z=\sum_\Omega j(\Omega)(j(\Omega)-1)\le\gamma(h)\sum_\Omega\max(0,j(\Omega)-1)\le\gamma(h)qm .$$

*Lower bound.* Vandermonde's identity gives $w(i)=\binom{(c-1)+i}c=\sum_{s\ge1}\binom{c-1}{s-1}\binom is$ for all $i\ge0$. For fixed $s$ let $a_I$ be the number of outside edges that contain the $s$-set $I\subseteq X$. Then

$$\sum_{A\ne B}\binom{|A\cap B|}s=\sum_Ia_I(a_I-1)\ge\frac{\bigl(q\binom ks\bigr)^2}{\binom vs}-q\binom ks$$

by Cauchy–Schwarz, and the left side is not negative. Multiply by $\binom{c-1}{s-1}$, sum over $s$, and divide by $q^2$. ∎

**Proposition 13.** Let $k\ge32$ and $3k < n\le k^3$, and suppose that the bound holds for $n-1$. If $\mathcal F$ is admissible with $|\mathcal F|=M$, then $m\le1$ for every point $x$ of maximum degree.

*Proof.* For $32\le k < 300$ the program shows this for every $n$ in the range, using only Lemma 2(1), (3.3), (6.2), an average over point degrees, and (7.1). See [Section 11](#11-the-finite-part), part B.

Let $k\ge300$ and suppose that $m\ge2$. Let $h$ be the largest intersection of two different outside edges. Put $\tau=n/k$, so $3 < \tau\le k^2$, and

$$\Theta=\frac KD=(\tau-1)\frac SD,\qquad P=\frac KJ=\frac{\Theta D}J .$$

By (6.5), $w(h)\le m < q\le2P$.

**The case** $\tau\le3.12$. By Lemma 5 with $i=1$ we have $h\ge2$, so $m\ge w(2)=c+1$ and $q\ge c+1+r\ge k+5$. As in Section 5.4, the average over all pairs of outside edges gives

$$h\ge\frac{k(qk/v-1)}{q-1} >\frac{k(q/3.12-1)}{q-1} > 0.3k .$$

The last step holds because $\frac{q/3.12-1}{q-1}$ increases with $q$ and exceeds $0.318$ at $q=305$. So $h-1\ge u=\lfloor3k/10\rfloor$, and since $c > k$, (5.5) gives

$$m\ge w(h)=\binom{c+h-1}{h-1}\ge\binom{k+u}u >\frac{2^k}{5(2k+1)} > 4(2k+1)\Bigl(\frac{27}{16}\Bigr)^k\Bigl(\frac32\Bigr)^{0.12k}.$$

The right side is at least $2P$. Indeed $P\le\binom nk/J$, and $\binom{y+1}k/\binom yk=\frac{y+1}{y+1-k}\le\frac32$ for $y+1\ge3k$, so $\binom nk\le\binom{3k}k(\frac32)^{n-3k}\le(\frac{27}4)^k(\frac32)^{0.12k}$, and $J\ge\frac{4^k}{2(2k+1)}$. This contradicts $m < 2P$.

**The case** $\tau > 3.12$, **first part.** Now $c\ge1.12k$. The quotients $\binom{k-1}{j-1}/w(j)$ equal 1 for $j=1$, and from $j$ to $j+1$ they are multiplied by $\frac{k-j}{c+j}\le y:=\frac1{1.12}$. So in (3.2)

$$L(i)\le1+\sum_{j\ge2}2jy^{j-1}=\frac2{(1-y)^2}-1 < 174 ,$$

and for $2\le i < k/2$ we have $(k-L(i))w(i)\ge126(c+1) > k-1$. By (3.3), $h\ge k/2$.

Let $j=\lfloor(k-1)/2\rfloor$, so $j\le h-1$. Then $q > m\ge w(h)\ge\binom{c+j}j$. Each factor of $\binom vj/\binom{c+j}j=\prod_{i=0}^{j-1}\frac{v-i}{c+j-i}$ is at most 3, because $v-i=c+2k-1-i$ and $2k-1+2i\le2k-3+2j < 2c+3j$. So $\binom{c+j}j\ge3^{-j}\binom vj$. Moreover $\binom kj\ge\frac{2^k}{2(k+1)} > 2\cdot3^{k/2}\ge2\cdot3^j$. Together $q\binom kj\ge2\binom vj$. Since $\binom ks/\binom vs$ decreases in $s$, the same holds with $s$ instead of $j$ for all $s\le j$. So for $1\le s\le j$ the maximum in (7.1) is at least $\frac12\binom ks/\binom vs$, and the left side of (7.1) is at least $\frac12\sum_{s\le j}T_s$ with

$$T_s=\binom{c-1}{s-1}\frac{\binom ks^2}{\binom vs} .$$

*The sum of all* $T_s$. The family of all $K$ sets of $k$ points in $X$ lets us compute it. Count the triples $(A,B,\Omega)$ with $A,B\subseteq\Omega\subseteq X$, $|A|=|B|=k$ and $|\Omega|=2k-1$, where $A=B$ is allowed. On the one hand there are $\binom v{2k-1}J^2=\frac{DK}JJ^2$. On the other hand a pair $(A,B)$ lies in $w(|A\cap B|)$ sets $\Omega$, also for $A=B$, because $w(k)=D$. By Vandermonde the number of triples is $\sum_s\binom{c-1}{s-1}\binom vs\bigl(\frac{K\binom ks}{\binom vs}\bigr)^2=K^2\sum_sT_s$. So $\sum_{s=1}^kT_s=\frac{DJ}K=\frac J\Theta$.

*The first* $j$ *terms.* We have $\frac{T_{s+1}}{T_s}=\frac{(c-s)(k-s)^2}{(v-s)s(s+1)} < \frac{(k-s)^2}{s(s+1)}$. This bound decreases in $s$. For $s=j$ it is at most $1.2$, because $k-j\le j+2$ and $j\ge149$. For $s=j+1$ it is at most 1, because $k-j-1\le j+1$. So $T_s\le1.2T_j$ for the at most $\frac k2+1$ indices $s > j$, and

$$\sum_{s\le j}T_s\ge\frac1{1+1.2(\frac k2+1)}\sum_{s=1}^kT_s\ge\frac1{k+1}\cdot\frac J\Theta .$$

The right side of (7.1) is smaller than $\gamma(h)$. So (7.1) gives $\frac J{2(k+1)\Theta} < \gamma(h)$, that is

$$\binom{2k-2-h}{k-1-h} < 2(k+1)\Theta. \qquad (7.2)$$

**The case** $\tau > 3.12$, **second part.** We show that (7.2) is false. Put $d=k-h\le\frac k2$. Then

$$\frac D{w(h)}=\frac{\binom{c+k-1}{k-1}}{\binom{c+h-1}{h-1}}=\prod_{i=0}^{d-1}\frac{c+k-1-i}{k-1-i}=\prod_{i=0}^{d-1}\Bigl(1+\frac c{k-1-i}\Bigr)\le\Bigl(1+\frac{2c}k\Bigr)^d\le(2\tau)^d ,$$

because $k-1-i\ge k/2$. Since $w(h)\le2P$, it follows that

$$(2\tau)^d\ge\frac D{2P}=\frac J{2\Theta}. \qquad (7.3)$$

The left side of (7.2) is $\binom{k-2+d}{k-1}=\binom{k-2+d}{d-1}$, which increases with $d$.

*Let* $\tau\le10$. By (6.4), $\Theta\le\Theta_0:=9(2k+1)(\frac{27}{16})^k$, and $\frac J{2\Theta_0} > 20^{k/4}$. So (7.3) gives $d > k/4$, and $d-1\ge u:=\lfloor k/4\rfloor$. The number $u$ is a most likely value of the binomial distribution with $k-1+u$ trials and success probability $\frac15$, because $\frac{k+u}5-1\le u\le\frac{k+u}5$. So

$$\binom{k-2+d}{d-1}\ge\binom{k-1+u}u\ge\frac1{k+u}\Bigl(\frac54\Bigr)^{k-1}5^u\ge\frac1{2k}\Bigl(\frac54\Bigr)^{k-1}5^{k/4-1} > 2(k+1)\Theta_0 ,$$

and (7.2) is false.

*Let* $10 < \tau\le k^2$. We have $\frac SD=\prod_{i=0}^{k-2}\bigl(1+\frac k{v-k-i}\bigr)$ and $v-k-i\ge c+1 > k(\tau-2)$, so $\Theta\le k^2\bigl(1+\frac1{\tau-2}\bigr)^k\le k^2(\frac98)^k$. Hence $\frac J{2\Theta}\ge\frac{4^k}{4(2k+1)k^2}(\frac89)^k > e^k$. Put $\ell=\ln(2\tau)$. By (7.3), $d > k/\ell$. Let $s=\min\bigl(\lfloor k/\ell\rfloor,\lfloor(k-1)/3\rfloor\bigr)$. Then $d-1\ge s$, and

$$\binom{k-2+d}{d-1}\ge\binom{k-1+s}s=\prod_{i=1}^s\frac{k-1+i}i\ge\Bigl(\frac{k-1+s}s\Bigr)^s\ge4^s .$$

It remains to show $s\ln4 >\ln(2(k+1)\Theta)$. We multiply both sides by $\ell/k$. Since $2(k+1)k^2\le4k^3$, $\ell\le\ln(2k^2)$ and $\ln(1+y)\le y$,

$$\frac\ell k\ln(2(k+1)\Theta)\le\frac{\ln(2k^2)\ln(4k^3)}k+\frac{\ln(2\tau)}{\tau-2} < 0.8+0.375 .$$

The first quotient decreases for $k\ge300$ and is below $0.75$ at $k=300$. The second one decreases for $\tau\ge10$ and is $\frac{\ln20}8 < 0.375$ at $\tau=10$. On the other side $\ell\ge\ln20 > 2.97$, so $\frac{k-3}3=\frac k3-1\ge\frac{0.99k}\ell-1$, and $s\ge\frac{0.99k}\ell-1$ in both cases of the minimum. Therefore

$$\frac\ell ks\ln4\ge\Bigl(0.99-\frac\ell k\Bigr)\ln4\ge(0.99-0.041)\cdot1.38 > 1.3 ,$$

because $\frac{\ln(2k^2)}k < 0.041$ for $k\ge300$. So (7.2) is false for all $\tau > 3.12$, and $m\le1$. ∎

## 8. The local argument

This section starts from a point $x$ for which $m/S$ is small, and shows that $m\le1$. The point does not need to have maximum degree. Put $p=k-1$.

**Proposition 14.** Let $k\ge32$, let $\mathcal F$ be admissible with $|\mathcal F|=M$, and let $x$ be a point. Suppose that the bound holds for every $n'$ with $2k+1\le n' < n$. Suppose also that one of the following holds:

- **Case I:** $v\ge k^3$ and $m\le\varepsilon S$ with $\varepsilon=0.001$. In this case put $\theta=0.46$ and $\kappa=2.5$.
- **Case II:** $v\ge\frac45k^7-1$ and $m\le\varepsilon S$ with $\varepsilon=1.65/k$. In this case put $\theta=0.499$ and $\kappa=2.3$.

Then $m\le1$.

*Proof.* Suppose that $m\ge2$. Put $\mu=m/S$, so $\mu\le\varepsilon$.

**Step 0: a large intersection.** Since $c=v+1-2k\ge k(k^2-2)$, the quotients $\binom{k-1}{j-1}/w(j)$ are at most $(k/c)^{j-1}\le1000^{-(j-1)}$. So $L(i) < 1.01$ for $i\le4$, and $(k-L(i))w(i)\ge(k-1.01)(c+1) > k-1$ for $i=2,3,4$. By (3.3) some two outside edges share at least 5 points, and by Lemma 2(1)

$$m\ge w(5),\qquad\text{that is}\qquad\frac1m\le z:=\frac1{w(5)} .$$

**Step 1: exceptional points.** Let $U$ be the set of points $a\in X$ such that the set $\lbrace a\rbrace$ is heavy, which means that at least $\frac12w(k-1)$ missing traces contain $a$. Let $W=X\setminus U$ and $u=|U|$. We use the following rule several times.

> **The rule for** $W$. For every trace $Y$ there is at most one point $a\in W$ with $Y\cup\lbrace a\rbrace\in\mathcal H$.

Indeed, if $Y\cup\lbrace a\rbrace$ and $Y\cup\lbrace b\rbrace$ are different outside edges, then they share $k-1$ points, and by Lemma 2(2) one of $\lbrace a\rbrace$, $\lbrace b\rbrace$ is heavy.

*Claim:* $u\le\kappa\mu v/p\le\kappa\varepsilon v/p$.

We have $w(k-1)=\binom{v-1-k}{k-2}$, and

$$\frac{w(k-1)}{\binom{v-1}{k-2}}=\prod_{i=0}^{k-3}\Bigl(1-\frac k{v-1-i}\Bigr)\ge1-\frac{k(k-2)}{v-k+2}\ge2\theta .$$

In case I the quotient $\frac{k(k-2)}{v-k+2}$ is at most $\frac{k-2}{k^2-1} < 0.03$, and in case II it is far below $0.002$. So each point of $U$ lies in at least $\theta\binom{v-1}{k-2}$ missing traces. Choose a trace uniformly at random, let $\xi$ be the number of its points in $U$, and let $\chi$ be 1 if the trace is missing and 0 otherwise. Put $y=\mathbb E\xi=pu/v$. Then

$$\mathbb E\xi(\xi-1)=\frac{u(u-1)p(p-1)}{v(v-1)}\le y^2,\qquad\mathbb E\xi\chi\ge\frac{u\theta\binom{v-1}{k-2}}S=\theta y,\qquad\mathbb E\chi=\mu .$$

By Cauchy–Schwarz, $\theta^2y^2\le\mathbb E\xi^2\cdot\mathbb E\chi\le(y^2+y)\mu$, so $y\le\frac\mu{\theta^2-\mu}\le\frac\varepsilon{\theta^2-\varepsilon}$. This is below $0.005$ in case I and below $0.27$ in case II. In both cases $y < \theta$. Next, $\xi\chi\le\chi+\binom\xi2$, because $\xi\le1+\binom\xi2$ for every integer $\xi\ge0$. Taking expectations,

$$\mu\ge\Bigl(\theta-\frac y2\Bigr)y. \qquad (8.1)$$

In case I, $\theta-\frac y2 > 0.4=\frac1\kappa$. In case II the right side of (8.1) is an increasing function of $y\in[0,\theta]$, and at $y=0.12$ it is $0.439\cdot0.12=0.05268$, which is larger than $\varepsilon\le\frac{1.65}{32} < 0.0516$. So $y < 0.12$ and $\theta-\frac y2 > 0.439 >\frac1\kappa$. In both cases (8.1) gives $y\le\kappa\mu$, which is the claim.

**Step 2: good incidences.** Consider the $kq$ pairs $(a,A)$ with $a\in A\in\mathcal H$. Call such a pair *good* if $a\in W$ and the trace $A\setminus\lbrace a\rbrace$ is present. We bound the number of the other pairs.

- *Pairs with* $a\in W$ *and* $A\setminus\lbrace a\rbrace$ *missing.* By the rule for $W$ there are at most $m$ of them.
- *Pairs with* $a\in U$ *in edges* $A$ *that meet* $W$. Let such an edge have $j\ge1$ points in $U$ and $k-j\ge1$ points in $W$. Give each of its $k-j$ pairs $(a',A)$ with $a'\in W$ the weight $\frac j{k-j}$. The weights of $A$ add up to $j$. The trace $A\setminus\lbrace a'\rbrace$ has $j$ points in $U$, and by the rule it determines $(a',A)$. So the number of these pairs is at most

$$\sum_{j=1}^{k-1}\frac j{k-j}\binom uj\binom{v-u}{k-1-j}=\sum_{j=1}^{k-1}\frac{u-j+1}{v-u-k+j+1}\binom u{j-1}\binom{v-u}{k-j}\le\frac{uS}{v-u-k+2}. \qquad (8.2)$$

- *Pairs in edges* $A\subseteq U$. These edges form an admissible family on $u < n$ points. We claim that there are at most $2\binom u{k-1}$ of them. If $u\le2k-1$, this holds because $\binom uk\le\binom u{k-1}$. If $u=2k$, at most one complementary pair is contained in the family, so there are at most $\frac12\binom{2k}k+1$ edges. If $u > 2k$, the bound holds for $u$, and $\binom{u-1}{k-1}+\lfloor\frac{u-1}k\rfloor\le2\binom u{k-1}$. So the number of these pairs is at most $2k\binom u{k-1}\le2k(\frac uv)^{k-1}S$.

Put $t_0=\kappa\varepsilon/p$, so $\frac uv\le\frac{\kappa\mu}p\le t_0$. Since $\mu S=m$, the last two numbers add up to at most

$$\frac mp\left(\frac\kappa{1-t_0-\frac{k-2}v}+2k\kappa t_0^{k-2}\right)\le\frac{3m}p .$$

Indeed $t_0 < 0.004$, so the bracket is below $2.6$. With $kq=k(m+r)\ge km$ we get

$$\text{the number of good pairs is at least}\quad km-m-\frac{3m}p=\Bigl(p-\frac3p\Bigr)m. \qquad (8.3)$$

**Step 3: edges through a fixed set.** Let $\Delta_i$ be the largest number of outside edges that contain a common set of $i$ points. For $2\le i < k$ put $\eta_i=2\binom p{i-1}/w(i)$, and define $\beta_k=0$ and

$$\beta_i=\eta_i+(k-i)\beta_{i+1}\qquad(3\le i < k). \qquad (8.4)$$

*Claim:* $\Delta_i\le1+\beta_im$ for $3\le i\le k$.

This is clear for $i=k$. Let $i < k$ and let $I$ be a set of $i$ points. By Lemma 2(3) at most $\eta_im$ outside edges $A\supseteq I$ have a heavy difference $A\setminus I$. Let $A,B$ be two of the other outside edges that contain $I$. Then $A\cap B\ne I$, since otherwise $A\setminus I=A\setminus B$ or $B\setminus I=B\setminus A$ would be heavy. So if we fix one of them, say $A$, then each of the others contains $I$ and at least one of the $k-i$ points of $A\setminus I$. There are at most $(k-i)(\Delta_{i+1}-1)$ others. Altogether $\Delta_i\le\eta_im+1+(k-i)(\Delta_{i+1}-1)$, and the claim follows by induction.

**Step 4: buckets.** Let $a\in W$. If $(a,A)$ and $(a,B)$ are good pairs with $A\ne B$, then $A\cap B\ne\lbrace a\rbrace$: otherwise one of the traces $A\setminus\lbrace a\rbrace$, $B\setminus\lbrace a\rbrace$ would be missing by Lemma 2(2) with $h=1$. Choose one good pair $(a,A_a)$ if there is any. Put every good pair $(a,A)$ into a *bucket* $(a,b)$, where $b\ne a$ is a point of $A\cap A_a$. There are at most $vp$ buckets.

Consider one bucket $(a,b)$ and the sets $A\setminus\lbrace a,b\rbrace$ of $k-2$ points, for all $(a,A)$ in the bucket. Split them into *heavy* sets and *light* sets, which are not heavy (here $h=2$ in the definition). Any two light sets intersect, because otherwise $A\cap B=\lbrace a,b\rbrace$, and one of them would be heavy by Lemma 2(2).

**Step 5: a counting inequality.** Let $\mathcal T$ be the collection of all heavy sets, or of all light sets, of one bucket. Let $j=|\mathcal T|$, and let $e$ be the number of ordered pairs of disjoint sets in $\mathcal T$. *Claim:*

$$j\le s+\sqrt{2e},\qquad s=\Delta_3+(k-2)^2\Delta_4 .$$

We may assume $j >\Delta_3$. At most $\Delta_3$ members of $\mathcal T$ contain a given point, and at most $\Delta_4$ contain two given points. Choose $T_0\in\mathcal T$ that is disjoint from at most $e/j$ members. So at least $j-e/j$ members meet $T_0$, where $T_0$ itself is counted. Assign each of them to one point of $T_0$ that it contains, and let $j_g$ be the number assigned to $g\in T_0$. So $\sum_gj_g\ge j-e/j$. For each $g$ at least $j-\Delta_3$ members $T$ do not contain $g$. Such a $T$ meets at most $(k-2)\Delta_4$ of the members assigned to $g$, because these contain $g$ and one of the $k-2$ points of $T$. So it is disjoint from at least $j_g-(k-2)\Delta_4$ of them. Summing over all $T$ and over the $k-2$ points $g$,

$$e\ge(j-\Delta_3)\Bigl(j-\frac ej-(k-2)^2\Delta_4\Bigr)\ge j^2-e-j\Delta_3-j(k-2)^2\Delta_4 .$$

Hence $j(j-s)\le2e$. If $j > s$, then $(j-s)^2\le j(j-s)\le2e$.

**Step 6: disjoint heavy sets.** Let $T,T'$ be two disjoint heavy sets of $k-2$ points. We count the buckets $(a,b)$ in which both occur. For such a bucket $\lbrace a,b\rbrace\subseteq X$ is a common completion of $T$ and $T'$. By Lemma 1 the common completions of $T$ and $T'$ that lie in $X$ pairwise intersect, so as edges of a graph they form a star or a triangle.

Suppose they form a star with centre $g$. If two leaves $b,b'$ were in $W$, then the trace $T\cup\lbrace g\rbrace$ could be extended by $b$ and by $b'$, against the rule for $W$. So at most one leaf is in $W$, and there are at most $u+1$ leaves. The ordered pairs $(a,b)$ with $a\in W$ are those with $a=g$, at most $u+1$, and those where $a$ is the leaf in $W$, at most 1. Suppose they form a triangle. If two of its vertices $b,b'$ were in $W$ and $g$ is the third, then $T\cup\lbrace g\rbrace$ would again violate the rule. So there are at most 2 ordered pairs with $a\in W$. In all cases $T$ and $T'$ occur together in at most $u+2$ buckets. By Lemma 2(3) there are at most $\eta_2m$ heavy sets of $k-2$ points. So the numbers $e$ of the heavy collections of all buckets add up to at most $(\eta_2m)^2(u+2)$. For the light collections $e=0$.

**Step 7: conclusion.** Add the inequality of Step 5 over the light and the heavy collections of all buckets. There are at most $vp$ buckets, so by Cauchy–Schwarz the number of good pairs is at most

$$2vps+\sqrt{vp\cdot2(\eta_2m)^2(u+2)} .$$

Compare this with (8.3) and divide by $pm$. By Steps 0 and 3, $\frac sm\le\beta_3+z+(k-2)^2(\beta_4+z)$, and by Step 1, $u\le t_0v$. We get

$$1-\frac3{p^2}\le2v\bigl(\beta_3+z+(k-2)^2(\beta_4+z)\bigr)+\sqrt{\frac{2v}p\eta_2^2(2+t_0v)}. \qquad (8.5)$$

It remains to show that (8.5) is false.

*Monotonicity.* For fixed $k$ the right side of (8.5) decreases in $v$. Indeed, for $i\ge2$ the quotient $\frac v{w(i)}$ decreases, because $\frac v{w(2)}=\frac v{v+2-2k}$ does and the other factors of $w(i)=w(2)\prod_{l=2}^{i-1}\frac{c+l}l$ increase. So $v\eta_i$ for $i\ge2$, $v\beta_3$, $v\beta_4$ and $vz$ decrease, and so do the two terms $\frac{4v}p\eta_2^2$ and $\frac{2t_0}pv^2\eta_2^2$ under the root. Hence it is enough to disprove (8.5) for the smallest $v$ of each case.

*For* $32\le k < 300$ the program does this in exact arithmetic, see [Section 11](#11-the-finite-part), part D.

*For* $k\ge300$ we have $v\ge k^3$ and $t_0\le\frac{0.015}p$ in both cases. Since $\frac{k-j}{c+j}\le\frac k{v-2k}$ for $j\ge1$, we have $\eta_i\le2(\frac k{v-2k})^{i-1}$, and $\beta_i=\sum_{l=i}^{k-1}\eta_l\prod_{j=i}^{l-1}(k-j)$. So for $i=3,4$

$$\eta_2\le\frac{2.1k}v,\qquad\beta_i\le2\Bigl(\frac k{v-2k}\Bigr)^{i-1}\sum_{l\ge0}\Bigl(\frac{k^2}{v-2k}\Bigr)^l\le3\Bigl(\frac kv\Bigr)^{i-1},\qquad z\le\frac{24}{(v-2k)^4}\le\frac{30}{v^4}.$$

The first term on the right of (8.5) is at most

$$2v\left(\frac{3k^2}{v^2}+\frac{30}{v^4}+k^2\Bigl(\frac{3k^3}{v^3}+\frac{30}{v^4}\Bigr)\right)=\frac{6k^2}v+\frac{6k^5}{v^2}+\frac{60(k^2+1)}{v^3}\le\frac{14}k < 0.05 ,$$

and the number under the root is at most

$$\frac{2v}p\cdot\frac{4.41k^2}{v^2}\Bigl(2+\frac{0.015v}p\Bigr)\le\frac{17.64}{kp}+0.1323\frac{k^2}{p^2} < 0.16 .$$

So the right side of (8.5) is below $0.05+0.4$, and the left side is above $0.99$. ∎

## 9. Random partitions

**Proposition 15.** Let $k\ge32$ and $n\ge\frac45k^7$, and suppose that the bound holds for every $n'$ with $2k+1\le n' < n$. Let $\mathcal F$ be admissible with $|\mathcal F|=M$. Then there is a point $x$ with $q\le1.65S/k$. In particular $m\le1.65S/k$.

The proof takes the rest of this section. Put

$$b=k-2,\qquad g=k-1,\qquad\Pi=\binom n2 .$$

Since $n\ge\frac45k^7$, terms like $\frac{k^2}n\le\frac{1.25}{k^5}$ are extremely small. We often use $\frac{M}{N}\le\frac{k+1}n$, which holds because $S=\frac knN$ and $r\le N/n$.

### 9.1 Rows

Cut $[n]$ at random into $\lfloor n/b\rfloor$ blocks of $b$ points and a remainder of fewer than $b$ points. Do this $b$ times independently. The $b$ partitions are called *layers*, and the $\ell=b\lfloor n/b\rfloor$ blocks are called *rows*. So $n-b < \ell\le n$. Rows are labelled, so two rows from different layers count as different rows even if they are equal as sets. Each single row is a uniformly distributed $b$-set. Rows from different layers are independent.

Call two different rows *compatible* if they intersect, and *incompatible* if they are disjoint. Rows of the same layer are incompatible. Each point of a row lies in at most one row of every other layer, so a row is compatible with at most $b^2$ rows. Pairwise compatible rows lie in different layers, so there are at most $b$ of them.

A row $A$ and a pair $yz$ of two different points outside $A$ form a *triple* $(A,yz)$ if $A\cup\lbrace y,z\rbrace\in\mathcal F$. Then we also say that $A$ *completes* $yz$.

### 9.2 Deleting triples

We want to delete a few triples such that afterwards for each pair $yz$ the rows that still complete $yz$ are pairwise compatible. For a point $w$ the *link* of $w$ is the bipartite graph in which the row $A$ is joined to the point $y$ if $(A,wy)$ is a triple. Each triple $(A,yz)$ appears as an edge in two links, $Az$ in the link of $y$ and $Ay$ in the link of $z$.

**Lemma 16 (link deletion).** Let a finite bipartite graph between rows and points be given, and let some pairs of rows be called incompatible and the others compatible. Let $\mathcal X$ be a set of incompatible pairs of rows that contains all incompatible pairs with at least two common neighbours. Let $\mathcal Y$ be the set of all pairs of points that have two common neighbours which are incompatible. Let $\mathcal C$ be the set of ordered triples $(a,A,d)$ of different rows such that $a,A$ are compatible, $d,A$ are compatible, and each of these two pairs has at least two common neighbours. Then one can delete at most $|\mathcal X|+|\mathcal Y|+|\mathcal C|$ edges such that no pair in $\mathcal X$ has a common neighbour any more.

*Proof.* We delete edges step by step and remove pairs from $\mathcal X$ and $\mathcal Y$. All statements below refer to the current graph. We keep two properties:

1. Every incompatible pair of rows with at least two common neighbours is in $\mathcal X$.
2. Every pair of points with two incompatible common neighbours is in $\mathcal Y$.

We also make sure that a pair removed from $\mathcal X$ has no common neighbour. When $\mathcal X$ is empty, we are done.

If some pair in $\mathcal X$ has at most one common neighbour, delete one edge to this neighbour, if there is one, and remove the pair from $\mathcal X$. Both properties persist, and we charge the deleted edge to the pair.

Otherwise take a pair $\lbrace A,a_0\rbrace\in\mathcal X$ and a common neighbour $y$. Let

- $U$ be the set of rows $a$ that are joined to $y$ and satisfy $\lbrace A,a\rbrace\in\mathcal X$,
- $V$ the set of points $z\ne y$ that are joined to $A$ and satisfy $\lbrace y,z\rbrace\in\mathcal Y$,
- $\Gamma$ the set of rows that are joined to $y$, are compatible with $A$, and have at least two common neighbours with $A$.

Delete the edges $ay$ for $a\in U$, the edges $Az$ for $z\in V$, and the edges $ay$ for those $a\in\Gamma$ that are incompatible with some $d\in\Gamma$. Remove the pairs $\lbrace A,a\rbrace$ with $a\in U$ from $\mathcal X$, and the pairs $\lbrace y,z\rbrace$ with $z\in V$ from $\mathcal Y$. Charge the deleted edges of the three kinds to $\lbrace A,a\rbrace\in\mathcal X$, to $\lbrace y,z\rbrace\in\mathcal Y$ and to one triple $(a,A,d)\in\mathcal C$.

*The removed pairs of rows.* Let $a\in U$. If $A$ and $a$ had a common neighbour $z\ne y$ before the step, then $\lbrace y,z\rbrace$ had the incompatible common neighbours $A$ and $a$, so $\lbrace y,z\rbrace\in\mathcal Y$ by property 2 and $z\in V$. So after the step $A$ and $a$ have no common neighbour. Hence property 1 persists.

*The removed pairs of points.* Let $z\in V$, and suppose that after the step $y$ and $z$ have incompatible common neighbours $e$ and $f$. The row $A$ is no longer joined to $z$, so $e,f\ne A$. Before the step $e$ and $A$ had the common neighbours $y$ and $z$. If they were incompatible, then $\lbrace e,A\rbrace\in\mathcal X$ by property 1, so $e\in U$ and the edge $ey$ was deleted. So $e\in\Gamma$, and in the same way $f\in\Gamma$. But $e$ and $f$ are incompatible, so $ey$ was deleted nevertheless. This contradiction shows that property 2 persists.

*Charges.* A pair in $\mathcal X$ or $\mathcal Y$ is charged at most once, because it is then removed. Let $(a,A,d)$ be charged in the step above. If $A,a,d$ had a common neighbour $z\ne y$ before the step, then $\lbrace y,z\rbrace\in\mathcal Y$, because $a$ and $d$ are incompatible, and the edge $Az$ was deleted. The edge $ay$ was deleted too. So after the step $A,a,d$ have no common neighbour, and $(a,A,d)$ cannot be charged again. Every step removes at least one pair from $\mathcal X$, so the process ends. ∎

**Application.** For two incompatible rows $A,B$ the pairs $yz$ that both of them complete are the common completions of $A$ and $B$. (If such a pair exists, $A$ and $B$ are disjoint sets, so Lemma 1 applies.) By Lemma 1 these pairs form a star, a triangle or nothing. Put $\lbrace A,B\rbrace$ into the set $\mathcal X$ for the link of the centre of the star, or for the links of all three vertices of the triangle. If there is only one pair $yz$, choose one of its two points as the centre. If $A$ and $B$ have two common neighbours $y,y'$ in the link of $w$, then they both complete $wy$ and $wy'$, so $w$ is the centre of the star or a vertex of the triangle. So for each $w$ the set $\mathcal X$ is as required in Lemma 16.

Apply the lemma to each link separately, always starting from the original link, and delete all triples that correspond to deleted edges. Suppose that afterwards two incompatible rows $A,B$ still complete the same pair $yz$. We may assume that $\lbrace A,B\rbrace$ is in the set $\mathcal X$ for the link of $y$. In this link $z$ was a common neighbour of $A$ and $B$, and at least one of the two edges was deleted, a contradiction. So for every pair $yz$ the remaining rows that complete it are pairwise compatible.

**The expected number of deletions.** It is at most $6.02\cdot\Pi$. We bound the sums of $|\mathcal X|$, $|\mathcal C|$ and $|\mathcal Y|$ over all links.

*The pairs in* $\mathcal X$. Each incompatible pair of rows is used in at most three links. This gives at most $3\binom\ell2\le3\Pi$.

*The triples in* $\mathcal C$. Let $\nu_w$ be the number of unordered pairs of compatible rows that have at least two common neighbours in the link of $w$. Since a row is compatible with at most $b^2$ rows, the link of $w$ has at most $2b^2\nu_w$ triples in $\mathcal C$. Let $A,B$ be rows from different layers, and let $\nu(A,B)$ be the number of points $w$ in whose link $A$ and $B$ have at least two common neighbours. Let $j=|A\cap B|\ge1$.

Suppose that $j < b$. Fix the disjoint sets $A'=A\setminus B$ and $B'=B\setminus A$. Then $A\cap B$ is a uniformly distributed $j$-set among the other $n'=n-2(b-j)$ points. Let $\mathcal I$ be the family of common completions of $A'$ and $B'$. They are $(j+2)$-sets that pairwise intersect. The number $\nu(A,B)$ is the number of points that have degree at least 2 in the graph of all pairs $wy$ with $(A\cap B)\cup\lbrace w,y\rbrace\in\mathcal I$.

- If all members of $\mathcal I$ contain a common point $z_0$ (or $\mathcal I$ is empty), then $\nu(A,B)\le1$ unless $z_0\in A\cap B$. So the expected value of $\nu(A,B)$ is at most $1+n\frac j{n'}\le1+2j$.
- Otherwise there are $(j+2)^2$ pairs of points such that each member of $\mathcal I$ contains at least one of them. To see this, take a member $Z$, and for each of its points $g'$ a member $Z(g')$ that does not contain $g'$. Every member contains some point $g'$ of $Z$ and also a point of $Z(g')$. So $|\mathcal I|\le(j+2)^2\binom{n'-2}j$. The expected number of edges of the graph is at most $|\mathcal I|\binom{j+2}2/\binom{n'}j\le(j+2)^2\binom{j+2}2$. The number of points of degree at least 2 is not larger than the number of edges.

In both cases the expected value is at most $(j+2)^4$. This is $81$ for $j=1$ and at most $k^4$ for all $j < b$. If $j=b$, we use $\nu(A,B)\le n$.

At most $n\binom b2$ pairs of rows intersect, because each point lies in at most $b$ rows. For two rows from different layers $\Pr(j\ge2)\le\binom b2^2/\binom n2\le\frac{k^4}{n^2}$ and $\Pr(j=b)=1/\binom nb$. There are at most $\frac{n^2}2$ pairs of rows. So the expected value of $\sum_w\nu_w$ is at most $81n\binom b2+k^8+n^3/\binom nb$. With $\binom nb\ge\binom n4\ge\frac{n^4}{30}$ the expected number of all triples in the sets $\mathcal C$ is at most

$$2b^2\left(81n\binom b2+k^8+\frac{30}n\right)\le0.01\cdot\Pi .$$

Divided by $\Pi$, the first term is at most $\frac{162k^4}{n-1}\le\frac{203}{k^3} < 0.0063$, and the other two are below $\frac7{k^4}$.

*The pairs in* $\mathcal Y$. Fix two points $y,z$, and let $\mathcal I$ be the family of common completions of $\lbrace y\rbrace$ and $\lbrace z\rbrace$. Its members have $g=k-1$ points and pairwise intersect. If $\lbrace y,z\rbrace$ is in the set $\mathcal Y$ for the link of $w$, then there are two disjoint rows $A,B$ with $A\cup\lbrace w\rbrace\in\mathcal I$ and $B\cup\lbrace w\rbrace\in\mathcal I$. Call such a point $w$ a *record*. We show that the expected number of records is at most $3.01$ for each pair $y,z$.

If all members of $\mathcal I$ contain a common point, then this point is the only possible record. Suppose now that this is not the case. Call a pair of points a *core* if more than $g\binom n{g-3}$ members of $\mathcal I$ contain it.

- *Every member* $Z$ *meets every core.* Otherwise all members that contain the core also contain one of the $g$ points of $Z$, and there are at most $g\binom n{g-3}$ of them.
- *Any two cores intersect.* Otherwise every member that contains the first core also contains a point of the second one, and there are at most $2\binom n{g-3}$ of them. So the cores form a triangle, a star or nothing.
- *At most* $g^3\binom n{g-3}$ *members contain no core.* As above, there are $g^2$ pairs such that every member contains one of them. If the member contains no core, this pair is not a core.
- *If* $w$ *lies in no core, then at most* $g^2\binom n{g-3}$ *members contain* $w$. Take a member $Z$ with $w\notin Z$. Every member that contains $w$ also contains a pair $\lbrace w,g'\rbrace$ with $g'\in Z$, and this pair is not a core.

*Records in no core.* Let $w$ be such a record with the rows $A,B$. If both $A\cup\lbrace w\rbrace$ and $B\cup\lbrace w\rbrace$ contained a core, these cores would lie in $A$ and in $B$ and would be disjoint. So we may assume that $A\cup\lbrace w\rbrace$ contains no core. There are at most $g^3\binom n{g-3}\cdot g\cdot g^2\binom n{g-3}$ possibilities for $w$ and the sets $A,B$. An ordered pair of different rows equals a given pair of disjoint $b$-sets with probability at most $\bigl(\binom nb\binom{n-b}b\bigr)^{-1}\le2\binom nb^{-2}$, also if the rows are in the same layer. There are at most $n^2$ ordered pairs of rows. Further $\binom n{g-3}/\binom nb=\frac{(k-2)(k-3)}{(n-k+4)(n-k+3)}\le\frac{k^2}{n^2}$. So the expected number of these records is at most $2n^2k^6\cdot\frac{k^4}{n^4}=\frac{2k^{10}}{n^2}$.

*Records in a core.* If the cores cover at most three points, there are at most 3 such records. Otherwise the cores form a star with a centre $z_0$ and at least three leaves. Let the leaf $w$ be a record with the rows $A,B$. One of the two rows does not contain $z_0$, say $A$. Then the member $A\cup\lbrace w\rbrace$ does not contain $z_0$, but it meets all cores, so it contains all leaves. There are at most $\binom n{g-3}$ such members, because they contain three fixed points, and if there is one, then there are at most $g$ leaves. So the expected number of leaves that are records is at most $n\cdot g\binom n{g-3}/\binom nb\le\frac{k^3}n$. The point $z_0$ is at most one further record.

Altogether the expected number of records is at most $3+\frac{2k^{10}}{n^2}+\frac{k^3}n < 3.01$, and the sets $\mathcal Y$ contain at most $3.01\cdot\Pi$ pairs in expectation. This proves the bound $6.02\cdot\Pi$.

### 9.3 Dense triples

Each edge contains $\binom k2$ sets of $b$ points, so the expected number of all triples $(A,yz)$ is $\ell M\binom k2/\binom nb$. Since $\binom nk\binom k2=\binom nb\binom{n-b}2$, this is

$$\ell\cdot\frac MN\binom{n-k+2}2\ge\Pi\cdot k\cdot\frac\ell n\cdot\frac{(n-k+2)(n-k+1)}{n(n-1)}\ge\Pi\cdot k\Bigl(1-\frac kn\Bigr)^3\ge(k-0.01)\Pi .$$

Choose a pair $yz$ uniformly at random, independently of the partitions. The expected number of rows that still complete $yz$ after the deletions is at least $k-0.01-6.02=b-4.03$. This number is never larger than $b$, because these rows are pairwise compatible. By Markov's inequality, with probability at least $1-\frac{4.03}5=0.194$,

$$\text{at least } b-4\text{ pairwise compatible rows complete }yz. \qquad (9.1)$$

Call a set of three points *dense* if more than $0.62\binom{n-3}{k-3}$ edges contain it. *Claim:* at least $0.03\cdot\Pi$ pairs $yz$ are contained in dense sets.

Let $d(yz)$ be the proportion of all $b$-sets that complete $yz$. The mean of $d(yz)$ over all pairs is $\frac MN\binom{n-k+2}2/\binom n2\le\frac{k+1}n$. Consider a set of at least $b-4=k-6$ rows as in (9.1).

*(i) The rows have no common point.* Then two of these rows share at least two points, or any two of them share exactly one point. In the second case take an ordered pair $(A,B)$ of these rows. Some row $C$ among them does not contain the point of $A\cap B$. It meets $A$ and $B$, so it contains a point of $A\setminus B$ and a point of $B\setminus A$. So there are at least $(k-6)(k-7)$ ordered triples $(A,B,C)$ of rows from different layers such that $A$ completes $yz$, $A$ meets $B$, and $C$ contains a point of $A\setminus B$ and a point of $B\setminus A$. For given $yz$ the expected number of pairs $(A,B)$ of rows from different layers such that $A$ completes $yz$ and $|A\cap B|\ge2$ is at most $n^2d(yz)\frac{k^4}{n^2}$. The expected number of such triples $(A,B,C)$ is at most $n^3d(yz)\cdot\frac{b^2}n\cdot\frac{b^2\cdot b(b-1)}{n(n-1)}\le d(yz)k^6$. By Markov's inequality, and after averaging over $yz$, the probability of (i) is at most

$$\frac{k+1}n\left(k^4+\frac{k^6}{(k-6)(k-7)}\right) < 0.006 .$$

*(ii) The rows have a common point* $z_1$, *and* $yz$ *is contained in no dense set.* Let $\pi(z_1)$ be the proportion of the $b$-sets containing $z_1$ that complete $yz$. At most $0.62\binom{n-3}{k-3}$ edges contain $y,z,z_1$, so $\pi(z_1)\le0.62\binom{n-3}{k-3}/\binom{n-1}{b-1}\le0.62$. Counting pairs (completing $b$-set, point in it) gives $\sum_{z_1}\pi(z_1)=nd(yz)$. In each layer at most one row contains $z_1$, and it completes $yz$ with probability at most $\pi(z_1)$. The layers are independent. So for fixed $z_1$ the probability that at least $b-4$ rows contain $z_1$ and complete $yz$ is at most

$$\sum_{i=0}^4\binom bi\pi^{b-i}(1-\pi)^i\le\pi\sum_{i=0}^4\binom bi(0.62)^{b-i-1}(0.38)^i,\qquad\pi=\pi(z_1).$$

Here we used that $\pi^{b-i-1}(1-\pi)^i$ increases for $\pi\le\frac{b-i-1}{b-1}$, and $\frac{b-5}{b-1} > 0.62$. Sum over $z_1$ and average over $yz$. The probability of (ii) is at most

$$(k+1)\sum_{i=0}^4\binom bi(0.62)^{b-i-1}(0.38)^i < 0.157 .$$

At $k=32$ the left side is $0.15686\ldots$. When $k$ grows by 1, each summand is multiplied by at most $\frac{34}{33}\cdot\frac{31}{27}\cdot0.62 < 1$.

So (9.1) happens for a pair $yz$ in a dense set with probability at least $0.194-0.006-0.157 > 0.03$. This proves the claim.

### 9.4 A common point of the dense triples

For a dense set $T$ and a point $u\notin T$ let $a_T(u)$ be the proportion of edges among all $k$-sets that contain $T\cup\lbrace u\rbrace$. For $u\in T$ put $a_T(u)=0$.

*Mean and variance.* Let $\rho > 0.62$ be the proportion of edges among all $k$-sets that contain $T$. Apply the second part of Lemma 7 to the $(k-3)$-sets $A\setminus T$, $T\subseteq A\in\mathcal F$, on $n_1=n-3$ points. With $k_1=k-3$ the degree of $u$ is $a_T(u)\binom{n_1-1}{k_1-1}$. So over the points $u\notin T$ the mean of $a_T$ is $\rho$, and the variance is at most

$$\frac{\binom{n_1-2}{k_1-1}\binom{n_1}{k_1}\rho(1-\rho)}{n_1\binom{n_1-1}{k_1-1}^2}=\rho(1-\rho)\frac{n_1-k_1}{k_1(n_1-1)}\le\frac1{4(k-3)} .$$

Over all $u\in[n]$ the mean is $\rho(1-\frac3n) > 0.619$ and the variance is at most $\sigma^2:=\frac1{4(k-3)}+\frac3n$.

Now let $T_1,\dots,T_l$ be dense sets and $\bar a=\frac1l\sum_ia_{T_i}$. The mean of $\bar a$ is also larger than $0.619$, and its variance is also at most $\sigma^2$, by the triangle inequality for the norm. We use the one-sided Chebyshev inequality: if $\zeta$ has mean 0 and variance $\sigma^2$, then $\Pr(\zeta\le-t)\le\frac{\sigma^2}{\sigma^2+t^2}$. (Apply Markov's inequality to $(\zeta-\sigma^2/t)^2$.) With $t=0.118$,

$$\text{at most }0.383n\text{ points }u\text{ have }\bar a(u)\le0.501. \qquad (9.2)$$

At $k=32$ the bound is $0.38238\ldots$, and it decreases with $k$.

*Common completions.* Let $T$ be dense, and let $u\ne w$ be points with $a_T(u)+a_T(w) > 1.001$. Both values are positive, because they are at most 1. So $u,w\notin T$. Let $\mathcal Z$ be the family of all sets $Z$ of $k-4$ points outside $T\cup\lbrace u,w\rbrace$ for which $T\cup Z\cup\lbrace u\rbrace$ and $T\cup Z\cup\lbrace w\rbrace$ are edges. The number of edges that contain $T\cup\lbrace u\rbrace$ but not $w$ is at least $a_T(u)\binom{n-4}{k-4}-\binom{n-5}{k-5}$, and the same holds with $u$ and $w$ exchanged. There are $\binom{n-5}{k-4}=\binom{n-4}{k-4}-\binom{n-5}{k-5}$ sets $Z$ in total. So

$$|\mathcal Z|\ge1.001\binom{n-4}{k-4}-2\binom{n-5}{k-5}-\binom{n-5}{k-4}=0.001\binom{n-4}{k-4}-\binom{n-5}{k-5} > 0.0005\binom{n-5}{k-4} ,$$

because $\binom{n-5}{k-5}/\binom{n-4}{k-4}=\frac{k-4}{n-4} < 0.0005$. Let $C$ be a set of at most $k$ points. At most $k\binom{n-6}{k-5}=\frac{k(k-4)}{n-5}\binom{n-5}{k-4} < 0.0005\binom{n-5}{k-4}$ of the sets $Z$ meet $C$. So there is a $Z\in\mathcal Z$ with $Z\cap C=\emptyset$. This has two consequences.

1. *Every common completion* $C$ *of* $\lbrace u\rbrace$ *and* $\lbrace w\rbrace$ *meets* $T$. Otherwise there is a $Z\in\mathcal Z$ with $C\cap(T\cup Z)=\emptyset$. But $T\cup Z$ is also a common completion, against Lemma 1.
2. *Any two dense sets* $T,T'$ *intersect.* Suppose they are disjoint. By (9.2) with $l=1$ there are at least $(1-2\cdot0.383)n\ge2$ points at which both $a_T$ and $a_{T'}$ exceed $0.501$. Let $u,w$ be two of them. Then (1) applies to $T'$. There is a $Z\in\mathcal Z$ (for $T$) with $Z\cap T'=\emptyset$, so $T\cup Z$ is a common completion of $\lbrace u\rbrace$ and $\lbrace w\rbrace$ that does not meet $T'$, a contradiction.

*The point* $x$. A dense set contains three pairs, so by Section 9.3 there are at least $0.01\cdot\Pi$ dense sets. Fix one of them. All others meet it, so one of its points, call it $x$, is in at least $\frac\Pi{300}$ dense sets. Consider the graph of the pairs $T\setminus\lbrace x\rbrace$ for these dense sets $T$. It contains $2000k$ pairwise disjoint edges. Otherwise the fewer than $4000k$ endpoints of a maximal matching would meet all edges, and there would be at most $4000kn < \frac\Pi{300}$ of them. Let $T_1,\dots,T_{2000k}$ be the corresponding dense sets, let $\bar a$ be the average of their functions, and

$$W=\lbrace u\in[n]:\bar a(u) > 0.501\rbrace .$$

Then $x\notin W$, because $a_{T_i}(x)=0$ for all $i$, and $n-|W|\le0.383n$ by (9.2).

Let $u\ne w$ be two points of $W$. The average of $a_{T_i}(u)+a_{T_i}(w)$ over $i$ is larger than $1.002$, and each of these sums is at most 2. So more than $0.001\cdot2000k=2k$ of them are larger than $1.001$. Let $C$ be a common completion of $\lbrace u\rbrace$ and $\lbrace w\rbrace$. By (1), $C$ meets more than $2k$ of the sets $T_i$. If $x\notin C$, then $C$ meets more than $2k$ of the pairwise disjoint sets $T_i\setminus\lbrace x\rbrace$, although it has only $k-1$ points. So $x\in C$. This means: if $Y$ is a trace at $x$, then there is at most one $u\in W$ with $Y\cup\lbrace u\rbrace\in\mathcal F$. So the rule for $W$ from Section 8 holds for this set $W$ as well.

### 9.5 Counting outside edges

Let $X=[n]\setminus\lbrace x\rbrace$, $U=X\setminus W$ and $u=|U|$. Then $u\le0.383n-1 < 0.39v$. We count the $kq$ pairs $(a,A)$ with $a\in A\in\mathcal H$ as in Step 2 of Section 8. The arguments there use only the rule for $W$ and the bound for $u$ points. By the rule at most $S$ pairs have $a\in W$. By (8.2) at most $\frac{uS}{v-u-k+2}$ pairs have $a\in U$ in edges that meet $W$. At most $2k(\frac uv)^{k-1}S$ pairs are in edges $A\subseteq U$. Hence

$$\frac{kq}S\le1+\frac{0.39}{0.61-\frac{k-2}v}+2k\cdot0.39^{k-1} < 1.65 .$$

This proves Proposition 15, because $m=q-r\le q$. ∎

## 10. End of the proof

Let $k\ge32$. We prove Theorem 1 by induction on $n\ge2k+1$. Suppose that it holds for all $n'$ with $2k+1\le n' < n$, and let $\mathcal F$ be an admissible family on $[n]$ with $|\mathcal F|=M$. There is a point $x$ with $m\le1$:

- If $n\le3k$, this is Proposition 8, which does not use the induction hypothesis.
- If $3k < n\le k^3$, this is Proposition 13.
- If $k^3 < n < \frac45k^7$, then $m\le q\le0.001S$ for a point $x$ of maximum degree by Proposition 10, and $v=n-1\ge k^3$. So Proposition 14 applies in case I.
- If $n\ge\frac45k^7$, then $m\le1.65S/k$ for some point $x$ by Proposition 15, and $v\ge\frac45k^7-1$. So Proposition 14 applies in case II.

By Lemma 4 every admissible family on $[n]$ has at most $M$ members, and those with $M$ members have type 1 or type 2. Conversely both types are admissible and have $M$ members, as shown in Section 1. ∎

## 11. The finite part

The program [scripts/check.py](scripts/check.py) uses only integers and fractions. Parts A to D are needed for the proof. They treat **every** pair $(k,n)$ in the stated range, partly by intervals of $n$, and they stop with an error if a single $n$ cannot be settled.

**Part A (Proposition 8):** all pairs with $32\le k < 200$ and $2k+1\le n\le3k$, 19404 pairs. For each pair the program computes $E$, $\Lambda$ and $t$ as fractions and checks the four inequalities (5.1). It takes the integer part $Q$ of the right side of (5.2) and improves it as long as possible with two rules: if $H=1-(2Q-2)\frac nN > 0$, then $q\le1+\frac E{2H}$ by (5.3), and if $D-Q+2 > 0$, then $q\le\binom v{2k-1}/(D-Q+2)$ by Lemma 6. If $Q\ge4$, it assumes $q\ge z$ with $z=4$ and replaces $z$ by the right side of (5.4) until $z > Q$. This succeeds for all pairs, so $q\le3$.

**Part B (Proposition 13):** all pairs with $32\le k < 300$ and $3k+1\le n\le k^3$. The range of $n$ is divided into intervals $[n_0,n_1]$, 5675 in total, and each interval is settled at once as follows. An index 0 or 1 means that a quantity is taken at $n_0$ or $n_1$.

1. Put $R'=\frac{n_1}{D_0}+\frac{2n_1(n_1-k)}{k^2\binom{2k}k}\cdot\frac{S_0}{G_0}$. By the monotonicity noted after (6.3), $R\le R'$ for all $n$ in the interval. The program needs $R' < 1$ and puts $Q=\lfloor P_1/(1-R')\rfloor$, so $q\le Q$ by (6.2).
2. Suppose $m\ge2$. The numbers $w(i)$ increase with $c$, and $L(i)$ decreases. So if the condition in (3.3) holds for $i$ at $n_0$, it holds in the whole interval. This excludes $2,\dots,h_0-1$ for some $h_0\ge2$, and $q\ge l:=w_0(h_0)+r_0$. If $l$ outside edges are chosen, the average of their pairwise intersections is at least $\frac{k(lk-v)}{v(l-1)}$. This decreases in $v$, so it can be taken at $v_1$. If it exceeds $h_0$, the program raises $h_0$ and $l$ and repeats this. If $l > Q$, the interval is settled.
3. The range $l\le q\le Q$ is divided into intervals $[l',l'']$. On such an interval $m=q-r\le l''-r_0$, so the largest intersection is at most the largest $h$ with $w_0(h)\le l''-r_0$. The right side of (7.1) is at most $\lfloor\gamma(h)\rfloor(1-\frac{r_0}{l''})$. The left side is at least its value with $c_0$, $v_1$ and $q=l'$. If the latter is larger, (7.1) is violated, and the interval is excluded.

**Part C (Proposition 10):** all pairs with $32\le k < 300$ and $k^3 < n\le\lceil\frac45k^7\rceil$, in 8094 intervals. With $R'$ and $Q$ as in part B it checks $1000Q\le S_0$. Since $S$ increases with $n$, this gives $q\le0.001S$.

**Part D (Proposition 14):** for $32\le k < 300$ the negation of (8.5), for $v=k^3$ with $\varepsilon=0.001$, $\kappa=2.5$, and for $v=\lceil\frac45k^7\rceil-1$ with $\varepsilon=\frac{1.65}k$, $\kappa=2.3$. Larger $v$ follow by monotonicity. The largest value of the right side is $0.398$ in case I and $0.974$ in case II, both at $k=32$. The left side is at least $0.9968$.

**Part E** is only a control. It evaluates the constants of Section 9 for $32\le k\le400$ and the comparisons in the next table for some values of $k$.

The comparisons of exponentials and polynomials, each needed for all $k\ge k_0$:

| Used for | Inequality | $k_0$ | Base $g$ | Degree $e$ | $\log_{10}$ of (left side / right side) at $k_0$ |
|---|---|---|---|---|---|
| Section 5.4, bound for $t$ | $2^k > 1296k^3(2k+1)$ | 200 | 2 | 4 | 47.5 |
| Section 5.4, at $c=k$ | $(\frac{32}{27})^k > 20(2k+1)^2$ | 200 | 1.185 | 2 | 8.2 |
| (6.5), first term below $\frac14$ | $4^k > 8(2k+1)k^7$ | 300 | 4 | 8 | 159.5 |
| (6.5), second term below $\frac14$ | $(\frac{64}{27})^k >\frac{32}3k^{12}(2k+1)^2$ | 300 | 2.370 | 14 | 76.1 |
| Proposition 10 | $4^k > 4000k^6(2k+1)$ | 300 | 4 | 7 | 159.3 |
| Section 7, $\tau\le3.12$ | $2^k > 20(2k+1)^2(\frac{27}{16})^k(\frac32)^{0.12k}$ | 300 | 1.128 | 2 | 8.9 |
| Section 7, $\binom kj$ | $2^k > 4(k+1)3^{k/2}$ | 300 | 1.154 | 1 | 15.6 |
| Section 7, $\tau\le10$, bound for $d$ | $(\frac{64}{27})^k > 36(2k+1)^2\cdot20^{k/4}$ | 300 | 1.120 | 2 | 7.7 |
| Section 7, $\tau\le10$, end | $(\frac54)^{k-1}5^{k/4-1} > 36k(k+1)(2k+1)(\frac{27}{16})^k$ | 300 | 1.107 | 3 | 3.2 |
| Section 7, $\tau > 10$ | $4^k(\frac89)^k > 4(2k+1)k^2e^k$ | 300 | 1.308 | 3 | 26.6 |

From $k$ to $k+1$ the quotient of the two sides is multiplied by at least $g\bigl(\frac{k_0}{k_0+1}\bigr)^e$, which is larger than 1 in every row.

## 12. Remarks

**Where the number 32 comes from.** The spectral estimate says nothing once $R\ge1$, that is for $n$ larger than about $k\sqrt{\binom{2k}k/2}$. Section 9 needs $n\ge\frac45k^7$. The inequality $\frac45k^7\le k\sqrt{\binom{2k}k/2}$ fails for $9\le k\le31$ and holds from $k=32$ on. Several constants are also tight at $k=32$: the right side of (8.5) is $0.974$ in case II, the bound $0.157$ in Section 9.3 stands against $0.15686$, and $0.383$ in (9.2) against $0.38238$. So the constants in these places cannot be rounded generously.

**Smaller uniformities.** With additional inequalities the same method gives the statement of Theorem 1, including the two types, for all $n$ from $2k+1$ up to the following limits.

| $k$ | Last $n$ |
|---|---|
| 4 | 23 |
| 5 | 38 |
| 6 | 81 |
| 7 | 160 |
| 8 | 278 |
| $9\le k\le31$ | $\left\lfloor k\sqrt{\binom{2k}k/2}\right\rfloor$ |

For example, the last line is $1403$ for $k=9$ and $14954541910$ for $k=31$. These ranges are **not proved in this file**. The additional inequalities are in the original text, [referees/reviewed_text.md](referees/reviewed_text.md), and they were checked by the referees. The finite verification is in [scripts/astra/](scripts/astra/), with a second, independently written program in [scripts/referee/small_k.py](scripts/referee/small_k.py). The limits are limits of the method. We know no counterexample beyond them, and for each fixed $k\ge4$ the statement is known for all sufficiently large $n$ (Huang, Ma and Yang, and Liu).

[EXTENSION.md](EXTENSION.md) goes past this table. It removes the upper limit for every $k\ge10$, raises the last four entries above to $55$, $128$, $289$ and $641$, adds the ranges $n\ge10^6$, $n\ge60000$ and $n\ge20000$ for $k=7,8,9$, and proves Theorem 1 again for $k\ge10^4$ by an argument that uses no computation. It has one referee, where this file has two. [EXTENSION_K4.md](EXTENSION_K4.md) then closes every remaining gap for $4\le k\le9$.

**The case of triples is different.** For $k=3$ the formula is false for some $n$. Zhang proves that the maximum is at most $\binom n2$ for every $n$, with equality for all $n\ge5$ with $n\equiv1,5\pmod{20}$. This exceeds $\binom{n-1}2+\lfloor\frac{n-1}3\rfloor$.

**Sources of the ideas.** Most of the ingredients have been used for this problem or for related ones.

- Lemma 2(1) and the heavy sets: this is inequality (IV.2.2) of Liu, with his bad sets. The corresponding notion in the paper of Huang, Ma and Yang is that of deficient links. Section 8 follows the strategy of their argument near a star. It differs in counting only pairs at the points of $W$, and in the buckets of Step 4.
- Section 9.2: the representation by a bipartite structure of blocks and points and the deletion argument are those of Huang, Ma and Yang. Lemma 16 is a version of one of their lemmas with explicit costs. The independent random partitions and the dense triples are used to obtain an explicit range.
- Sections 4 to 6: that families with few disjoint pairs are close to a star is a theorem of Das and Tran, and there is related work on supersaturation by Balogh, Das, Liu, Sharifzadeh and Tran. Lemma 7 is the standard spectrum of the Kneser graph.

The references are in [README.md](README.md#references).
