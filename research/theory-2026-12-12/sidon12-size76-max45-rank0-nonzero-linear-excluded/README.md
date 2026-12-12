# Size 76, maximum hyperplane width at most 45: exclude restricted rank zero with a nonzero linear restriction

Author: Zhang, Yongxian.

Let S be a 76-point Sidon set in \(\mathbb F_2^{12}\), with every affine hyperplane containing at most 45 points. Suppose its XOR \(g\ne0\). Define \(W(u)=\sum_{s\in S}(-1)^{u\cdot s}\), \(k(u)=(76-W(u))/2\), \(q(u)=\binom{k(u)}2\bmod2\), \(\sigma=(-1)^q\), and \(H=g^\perp\) in frequency space. We prove that \(q|_H\) cannot be a **nonzero linear form**. This excludes precisely restricted polar rank 0 with a nonzero restriction; the case \(q|_H=0\) and positive ranks are not excluded.

Let \(G=\mathbb F_2^{12}/\langle g\rangle\). Fix \(u_0\) with \(u_0\cdot g=1\), and for each real function h on physical points define two functions on G,
\[
h^+([y])=h(y)+h(y+g),\qquad
h^-([y])=(-1)^{u_0\cdot y}(h(y)-h(y+g)).
\]
The sign makes the second expression independent of representative. Their unnormalized Fourier transforms on G are respectively the original transforms at \(u\) and \(u+u_0\) for \(u\in H\). All Fourier inverses on G are normalized by \(1/2048\). In particular the inverse of a constant is that constant times \(\delta_0\); the inverse of a frequency delta at zero is the constant \(1/2048\).

Write \(f=1_S\), let \(\eta\) be the indicator of true unordered pair sums, \(\tau\) the count of unordered distinct triples with a specified sum, \(T\) the count of unordered distinct quadruples, and \(\epsilon=\eta(g)\). Physical convolution gives
\[
{\cal F}^{-1}(W^2)=76\delta_0+2\eta,\quad
{\cal F}^{-1}(W^3)=226 f+6\tau,\quad
{\cal F}^{-1}(W^4)=17176\delta_0+896\eta+24T.
\]
For example the repeated contributions to the fourth power are \(3\cdot76^2-2\cdot76\) at the origin and \(12(76-2)+8\) per true pair direction. Sidon gives \(T(0)=0\).

## Even identity

At any nonprincipal frequency \(u\in H\) the even k and bound \(|W|\le 14\) give \(W\in\{\pm4,\pm12\}\) for \(q=0\) and \(W\in\{0,\pm8\}\) for \(q=1\). Including the true principal value 76 gives
\[
W^4=(112+48\sigma)W^2-1152(1+\sigma)+32440320\delta_{u=0}.
\]
Let \(K_e\) be the normalized inverse of \(u\mapsto\sigma(u)\) on H. Inverting on G yields
\[
T^+=660-409\delta_0-28\eta^++104K_e+4K_e*\eta^+ .
\]
Thus at its origin,
\[
T(g)=251-28\epsilon+104K_e(0)+4(K_e*\eta^+)(0).
\]
The assumed nonzero linear form \(q|_H\) implies that \(K_e\) is positive unit mass at a *nonzero* class \(\ell\) of G. Since \(\eta^+\le2\), this yields \(T(g)\le259-28\epsilon\).

## Odd identity and contradiction

On the odd coset k is odd; \(q=(k-1)/2\bmod2\). Therefore \(\sigma W\equiv2\bmod8\); with true \(|W|\le14\) its only values are \(-14,-6,2,10\). For these four values the polynomial with those roots expands exactly as
\[
W^4+8\sigma W^3-136W^2-608\sigma W+1680=0 .
\]
There is no principal frequency on this coset. Denote by \(K_o\) the normalized inverse on G of \(u\mapsto \sigma(u+u_0)\). The three repeated-point Fourier formulas above invert the polynomial to
\[
T^-=-355\delta_0-26\eta^- - 2K_o*(25f+\tau)^- .
\]
In particular \(T^-(0)=-T(g)\) and \(\eta^-(0)=-\epsilon\), hence
\[
T(g)=355-26\epsilon+2(K_o*(25f+\tau)^-)(0).
\]
Indeed the constant numerator is \(136\cdot76-1680-17176=-8520=-355\cdot24\), and the signed linear coefficient after substituting the cubic is \(608-8\cdot226=-1200=-48\cdot25\).

For every y, \(0\le 25f(y)+\tau(y)\le25\). The triples at one target are disjoint: sharing two positions makes the third equal, and sharing exactly one gives four distinct points with zero sum. There are at most \(\lfloor76/3\rfloor=25\); on any actual y in S, there are none because a three-element subset of S cannot sum to an element of S. Hence the signed contrast has absolute value at most 25. The restriction \(u\mapsto q(u+u_0)\) on H has the same polar form as \(q|_H\); when the latter has rank zero it is affine-linear. Its inverse \(K_o\) is some signed unit mass. Its support need not equal the even support \(\ell\), and its sign need not be positive. In either case the odd formula yields \(T(g)\ge305-26\epsilon\). This is incompatible with \(T(g)\le259-28\epsilon\) for either \(\epsilon\in\{0,1\}\).

This proof uses neither a nine-width cap nor a previously settled higher cardinality case. It does not improve the general bound 76 by itself.

