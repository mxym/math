# Affine collisions between two products of consecutive blocks

For positive integral \(a\), integral \(b\), and \(k\ge2\), define the block polynomial
$$
F_{k;a,b}(x)=\prod_{j=0}^{k-1}(ax+b+j).
$$
Its \(k\) factors are consecutive integers at positive integral \(x\) large enough. Consider polynomial identities between products of two such blocks on each side. An identity is **trivial** if its multisets of block parameters on the two sides are equal, including lengths when they may vary.

**Theorem.**

1. If the four blocks all have the same length \(k\ge3\), every identity is trivial. This holds even if the blocks have some equal values or overlapping ranges.
2. For common length \(k=2\), all nontrivial identities are parametrized below. Their four slopes are distinct. In particular
   $$
   (3x)(3x+1)(2x+1)(2x+2)
   =(x)(x+1)(6x+2)(6x+3).                                      \tag{1}
   $$
3. Even for varying lengths, there is no identity whose four blocks are eventually pairwise disjoint and all have length at least \(4\).

As a consequence of (1), **no set of natural density one** can have distinct products for all unions of two disjoint index blocks of length \(2\). In fact every set with upper natural density greater than \(29/30\) has such a collision. This is a two-block variant, not a contradiction to Erdős #421: [Chojecki's theorem](https://arxiv.org/abs/2609.17543) concerns products of a **single** consecutive block in a density-one increasing sequence.

## 1. Root multisets and the largest slope

It is convenient to work with the negatives of the roots. A block of slope \(a\) and length \(k\) contributes consecutive points
$$
\frac{b}{a},\frac{b+1}{a},\ldots,\frac{b+k-1}{a}
\quad\text{on the grid }a^{-1}\mathbb Z.
$$
An equality of the products means equality of these multisets of points, including multiplicity, and equality of the products of leading coefficients. With all blocks of length \(k\), the latter condition is \(ab=cd\) for the slopes \(a,b\) on one side and \(c,d\) on the other. A point \(j/a\) belongs to the grid \(c^{-1}\mathbb Z\) precisely when \(a/\gcd(a,c)\mid j\).

We use two short elementary observations about distinct grids:

* No four consecutive integers can be covered by the multiples of two integers \(r,s>1\). Each divisor could cover at most two of the four integers. If one is \(2\), the other would have to cover both odd integers whose difference is \(2\), which is impossible. If neither is \(2\), a divisor can hit two of the four integers only by hitting the endpoints, so the two divisors cannot cover all four.
* When three consecutive integers are matched to two such grids, one grid has to receive both endpoints, since no divisor \(>1\) can divide two adjacent integers. Its divisor is then \(2\). The middle integer is matched to the other grid.

## 2. Common and unequal slope multisets for equal lengths

First suppose the two sides have the same slope multiset. If all slopes equal \(a\), the multiset of numerator intervals' starting points is determined by the point multiset: the least present numerator is the least start, its multiplicity is the multiplicity of that start, and we can subtract those full length-\(k\) blocks and repeat. The equalities are therefore trivial in this case.

If the common slopes are \(a>b\), let \(U,U'\) be the length-\(k\) progressions belonging to \(a\) on the two sides and \(V,V'\) their \(b\)-counterparts. A signed multiplicity equality is
$$
1_U-1_{U'}=1_{V'}-1_V.
$$
Thus all differing points on the left belong to \(b^{-1}\mathbb Z\). If the \(a\)-block starts differ by at least two numerator units, \(U\setminus U'\) or \(U'\setminus U\) contains two consecutive \(a\)-grid points, impossible on the \(b\)-grid since \(a/\gcd(a,b)>1\). If the starts differ by exactly one unit, the left has two distinct nonzero points a distance \(k/a\) apart. The support on the right then also has size two, so for \(k\ge2\) its starts also differ by one unit and the distance is \(k/b\). This is impossible as \(a\ne b\). The only remaining case is \(U=U'\), whence \(V=V'\).

Now assume the slope multisets differ. Because \(ab=cd\), there is no slope common to the two sides: one common slope would imply equality of the other. Reorder the sides and blocks so that \(a\) is a largest slope; in particular \(c,d<a\). The numerators of its roots must be covered by the multiples of \(a/\gcd(a,c)>1\) and \(a/\gcd(a,d)>1\). This contradicts the four-integer observation when \(k\ge4\).

For \(k=3\), take a bijection of the six roots on each side including multiplicities. The \(a\)-block has its two endpoints matched to one opposite block, say the \(c\)-block, and its middle root matched to the \(d\)-block. The three-integer observation gives \(\gcd(a,c)=a/2\), so \(c=a/2\) since \(c<a\). The equality \(ab=cd\) then gives \(d=2b\). Two roots of the \(d\)-block must match to the \(b\)-block. As \(d/\gcd(d,b)=2\), these two roots are its endpoints, and its middle root matches the middle root of the \(a\)-block. Call that common point \(z\).

The endpoints \(z\pm1/a\) of the \(a\)-block are consecutive points of the \(c\)-block grid, of step \(2/a\). Its third point is therefore one of \(z\pm3/a\). Likewise the \(b\)-block contains the consecutive points \(z\pm1/d\), and its third point is one of \(z\pm3/d\). Those two remaining points must match each other, forcing \(a=d\), a contradiction. Multiplicity causes no issue: the argument follows matched occurrences, not an assumption that all six points on each side are different. This proves part 1.

For part 3 take a block of maximal slope \(a\). A block of the same slope on the other side cannot supply any of its points: equal grid positions at equal slopes would give identical affine factors, contradicting eventual disjointness of the four integer blocks. All other opposite blocks have smaller slopes, so their grids again require covering at least four consecutive numerators by at most two sets of multiples of divisors \(>1\). This is impossible, with no need for the four lengths to be equal.

