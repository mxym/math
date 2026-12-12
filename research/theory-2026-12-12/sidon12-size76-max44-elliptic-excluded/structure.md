# Size 76 and maximum hyperplane width at most 44: required zero XOR and full polarization rank

Author: Zhang, Yongxian.

This is a necessary condition for a size-76 candidate, not an exclusion of size 76. It does not use the separate finite exhaustion proving the overall upper bound of 76. Let \(S\) be a 76-point binary Sidon set in \(\mathbb F_2^{12}\), every affine eleven-section at most 44. Write \(g=\oplus S\), \(W(u)=\sum_{x\in S}(-1)^{u\cdot x}\), \(k(u)=(76-W(u))/2\), and the quadratic \(q(u)=\binom{k(u)}2\bmod2\). Let \(\sigma=(-1)^q\). The nonprincipal \(|W|\) is at most 12, and \(k(u)\equiv u\cdot g\pmod2\).

For a point \(y\), let \(\eta(y)\) be the indicator of membership in the set of unordered distinct-pair sums, with \(\eta(0)=0\), and \(T(y)\) the number of unordered 4-sets of distinct points of sum \(y\). The exact inverse Walsh moments are
\[
 {\cal F}^{-1}W^2=76\delta_0+2\eta,\quad
 {\cal F}^{-1}W^4=17176\delta_0+896\eta+24T.
\]
The fourth repeated-point coefficients come from \(3\cdot76^2-2\cdot76=17176\) at 0 and \((12(76-2)+8)\eta=896\eta\) at nonzero targets. Sidon gives \(T(0)=0\).

On the even frequencies \(u\cdot g=0\), \(W\equiv4\pmod8\) when \(q=0\) and \(W\equiv0\pmod8\) otherwise. Thus the nonprincipal even palettes are \(\{\pm4,\pm12\}\) and \(\{0,\pm8\}\). Both give the exact identity
\[
 W^4=(112+48\sigma)W^2-1152(1+\sigma)
    +32{,}440{,}320\delta_{u=0}.
\]
The principal correction is \(76^4-160\cdot76^2+2304=32{,}440{,}320\).

## Nonzero XOR is impossible

Suppose \(g\ne0\), put \(H=g^\perp\), and let \(\epsilon=\eta(g)\in\{0,1\}\). On the odd coset \(u\cdot g=1\) we have \(W\equiv2\pmod4\), so \(|W|\le10\) (not 12). Their exact normalized second/fourth moments are \(76-2\epsilon\) and \(17176-896\epsilon-24T(g)\), by frequency orthogonality. From \(W^4\le100W^2\) we obtain
\[
 T(g)\ge399-29\epsilon.
\]

Let \(K\) be the normalized inverse transform of \(\sigma|_H\) on \(H^*\cong\mathbb F_2^{12}/\langle g\rangle\) and let \(\eta^\pi(y)=\sum_{z\bmod\langle g\rangle=y}\eta(z)\in\{0,1,2\}\). Applying the even identity at the quotient origin and noting the principal term is divided by \(|H|=2048\) gives
\[
 T(g)=251-28\epsilon+104K(0)+4(K*\eta^\pi)(0).
\]
Consequently \(104K(0)+4(K*\eta^\pi)(0)\ge148-\epsilon\ge147\). The polar rank \(r\) of the actual restricted quadratic \(q|_H\) is even and at most 10 because \(H\) has dimension 11. On its \(2^r\)-point Fourier support \(K\) has magnitude \(a=2^{-r/2}\). Its number of positive points is \(P=(2^r+2^{r/2})/2\) because \(\sum K=\sigma(0)=1\), even when the support is a noncentral affine coset. The preceding left side is at most \(a(104+8P)\). For \(r=0,2,4,6,8,10\) these maxima are \(112,64,46,49,74.5,135.25\); all are less than 147. Contradiction.

## Zero XOR forces full rank

Now \(g=0\), the even identity applies to all 4096 characters, and its full inverse gives
\[
 T=330-409\delta_0-28\eta+104K+4K*\eta.
\]
At zero, \(79=104K(0)+4(K*\eta)(0)\). For even \(2\le r\le10\), the same Gauss upper bound with \(\eta\le1\) gives \(a(104+4P)\le69.25<79\). At \(r=0\), \(K\) is a single positive unit mass: at zero the right side is 104 since \(\eta(0)=0\); at a nonzero point it is at most 4. Thus \(r=12\).

If \(s=64K(0)\in\{+1,-1\}\), the number of true pair sums on \(K>0\) is exactly \(2057-13s\), since the signed pair-sum total is \(1264-26s\) and there are 2850 unordered pairs. Neither this identity nor the reduction imposes an actual avoidable origin or assumes that the set extends to size 77.

