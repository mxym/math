# The quadratic tail of Frobenius numbers and genera of integer triples

**Research note, internally checked.** For three distinct positive integers \(a,b,c\) with \(\gcd(a,b,c)=1\), let \(F\) be the largest integer not in \(\langle a,b,c\rangle\), with \(F=-1\) when all nonnegative integers are represented, and let \(G\) be the number of positive unrepresented integers. The triple need not be a minimal generating set.

**Theorem.** For each fixed \(t>0\), among unordered triples \(a,b,c\le X\) satisfying these conditions, the numbers with \(F\ge tX^2\), and with \(G\ge tX^2/2\), both equal
\[
 C(t)X^2+O_t(X\log(2X)).
 \tag{1}
\]
Put
\[
 \begin{split}
 Q_{d,m,n}(t)&=\{(x,y)\in(0,1]^2: mx+ny\le d,\quad xy\ge dt\},\\
 B_s(t)&=\begin{cases}1/s-t+t\log(st)& st<1,\\0&st\ge1.\end{cases}
 \end{split}
\]
Then
\[
 C(t)=\frac{1}{\zeta(2)}
 \left(
  \frac12\sum_{\substack{d,m,n\ge1\\\gcd(d,m,n)=1}}
       \frac{\operatorname{area}(Q_{d,m,n}(t))}{d}
  +\sum_{s\ge2}\varphi(s)B_s(t)
 \right).
 \tag{2}
\]
Only \(d,m,n,s\le 1/t\) can contribute positive area. In particular, for \(1/3<t<1/2\),
\[
 C(t)=\frac{3}{4\zeta(2)}
        \big(1-2t+2t\log(2t)\big).
 \tag{3}
\]
The quadratic scale is larger than the usual \(X^{3/2}\) scale for a typical triple. The same proof gives \(F-2G=O_t(X)\) uniformly whenever \(F\ge tX^2\) or \(G\ge tX^2/2\).

## Context

