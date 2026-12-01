# Near-volume-size factorial decompositions under real power caps

Let \(B(n,\alpha)\) be the least number of integer factors at least \(2\) whose product is \(n!\), with each factor at most \(n^\alpha\). Repetitions are allowed. For every fixed \(A\ge1\), uniformly for real \(1\le\alpha\le A\),
$$
0\ \le\ B(n,\alpha)-\frac{\log(n!)}{\alpha\log n}
\ \ll_A\ \frac{n(\log\log n)^4}{(\log n)^2}.                    \tag{1}
$$
In particular,
$$
B(n,\alpha)=\frac n\alpha-\frac{n}{\alpha\log n}
 +O_A\!\left(\frac{n(\log\log n)^4}{(\log n)^2}\right).
$$

The original Erdős #392 was the case \(\alpha=2\) with an \(o(n/\log n)\) error; it was already solved. Tao's cap-\(n\) result and Cambie's grouping reduction are recorded in the [PNT+ blueprint, §11.2, Theorems 11.2.1 and 11.2.2](https://alexkontorovich.github.io/PrimeNumberTheoremAnd/blueprint.pdf) and in the [pinned Lean development](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/d82a35ecc798ada27f82a88b559f25b753f63a73/PrimeNumberTheoremAnd/IEANTN/Erdos392.lean). Grouping gives the same two terms for fixed positive integral \(\alpha\); it is not a proof for real \(\alpha\). The contribution here is the uniform result over real caps with an explicit error order by a different argument; no optimality for the error term is asserted. The fixed-count, lower-cap problem of Alexeev, Conway, Rosenfeld, Sutherland, Tao, Uhr and Ventullo [on Erdős #391](https://arxiv.org/abs/2503.20170) is a different extremal problem.

## 1. Logarithmic weights and elementary estimates

Write \(L=\log n\), \(C=\alpha L\), and \(w_p=\log p\). The instance consists of \(v_p(n!)\) copies of \(w_p\); a bin of load at most \(C\) represents an integer factor at most \(n^\alpha\). All bins together must contain each copy exactly once. For any such packing with \(m\) nonempty bins, its total unused capacity is \(W=mC-\log(n!)\). The lower bound in (1) follows, and we only need to construct a packing with \(W\ll_A n(\log L)^4/L\).

