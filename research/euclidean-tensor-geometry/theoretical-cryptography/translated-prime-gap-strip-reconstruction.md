# An unconditional translated prime-gap strip with exact integer reconstruction

Let $X$ tend to infinity through powers of two, and put
$$
h=\lfloor X^{2/3}\rfloor,\qquad H=\lfloor X^{1/4}\rfloor.
$$
Consider the ordinary integer products $N=pq$ of primes $X\le p<q<2X$ with
$$
h<q-p\le h+H.
$$
The number of distinct such products is asymptotic to $XH/(\log X)^2$. Moreover each has its two factors determined from $N$ by elementary integer operations in deterministic time polynomial in the bit length of $N$, without an input giving the band or the gap. The analytic assertion is a count for this prescribed strip, not an improvement to general integer factorization. The positive reconstruction uses an elementary translated difference-of-squares identity, not a new small-root method.

## Exact reconstruction from the product

In the stated family $X\le\sqrt N<2X$. The dyadic band $X$ is therefore determined by the leading binary position of $\lfloor\sqrt N\rfloor$, and $h$ is the integer cube root of $X^2$. Set $S=p+q$ and $d=q-p$. They satisfy
$$
S^2=4N+d^2,\qquad
0<S-\sqrt{4N+h^2}
=\frac{d^2-h^2}{S+\sqrt{4N+h^2}}
\le\frac{2hH+H^2}{4X}<1.
$$
The last strict bound follows from $2hH+H^2\le 2X^{11/12}+X^{1/2}\le3X$. Hence $S$ is the ceiling of $\sqrt{4N+h^2}$. The two integer roots of $t^2-St+N=0$ are the claimed pair. Integer roots, discrimination of perfect squares, and verification of the product take $O(L^3)$ elementary bit operations by schoolbook arithmetic and binary search, with $L=\lceil\log_2(N+1)\rceil$. This computation identifies a valid representation on the strip; on arbitrary inputs its candidate need not give a nontrivial decomposition. There is no assumed relationship among the digits of either factor.

## Counting the strip

Use Zaccagnini's unconditional [*Primes in almost all short intervals*, opening theorem, p. 225](https://doi.org/10.4064/aa-84-3-225-244), with his $\varepsilon(X)=0$ and interval length $H$. It applies because $X^{1/6}\le H\le X$ for all sufficiently large $X$, and gives
$$
J(X,H)=\int_X^{2X}
\left|\pi(t)-\pi(t-H)-\frac{H}{\log t}\right|^2dt
\ll \frac{XH^2(\log\log X)^2}{(\log X)^4}.
$$
Let $P$ be the set of primes in $[X,2X-h-H-1]$. The prime number theorem and the bound $h+H=o(X/\log X)$ give $|P|\sim X/\log X$. For $p\in P$ set
$$
t_p=p+h+H,\qquad a_p=\pi(t_p)-\pi(t_p-H).
$$
The disjoint unit intervals $[t_p,t_p+1)$ lie in $[X,2X]$. On each interval the difference $\pi(t)-\pi(t-H)$ equals $a_p$, since $t_p$ and $H$ are integers, and uniformly $H/\log t=H/\log X+O(H/\log^2 X)$. Integrating the squared difference on those unit intervals yields
$$
\sum_{p\in P}\left|a_p-\frac{H}{\log X}\right|^2
\ll J(X,H)+\frac{|P|H^2}{(\log X)^4}.
$$
Cauchy--Schwarz shows that the sum of the absolute errors is
$O(XH\log\log X/(\log X)^{5/2})=o(XH/\log^2 X)$. Therefore the number of pairs counted by these anchors is asymptotic to $XH/\log^2 X$. The remaining possible anchors are within $O(H)$ of $2X-h$, because $q<2X$ and $q>p+h$. They contribute at most $O(H^2)$ pairs even without primality, which is negligible. Distinct ordered pairs with $p<q$ give distinct products.

Here $q-p$ is of order $X^{2/3}$, much larger than $X^{1/2}$, but it is close to the specific translated center $h$ fixed by the band. The strip is sparse: its proportion among all products of distinct primes from the band is asymptotic to $2H/X$, which tends to zero. No new prime-distribution estimate or coverage of general balanced products is asserted.
