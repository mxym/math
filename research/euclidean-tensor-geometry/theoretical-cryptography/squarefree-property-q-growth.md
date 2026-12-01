# A square-root growth criterion for squarefree property Q

Mathematical note, 2026-12-01.

**Abstract.** For an admissible set of \(m\) integer offsets in \([1,X]\), if \(X\ge\exp(C\sqrt m)\), one can translate all offsets simultaneously to squarefree numbers by some integer \(n\in[X/2,X]\). We give a relative count in a chosen residue class and deduce that \(a_j\ge\exp(C\sqrt j)\) for infinitely many \(j\) suffices for property Q. This improves the sufficient condition of van Doorn–Tao, without matching their counterexample scale or giving the strictly consecutive-gap assertion.

## Finite statement

A finite set \(A\) of positive integers is admissible if, for every prime \(p\), at least one residue class modulo \(p^2\) is missed by \(A\). There is an absolute \(C>0\) such that whenever \(A\subseteq[1,X]\) is admissible, \(m=|A|\) is sufficiently large, and \(X\ge\exp(C\sqrt m)\), there exists an integer \(n\in[X/2,X]\) for which all \(n+a\) with \(a\in A\) are squarefree. The conclusion holds uniformly in \(A\) and \(X\) under these hypotheses, which do not require that the elements of \(A\) themselves be squarefree.

More precisely, choose \(z=\sqrt{2m}\) and \(W=\prod_{p\le z}p^2\); for each small prime choose one class missed by \(A\), and let \(b\bmod W\) be the CRT class for \(n\) given by negating these missed classes. Write \(s_p=|\{a\bmod p^2:a\in A\}|\) and \(D_A=\prod_{p>z}(1-s_p/p^2)\). If \(T\) is the number of integers of class \(b\) in \([X/2,X]\), the number among them with all \(n+a\) squarefree is
\[
  T D_A(1+O(m^{-2})).
\]
This asymptotic is for the chosen CRT class, not for every class or for unrestricted shifts.

## Proof, including arbitrary offsets and interval starts

The chosen CRT class eliminates divisibility by every \(p^2\) with \(p\le z\), and \(W\le\exp(O(\sqrt m))\). For \(p>z\), write \(n=b+Wu\) with \(u\) in an interval of \(T=X/(2W)+O(1)\) consecutive integers. Since \(W\) is a unit mod \(p^2\), the bad condition is the union of exactly \(s_p\) classes of \(u\bmod p^2\). Offsets can coincide mod \(p^2\), so use \(s_p\le m\), not equality. With \(\rho_p=s_p/p^2\) we have \(\rho_p<1/2\), \(\lambda=\sum_{p>z}\rho_p=O(\sqrt m/\log m)\) by Chebyshev, and \(D_A\ge\exp(-2\lambda)\).

Let \(Y=m^3\), \(S=\{z<p\le Y\}\), and \(D_S=\prod_{p\in S}(1-\rho_p)\). Then \(D_A/D_S=1+O(m^{-2})\) since \(\sum_{p>Y}\rho_p=O(m^{-2})\). Take even \(R=2\lceil B\sqrt m/\log m\rceil\) for a sufficiently large absolute \(B\). The even and odd partial elementary symmetric sums \(U_R,L_{R-1}\) bracket \(D_S\) with gap at most \((e\lambda/R)^R=o(m^{-2}D_S)\), via two consecutive Bonferroni truncations. For \(J\subseteq S\), CRT gives exactly \(\prod_{p\in J}s_p\) classes for the intersection of bad conditions. Its count in any interval of \(T\) integers differs from \(T\prod_{p\in J}\rho_p\) by at most \(\prod_{p\in J}s_p\), regardless of the interval's start. Truncating at degree \(R\) thus incurs aggregate error at most
\[
 E=(1+m|S|)^R=\exp(O(\sqrt m)).
\]
The count avoiding \(S\) is between \(T L_{R-1}-E\) and \(T U_R+E\).

For each \(p>Y\) and each bad residue mod \(p^2\), apply the same even upper sieve restricted to that residue. Intersections with the primes of \(S\) still have \(\prod_{r\in J}s_r\) classes but their modulus acquires a factor \(p^2\); the bound is \(T U_R/p^2+E\). As \(n+a\le2X\), sum only over \(Y<p\le\sqrt{2X}\) and all \(s_p\) such classes. The main contribution is \(O(m^{-2}T D_S)\), and the error is at most \(\sqrt{2X}\,m E\). Relative to \(T D_S\) this is \(O(mE W D_S^{-1}/\sqrt X)=O(m^{-2})\) uniformly for \(X\ge\exp(C\sqrt m)\) with \(C\) large enough; also \(E/(T D_S)\) is at most this size. This proves the relative count. The proof conditions on individual bad residues before applying the union bound, without an independence assumption about survivors.

## Consequence for infinite sets

In [Wouter van Doorn and Terence Tao, *Growth rates of sequences governed by the squarefree properties of their translates*, Acta Arith. 224 (2026), 173–195](https://doi.org/10.4064/aa251207-28-5), property Q means that for infinitely many \(n\), all \(n+a\) with \(a\in A\) and \(a<n\) are squarefree. Their Theorem 4 assumes \(a_j\ge\exp(Cj/\log j)\) for infinitely many \(j\) in an admissible sequence \(A=\{a_1<a_2<\cdots\}\). The finite theorem above instead shows that \(a_j\ge\exp(C\sqrt j)\) for infinitely many \(j\) suffices. Put \(X=a_j\), \(m=j\), and apply it to the first \(j\) elements; the obtained \(n\in[a_j/2,a_j]\) has \(A\cap[1,n-1]\subseteq\{a_1,\dots,a_j\}\). Such \(n\) tend to infinity along the designated indices. Their Theorem 6 gives an admissible counterexample with \(a_j\ge\exp(c\sqrt{j/\log j})\) for all sufficiently large \(j\) and some absolute \(c>0\). The two growth conditions do not match; nor is the between-consecutive-elements conclusion in their Theorem 5 addressed by this argument. The conditional tail trick is shared with the [squarefree prefix recurrence result](squarefree-prefix-recurrence-erdos-675c.md). The use of CRT and a squarefree upper cutoff for possible divisibility is classical, and the formal strengthening is specifically over the published Theorem 4.

## Companion obstruction

The [deterministic obstruction](squarefree-property-q-growth-obstruction.md) supplies a squarefree admissible counterexample with \(a_j\ge\exp(c\sqrt j)\) for every sufficiently large \(j\). Combined with the sufficient condition here, this establishes the square-root exponent up to absolute constants. Neither note identifies the optimal constants, and these statements concern property Q rather than the initial-prefix recurrence in Erdős #675(c).