Use the classical root-exponential prime number theorem in the form
$$
\pi(x)=\operatorname{Li}(x)+E(x),\qquad
|E(x)|\ll xe^{-c\sqrt{\log x}}
$$
for some fixed \(c>0\) (for example, [Fiori, Kadiri and Swidinsky](https://arxiv.org/abs/2206.12557), with its front logarithmic factor absorbed by decreasing \(c\)). For real \(2\le u<v\), partial summation gives
$$
\sum_{e^u<p\le e^v}\frac1p
 = \log(v/u)+O((2+v-u)e^{-c\sqrt u}).                           \tag{2}
$$
Indeed the error is \(E(e^v)e^{-v}-E(e^u)e^{-u}+\int_u^v E(e^t)e^{-t}\,dt\). We also use
$$
\sum_{p\le y}\frac{\log p}{p}=\log y+O(1),\qquad
\sum_{p\le y}\frac{\log p}{p-1}\ll 1+\log y.                    \tag{3}
$$
For the first, integrate \((\log x)/x\) against \(d\pi(x)\); the PNT error contributes \(O(1)\). The second follows by adding an absolutely convergent sum. Finally, Legendre's formula yields
$$
\frac np-1\le v_p(n!)\le\frac n{p-1},\qquad
\left|v_p(n!)-\frac np\right|\le 1+\frac{n}{p(p-1)}.             \tag{4}
$$

## 2. The endpoints, and a grid for the central weights

Put \(C'=C-1/L\). Choose \(J=\lceil\log_2(C'L^3)\rceil\) and \(h=C'/2^J\), so \((2L^3)^{-1}<h\le L^{-3}\). The cells are \(I_j=(jh,(j+1)h]\), \(0\le j<2^J\). Snap the lower cutoff \(D(\log L)^2\) upwards and the upper cutoff \(L-30\log L\) downwards to grid points, calling the snapped values \(T,U\), respectively. Take the fixed \(D\) so large that \(e^{-c\sqrt{T}}\ll L^{-30}\). Then \(T<U<C'\) for all sufficiently large \(n\) uniformly over the caps. Put aside all copies of \(w_2=\log 2\) as a reserve; their total mass is at least \((n/2-1)\log2\) by the first term of Legendre's formula and at most \(n\log2\).

First allocate each copy of a prime weight \(w_p>U\) to its own bin. By (2) and (4) the number \(Q\) of these bins is \(O(n\log L/L)\). More explicitly, for the primes \(p>e^U\), \(v_p(n!)\le n/(p-1)\le 2n/p\), and the right-hand side of (2) with endpoints \(U,L\) is \(O(\log L/L)\). Each such weight is at most \(L\le C\). Fill these bins, in any order, using only odd-prime copies of size at most \(T\), taking successive copies until the next one would exceed \(C\), then saving that copy for the next bin. The small odd-prime supply is at least
$$
n(T-O(1))-\sum_{p\le e^T}\log p \ \ge\ nT/2
$$
for large \(n\), by (3), (4), and \(e^T=n^{o(1)}\). Total demand is at most \(CQ=O_A(n\log L)=o(nT)\), so the process never exhausts the supply, and each such bin is left with less than \(T\) unused. The cost in unused capacity is \(O_A(nT\log L/L)\), with all copies of \(\log 2\) still available.

Consider the model density
$$
f_0(t)=\frac nt\,{\bf1}_{0<t\le U}.
$$
For a cell above \(T\) let \(a_j\) be the number of actual remaining copies therein (excluding the already packed \(w_p>U\)), and \(F_j=\int_{I_j} f_0(t)\,dt\). Then
$$
\mathcal E=\sum_{j:\,jh\ge T}|a_j-F_j|\ll_A nL^{-20}.           \tag{5}
$$
Indeed, all cells above \(U\) have zero count and zero integral. On cells contained in \((T,U]\), use (2), adding the errors over \(2^J\ll_A L^4\) cells, and use (4) with aggregate error bounded by
$$
e^U+n\sum_{m>e^T}\frac1{m(m-1)}
 \ll n(L^{-30}+e^{-T}).
$$
The endpoint convention includes a prime exactly at \(U\) in this comparison, and excludes one exactly at \(T\). Importantly, this is a bound on the sum of absolute cell errors, not merely on the total number of copies.

## 3. Reflecting a decreasing density

Fix a large absolute \(H\) as specified below and put \(s=HT^2\). Take \(K\) maximal with \(C_K=C'/2^K\ge s\), and write \(C_i=C'/2^i\). Thus \(s\le C_K<2s\), \(K=O_A(\log L)\), and the cutoffs \(C_i,C_i/2\) for \(0\le i<K\) lie at grid points. At stage \(i\), reflect each model weight \(t\in(C_i/2,C_i)\) to a partner \(C_i-t\). The remaining density on the lower half is
$$
f_{i+1}(t)=f_i(t)-f_i(C_i-t),\qquad 0<t<C_i/2,
$$
extended by zero above \(C_i/2\). This is nonnegative and nonincreasing: \(f_i(t)\) is nonincreasing in \(t\), whereas \(f_i(C_i-t)\) is nondecreasing. In particular \(0\le f_i(t)\le f_0(t)\le n/t\). The first moment of \(f_0\) is \(nU\), though its unweighted mass at the origin is infinite. No reflected upper cell meets the origin; every pair count below is finite.

For each upper cell \(I_j\) at stage \(i\), its reflected lower cell has index \(2^{J-i}-1-j\), with endpoints reflected up to null sets. There are \(\lambda_{ij}=\int_{I_j} f_i(t)\,dt\) model pairs of that type. Keep
$$
2^i\big\lfloor\lambda_{ij}/2^i\big\rfloor
$$
pairs and group them in bins of \(2^i\) pairs, with a slot for each member of each pair. The cost of rounding down, in slot count aggregated over all stages, is
$$
\mathcal R\le
2\sum_{i=0}^{K-1}2^{J-i-1}2^i=K2^J\ll_A L^4\log L.            \tag{6}
$$
Midpoints of any pair of reflected cells sum to \(C_i\), so the sum of slot midpoints in each bin is exactly \(2^i C_i=C'\). Any assignment of actual items inside their respective cells increases that load by at most \(2^ih\); even with all slots filled the result is less than \(C\), since \(2^Kh\ll_A L^{-2}/s<1/L\). Model pairs remove first moment \(C_i\lambda_{ij}\); since the groups retain at most these pairs, the number of constructed bins is at most \(nU/C'\ll_A n\). These statements are valid even if the first cell's unpaired residual has infinite mass: only the finite paired portions of cells enter the slot arrays.

Let \(m_j\) be a cell's integer slot count. For every cell above \(T\), \(m_j\le F_j\); assign \(\min(a_j,m_j)\) copies arbitrarily to slots of that cell. Leave every slot at or below \(T\) unfilled for now. There is no reuse across stages, since the assignment is made once to the aggregate array. Above \(T\) at most \(\mathcal E\) integer slots go unfilled. For cells above \(C_K\), the unrounded model consumes their full density (the residual is supported in \((0,C_K]\)). Consequently the actual number left unused above \(C_K\) is at most \(\mathcal E+\mathcal R\): sum \(a_j-\min(a_j,m_j)\le |a_j-F_j|+(F_j-m_j)\) there. We pack these extra items singly, incurring unused capacity at most \(C(\mathcal E+\mathcal R)=O_A(nL^{-19})\).

The general matching idea is classical: compare the symmetric-layer proofs of perfect packability for decreasing distributions associated with [Karmarkar](https://doi.org/10.1109/SFCS.1982.37), Loulou (Operations Research Letters 3 (1984), 129–135), and partially with [Knödel](https://doi.org/10.1007/3-540-10856-4_104), as described in [Coffman, Garey and Johnson's survey, §2.3.4.1](https://www.cs.columbia.edu/~coffman/webpapers/BPchapter.pdf#page=42). Here we gave the reflection directly, because the arithmetic approximation has a lower cutoff, a nonintegrable model count at zero, and a finite, deterministic multiset.

## 4. Fill the exceptional holes, then the small remainder

An upper cell at stage \(i<K\) lies above \(C_i/2\ge C_K>T\). Thus the only intentionally missing slots are lower ones. Their reflected partners lie in \([C_i-T,C_i]\), on which the model count is at most \(2nT/C_i\). Their total missing midpoint mass over all stages is no greater than
$$
\sum_{i<K}2nT^2/C_i\ \le\ 2nT^2/s=2n/H.
$$
The number of affected bins due to those slots is at most
$$
\sum_{i<K}\frac{2nT}{C_i\,2^i}=\frac{2nTK}{C'}.
$$
The count divides by \(2^i\) because a retained bin is homogeneous in the pair of cells. At most \(\mathcal E\) more bins have an unfilled slot above \(T\). Outside the affected bins the unused capacity per bin is at most \(1/L+2^Kh\); summing this background and all missing midpoint masses bounds the unused capacity across all reflection bins before the next filling by
$$
O_A(n/L)+2n/H+C\mathcal E .                                     \tag{7}
$$
This estimate follows also directly by subtracting the assigned loads from the exact sum \(C'\) of all model slot midpoints in each bin, allowing a displacement of at most \(2^ih\) for the occupied slots. In every affected bin, insert as many unused \(\log2\) copies as will fit, leaving unused capacity less than \(\log2\). Choose \(H\) so \(2/H<(\log 2)/12\). By (7), this filling uses less than half of the available \(\log2\) mass for all large \(n\). The reflection bins now contribute unused capacity
$$
O_A(n/L+nTK/C'+\mathcal E)=O_A(nT\log L/L).
$$

It remains to pack unassigned odd-prime copies with weights at most \(C_K<2s\), and the unused \(\log2\) copies. By (3) and (4) these odd-prime copies have total mass \(O(ns)\). Pack them successively: start a new bin when the next copy would not fit. Every completed bin except the final one has unused capacity less than \(2s\), so there are \(O_A(1+ns/L)\) bins. Fill each with \(\log2\) copies until the remaining gap is less than \(\log2\). The total additional \(\log2\) mass needed is at most
$$
O_A(ns^2/L+C)=o_A(n),
$$
including allowance for the single last bin, since \(s=O((\log L)^4)\). Thus that reserve is not exhausted by this step. Finally group the remaining \(\log2\) copies in bins of \(\lfloor C/\log2\rfloor\), except for at most one shorter bin. They use \(O_A(n/L+1)\) bins and leave unused capacity \(O_A(n/L+C)\).

Every copy is now used exactly once and each bin has valid load. Remove any empty bins, which only decreases the total unused capacity. Summing the displayed costs gives
$$
W\ll_A nT\log L/L+ns/L+nL^{-19}+C
 \ll_A n(\log L)^4/L.
$$
This proves (1), and Stirling's formula gives its two-term version. The restriction \(\alpha\ge1\) is essential as a fixed-cap range: for fixed \(\alpha<1\), a prime in \((n/2,n]\) exceeds \(n^\alpha\) for all sufficiently large \(n\), precluding any such product representation.

## Verification scope

The inequalities and limit statements above have a written proof using the quoted classical PNT error. A separate finite check of 1,125 synthetic cell decompositions tested reflection conservation, residue monotonicity, integer group rounding, and midpoint-load identities; it neither tests the PNT estimate nor substitutes for the proof. This note has not been independently externally refereed or formalized.
