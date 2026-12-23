# A physical nine-shell tight frame and two-sided M51/Y24 inventory cuts

Zhang, Yongxian.

Scope: the no-Fano, rank-42 M51/Y24 chart; not all of rank 42. Use the grading and ordinary (non-signed) averaging conventions of ce47126e3faff8549212e1d9e3c0f48221acfa4a. Let b have charge a, cost k, physical centered vector x=b+(a/9)1 in the 44-dimensional negative eigenspace. Thus ||x||²=d=k-11a²/9. For each shell let N,G,Q be ordinary count, centered vector sum, and symmetric traceless moment sum xxᵀ−(d/44)I; for an anisotropic shell these are averaged over the eight signed nonzero grades. For native shells use full (not average of antipodes) positive-charge fields. G for a neutral shell is zero.

In ordering 022,028,123,125,230,232,333,335,444 set
w=(4,1,2,8,4,2,12,6,12), r=(0,0,1,1,2,2,0,0,1).
The companion check proves the two actual tensor identities ΣwQ=0 and ΣwrG=18V where V=G123. For the first moment, at every station the signed coordinate satisfies the native station-translate chart and companion harmonic equations of ce47126, and the weighted target is checked by exact rational row span. For the second tensor, the native degree-2 44-dimensional Fourier law holds on each traceless physical degree-two test; use its positive-charge doubling and average normalization just as in ce47126. In every 48-dimensional glued shift, substitute a test direction auxiliary H plus s times a physical v. In the zonal harmonic harmonic(d,ip,norm2,2h), ip has form aux+constant·s·<x,v>, norm2 has form aux2+constant·s²||v||². Polarize the s² coefficient in v and take its traceless part: terms from norm2 vanish, and the remaining coefficient for each aux scalar u is, up to a common positive constant, Σ_j binom(d−2j,2)c_j u^(d−2j−2) (aux2·2h)^j. Sum over the exact companion fiber and apply the published relation on h=1,2,3, for every shift, direction, and d used. The verifier checks the nine weights are in this exact homogeneous span; it does not pretend the traced parts vanish. Trace recovery then gives weighted covariance (ΣwNd/44) I. Source: same pinned rank42-one-fano-rich.tar.gz as ce47126; its trusted SHA256 is tested. Run python verify.py rank42-one-fano-rich.tar.gz (SymPy).

Remove the 99 native station fields D_i=(3I−A)e_i from 123 before applying Cauchy. Their centers are exactly 7Πe_i, where Π is the orthogonal projector onto the negative eigenspace: D=3I−A has eigenvalues −11,0,7 on the constant, positive, negative eigenspaces, respectively. Thus the 99 centers sum to 0 and their second moment is exactly 49I there. Let n' be the resulting masses. The nine ordinary shell masses from 7332534 and its ordinary phase update give exactly
Σw n' r² = 18(W+2t−15),
Σw sum_after_removal xxᵀ = 14(W+t) I.
These two linear identities are independently recomputed by the verifier. For any unit vector s, Cauchy-Schwarz over the disjoint positive weighted sets gives
(18⟨s,V⟩)² ≤ 18(W+2t−15)·14(W+t),
hence ||V||² ≤ (7/9)(W+2t−15)(W+t).

Recall F=W−99, R=2(F−261−3t)−E, S=G222, T the count of unordered overlap-8 pairs among 51 labeled cocliques. The established ordinary incidence and residual field estimates yield 3S·V≥7(34F−9R)>0 and ||S||²=14T−9044, T≤656+3t+E (see ce47126). We obtain the stronger T-dependent inequality 7(34F−9R)²≤(14T−9044)(W+t)(W+2t−15). Eliminating T gives the integer test
(16W+3114+54t+9E)² ≤ 2(E+3t+10)(W+t)(W+2t−15).
Use 0≤t≤4, W≡t (mod 2), E even, 0≤E≤min(W−99,2(W−360−3t)). Combining with published W ceilings, the five necessary ranges are [556,618], [557,617], [558,616], [559,615], [558,612]. No realization or sufficiency is claimed.

Independent replay: all 437 auxiliary rows, 143 station atoms (rank 129), 50 quadratic shell coordinates (rank 40), the trace/offset identities, and the exact five integer intervals reproduced. No floating point used.