The extremal genus problem [Erdős 434](https://www.erdosproblems.com/434) was settled by G. Kiss, *On the extremal Frobenius problem in a new aspect*, Ann. Univ. Sci. Budapest. Eötvös Sect. Math. **45** (2002), 139–142; see also his [exposition](https://dea.lib.unideb.hu/bitstreams/f1ad4b8f-a301-42a6-adaa-2b52e45c9b40/download). For the extremal Frobenius number itself, [Dixmier](https://www.sciencedirect.com/science/article/pii/0022314X9090150P) and [Hamidoune](https://studylib.net/doc/10525600/on-the-diophantine-frobenius-problem-n) give bounds and sharper structural results. In particular, the arithmetic-progression and redundant-generator shapes are already central to Hamidoune's §5 exceptional families; Theorem 5.1 and §6 concern the corresponding extremal range. This note does not use Hamidoune's precise linear terms or claim these shapes as new.

[Marklof](https://arxiv.org/abs/0902.3557) gives the usual-scale lattice covering-radius limit; [Strömbergsson](https://arxiv.org/html/1104.0108v1), Theorems 2 and 3, gives its large-radius asymptotic and uniform upper bounds. The order \(O_t(X^2)\) for the Frobenius count also follows from the latter uniform bound with its modified normalization. The contribution here is the explicit coefficient, with an error bound, at the simultaneous finite-range quadratic threshold, and the identical coefficient for genus at half that threshold. For the relation between the three-generator Frobenius problem and minimal integer relations, see [Moscariello](https://www.sciencedirect.com/science/article/pii/S0022314X17300458).

## 1. A bounded relation for every quadratic-scale triple

For a generator \(a\), let \(w_r\) be the smallest representable integer congruent to \(r\bmod a\), \(0\le r<a\). Such an integer exists in each class: the directed residue graph with steps \(b,c\) is connected since the three generators are jointly coprime, and a residue in the subgroup they generate can be reached with nonnegative steps in this finite group. Counting gaps in each progression gives
\[
 F=\max_r w_r-a,\qquad
 G=\frac1a\sum_{r=0}^{a-1}w_r-\frac{a-1}{2}.
 \tag{4}
\]
The directed graph also gives \(w_r\le(a-1)X\): a shortest path in number of edges is simple. These facts hold for any choice of the anchor \(a\).

Choose \(a=\min(a,b,c)\), and consider the rank-two lattice
\[
 \Lambda=\{(u,v)\in\mathbb Z^2:\ bu+cv\equiv0\bmod a\},
 \qquad \det\Lambda=a.
\]
If its shortest nonzero vector is \(w\), it is primitive in \(\Lambda\) and can be completed to a basis \(w,w'\). Subtract multiples of \(w\) so that the component of \(w'\) along \(w\) has length at most \(|w|/2\). The perpendicular component has length \(a/|w|\). Since \(|w'|\ge |w|\), we have \(|w|^2\le 2a/\sqrt3\), so \(|w|+|w'|\ll a/|w|\).

Every integer coset of \(\Lambda\) has a representative \((u,v)\) with \(0\le u,v\ll a/|w|\). Indeed, aim at a point \((R,R)\) with \(R=|w|+|w'|\); expressing a coset representative minus that point in the basis and rounding both coefficients gives an integer representative within \(R\) in each coordinate. In (4) this bounds every \(w_r\) by \(O(Xa/|w|)\).

If \(F\ge tX^2\) or \(G\ge tX^2/2\), the bound \((a-1)X\) shows \(a\gg_t X\), and the lattice bound shows \(|w|\ll_t1\). Lifting \(w=(u,v)\) to the exact relation
\[
 -\frac{bu+cv}{a}\,a+ub+vc=0
\]
gives all three coefficients \(O_t(1)\). Divide out their common divisor. Thus a finite list of primitive integer relation normals, depending only on \(t\), covers all the triples counted in (1).

## 2. Leading invariants on each relation plane

A bounded relation takes one of two forms after permuting the entries and possibly changing its sign.

### 2.1 A relation using all three entries

Fix positive \(d,m,n\) with \(\gcd(d,m,n)=1\), and suppose
\[
 d c=m a+n b .
\]
Then, uniformly for \(a,b,c\le X\) on this plane,
\[
 F=\frac{ab}{d}+O_{d,m,n}(X),\qquad
 G=\frac{ab}{2d}+O_{d,m,n}(X).
 \tag{5}
\]
To prove this let \(g=\gcd(a,b)\), \(A=a/g,\ B=b/g\), \(C=c\). Since \(\gcd(g,C)=1\), we have \(g\mid d\); set \(D=d/g\). Let \(F',G'\) refer to \(\langle A,B,C\rangle\). In the residue class \(\ell C\bmod g\), \(0\le \ell<g\), representable integers are exactly \(\ell C+g\langle A,B,C\rangle\). Indeed the coefficient of \(C\) must be \(\ell\bmod g\), and the remaining multiples of \(g\) can be divided through. It follows that
\[
 F=gF'+(g-1)C,\qquad
 G=gG'+(g-1)(C-1)/2.
 \tag{6}
\]
For the genus, the extra offsets before \(\ell C\) sum to \(\sum_{\ell<g}\lfloor\ell C/g\rfloor=(g-1)(C-1)/2\). For the Frobenius formula take the largest unrepresented integer in each residue, allowing negative integers as usual.

We have \(D C=m A+n B\) and \(\gcd(A,B)=1\). If \(A\) is bounded in terms of the fixed coefficients, (5) follows from the simple residue bound anchored at \(a=gA\); thus assume \(A\) large. Put \(h\equiv C B^{-1}\bmod A\), \(0\le h<A\). Average or maximize the Apéry representatives for \(\langle A,B,C\rangle\), relabeling the residue \(Bt\bmod A\) by \(t\):
\[
 w'_t=\min_{0\le i<D}\big\{iC+B((t-ih)\bmod A)\big\},
 \quad 0\le t<A .
 \tag{7}
\]
In fact, \(DC=mA+nB\) permits reduction of the \(C\)-coefficient modulo \(D\) at nonnegative cost in the other two coefficients. For each remaining \(i\), the minimum uses the least nonnegative permissible \(B\)-coefficient and no \(A\)-terms.

Write \(Dh=n+kA\). The identity \(hB-C\equiv0\bmod A\), multiplied by \(D\), gives \(kB\equiv m\bmod D\); also \(kA\equiv-n\bmod D\). Thus \(\gcd(k,D)=1\). The \(D\) starting residues \(ih\bmod A\) are consequently spaced in cyclic order by \(A/D+O_{d,m,n}(1)\): for \(i<D\), their coordinates differ from \((ik\bmod D)A/D\) by the bounded displacement \(in/D\) for large \(A\). This includes \(D=1\), with a single residue and one gap of length \(A\).

Let \(r_t=\min_{0\le i<D}((t-ih)\bmod A)\). On a cyclic gap of length \(L\) between starting residues, these distances run from \(0\) to \(L-1\). Hence their maximum is \(A/D+O_{d,m,n}(1)\) and their mean is \(A/(2D)+O_{d,m,n}(1)\), by summing \(L(L-1)/2\) over the gaps. Formula (7) lies between \(Br_t\) and \(Br_t+(D-1)C\). Now (4) and (6) give (5) since \(gAB/D=ab/d\).

### 2.2 A relation using two entries

Fix relatively prime \(1\le r<s\) and write \(a=rh,\ b=sh\), with third entry \(c\). Then \(\gcd(h,c)=1\). The same residue decomposition modulo \(h\) gives (6) with \(g=h\), \(C=c\), and \(\langle r,s,c\rangle\) as the smaller semigroup. Its gap count and its Frobenius number are bounded in terms of \(r,s\) since it contains \(\langle r,s\rangle\). Therefore
\[
 F=hc+O_{r,s}(X),\qquad G=hc/2+O_{r,s}(X).
 \tag{8}
\]
The possibility of equal generators is excluded throughout the count. Equations (5) and (8) applied to the bounded relation in §1 prove the asserted comparison between \(F\) and \(2G\).

## 3. Counting lattice points and avoiding double counting

Take any finite list of primitive normals that contains those supplied by §1, and enlarge it to include the bounded coefficients giving the positive areas in (2). In case (5) the conditions giving positive area force \(d\le 1/t\) from \(xy\ge dt\), and \(m,n\le1/t\) from \(mx+ny\le d\) and both \(x,y\ge dt\). In case (8), the normalized leading expression \(hc/X^2\) is at most \(1/s\). Thus all the required normals really can be included in one finite list. The remaining normals in the list with zero main area cause no problem in the estimates below.

For fixed \(d,m,n\), let \(a,b\) be the ordered pair on the two-entry side of the relation. The integrality condition on \(c\) is
\[
 (a,b)\in\{(u,v)\in\mathbb Z^2:mu+nv\equiv0\bmod d\},
\]
a fixed lattice of index \(d\) by \(\gcd(d,m,n)=1\). Requiring \(k\mid a,b,c\) is equivalent to requiring \((a,b)/k\) in this same lattice, not just \(k\mid a,b\). Ignoring the \(O_{d,m,n}(X)\) approximation error in (5) for a moment, the scaled real region for the count is \(Q_{d,m,n}(t)\). For type (8), the lattice is \(\mathbb Z^2\) in \((h,c)\), the real region has \(0<h/X\le1/s,\ 0<c/X\le1,\ hc/X^2\ge t\), and the primitive condition is \(\gcd(h,c)=1\). Its area is \(B_s(t)\) by integrating \(1-t/x\) from \(t\) to \(1/s\) when \(st<1\).

For either region, counting all lattice points in a dilate of size \(Y\) gives the area times \(Y^2\) divided by the index, with error \(O_t(Y+1)\) for each of the finitely many fixed lattices. One can tile by fundamental parallelograms and note that the line and hyperbola boundary has finite length; the count of tiles touching the boundary is \(O_t(Y+1)\). The same argument applies to the band of thickness \(O_t(1/X)\) in the normalized leading product, on either side of \(t\) (or \(dt\)). This band has area \(O_t(1/X)\): within the unit box and near a fixed positive product, one coordinate is bounded below and one can integrate the allowed interval of the other. Its boundary length is uniformly bounded. The approximation error in (5) and (8) therefore changes the count by only \(O_t(X)\), even before imposing primitivity. Removing coincidences of entries costs at most \(O_t(X)\) as well.

Möbius inversion over \(k\le X\) now gives the claimed primitive factor \(1/\zeta(2)\) times each area divided by its lattice index. The accumulated counting error is \(O_t(X\log(2X))\). The omitted main tail is \(O_t(X)\) because \(\sum_{k>X}k^{-2}=O(1/X)\).

Finally, two different primitive relation planes in a fixed coordinate order intersect in a line through the origin. A line has at most one positive primitive triple, so across a finite list all overlaps of distinct planes cost \(O_t(1)\) among primitive triples. In the nonzero-coefficient sum, permuting the ordered pair \(a,b\) gives each unordered triple twice; this is distinct from overlap of two different intrinsic relations. The factor \(1/2\) also applies when \(m=n\) since the entries \(a,b\) differ. In the zero-coefficient sum the ratio \(r<s\) orders the two proportional entries, so no factor \(1/2\) is needed and there are \(\varphi(s)\) possible \(r\). These observations give (1)–(2) for \(F\) and \(G\).

## 4. Upper-band evaluation

For \(1/3<t<1/2\), the only nonzero-coefficient contribution is \((d,m,n)=(2,1,1)\). Indeed \(d\ge3\) is impossible by \(xy\le1\); for \(d=1\) the product is at most \(1/(4mn)\); for \(d=2\), \(mn\ge2\) gives \(xy\le1/(mn)\le 1/2<2t\). For \((2,1,1)\) the area is \(1-2t+2t\log(2t)\). The zero-coefficient contribution is \(s=2\) alone, with \(B_2(t)=(1-2t+2t\log(2t))/2\). This yields (3). Below \(t=1/3\), additional relation planes do contribute; for example the non-arithmetic progression \(\{X-3,X-1,X\}\) has \(F=X^2/3+O(X)\) by \(3(X-1)=(X-3)+2X\).

The proof counts unordered triples of generators, not distinct numerical semigroups, and is for each fixed positive \(t\); no uniformity as \(t\downarrow0\) is asserted.

**Separate finite check.** A residue-graph calculation checked 22,375 jointly coprime distinct triples with all entries at most 55, including 8,805 fixed-relation instances for (6)–(7) with d, m, n at most 4 and A greater than 1. The enumeration tests the exact identities, not the asymptotic coefficient.