## 3. Exact classification at length two

A block of length two pairs two distinct points on the line, and its slope is the reciprocal of their distance. If the product is nontrivial, its four root points are all distinct. Indeed a repeated point may occur at most twice (the endpoints of each pair are distinct), and if twice its two copies must occur in separate pairs on both sides. The partners are then forced as an unordered pair, making the identity trivial. Thus write \(x_1<x_2<x_3<x_4\), with successive spacings \(u,v,w>0\).

The three possible pairings have products of distances
$$
uw,\qquad (u+v)(v+w),\qquad (u+v+w)v,
$$
corresponding respectively to adjacent, crossing, and nested pairs. The crossing product exceeds the adjacent product, and exceeds the nested product by \(uw\). Thus the only possible equality of leading coefficients between different pairings is between adjacent and nested, with
$$
uw=v(u+v+w).
$$
Write \(a=1/u,\ b=1/w\) for the adjacent slopes, and \(c=1/(u+v+w),\ d=1/v\) for the outer and inner nested slopes. The equation is equivalently
$$
ab=cd,\qquad ab=c(a+b+c),
\qquad (a-c)(b-c)=2c^2.                                         \tag{2}
$$

All solutions have the following parameters. Take coprime positive integers \(r,s\), let \(h=r/\gcd(r,2)\), and choose any positive integer \(c\) divisible by \(sh\). Put
$$
A=1+\frac r s,\qquad B=1+\frac{2s}{r},
\qquad (a,b,d)=(cA,cB,cAB).
$$
Take any integer \(z\) with \(z\equiv0\bmod s,\ z\equiv-1\bmod h\); this is consistent since \(\gcd(s,h)=1\). Set
$$
x_1=\frac z c,\quad x_2=x_1+\frac1a,\quad
x_4=x_1+\frac1c,\quad x_3=x_4-\frac1b.
$$
Use \((x_1,x_2)\) at slope \(a\) and \((x_3,x_4)\) at slope \(b\) on one side; use \((x_1,x_4)\) at slope \(c\) and \((x_2,x_3)\) at slope \(d\) on the other. For a pair \((x_i,x_j)\) of slope \(e\), its block offset is \(e x_i\). By (2) the inner distance is \(1/d\). The four offsets are indeed integers:
$$
a x_1=Az,\quad b x_3=B(z+1)-1,\quad c x_1=z,\quad
d x_2=B(Az+1).
$$
The first two integrality conditions are exactly the congruences on \(z\). The last follows since \(Az+1=z+1+rz/s\), divisible by \(h\), the denominator of \(B\) in lowest terms. Conversely (2), with \(a,b>c\), determines \(r/s=a/c-1\) and hence \(B=b/c\); their reduced denominators are \(s,h\). The integral slopes \(a,b\) then require \(sh\mid c\), and the offsets require precisely the conditions on \(z\) just stated. Thus these parameters characterize all nontrivial identities up to ordering within each side and swapping sides. Since \(A=B\) would give \(A-1=\sqrt2\), the slopes \(a,b\) are distinct, and \(c<\min(a,b)\le\max(a,b)<d\). The four blocks consequently become disjoint for all sufficiently large integer parameters. Equation (1) is the instance \(r=2,s=1,c=1,z=0\).

## 4. Density consequence

For each integer \(4\le n\le\lfloor(X-3)/6\rfloor\), the eight integers of (1) are pairwise distinct and at most \(X\). If all eight belong to a set \(S\subset\mathbb N\), each of the four genuine consecutive pairs is also a consecutive index block in the increasing enumeration of \(S\). The products for the two displayed unions of blocks then coincide. Each deleted integer from \([1,X]\) can spoil at most five values of \(n\): the two forms of slope \(1\) can each contribute once, and for any slope \(2,3,6\) the two offsets are distinct modulo that slope and each form is injective. If there is no collision, there must thus be at least \(X/30-O(1)\) deleted integers up to \(X\). In particular \(\overline d(S)\le29/30\). This constant is not asserted optimal. If one requires a retained element strictly between the two chosen pairs on either side in the enumeration, take \(2n+3\) as an additional required element; the same density-one obstruction holds, with the weaker upper bound \(35/36\).

The affirmative phenomenon for a single block in #421 is not being re-proved or strengthened here. The rigidity at lengths \(k\ge3\) rules out **affine polynomial identities of the specified type**, not individual numerical equalities at such lengths, nonaffine parametrizations, or collisions among more blocks.

## Precedents and verification

Besides [Chojecki, *Distinct Consecutive Products*](https://arxiv.org/abs/2609.17543), related work includes [Hajdu and Tijdeman, §10](https://doi.org/10.1112/jlms.12746), on equal products formed by selecting factors in one short block on each side in two separate integer variables, [Bauer and Bennett, *On a question of Erdős and Graham*](https://personal.math.ubc.ca/~bennett/Erdos-Graham.pdf), on products of several disjoint blocks that are integer squares, and [Tengely and Ulas, §2, Theorems 2.1–2.4](https://arxiv.org/abs/1601.05032), on related integer and polynomial solutions with different block arrangements. None of these is the one-parameter affine two-versus-two classification above; in particular no square-block nonexistence assertion is made. An exact finite check of 328,797 product signatures, taking slopes \(1\) through \(18\), offsets \(-8\) through \(8\), and common lengths \(2\) through \(8\), found 17 nontrivial duplications, all at length \(2\) and in the classified pairing. A separate check tested 1,674 parameter instances over the rationals. These checks do not replace the proof. This note has not been externally refereed or formalized.
