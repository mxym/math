# Constant-gap marked walk moments on exactly cospectral expanding graphs

This note tests a deterministic-simulation route different from rearranging quantum state representations. The complete input is a polynomial-size classical neighbor generator for a simple constant-degree graph, plus a marked pair. A natural idea is that rapid mixing and an explicit known global spectrum might let one compute a marked walk contrast without expanding the graph. We show that even their combination leaves a full PromiseBQP-complete marked statistic. The graphs for source circuits of the same size are **exactly cospectral**, and their even-sector transition matrix is **identical**, not merely spectrally close.

The signed clock and two-sheet lift are based on Janzing and Wocjan's [matrix moment](https://theoryofcomputing.org/articles/v003a004/) and [classical random walk](https://arxiv.org/abs/quant-ph/0610235) reductions. We add a programmable magnitude-fixed clock, a simple constant-degree expansion preserving the entire odd sector, and an exact constant-gap Chebyshev formulation. The expander input uses [Gabber--Galil](https://doi.org/10.1016/0022-0000(81)90040-4). The claim is about succinctly represented graphs; enumerating their exponentially many vertices is not polynomial input time.

## 1. The precise complete target

For a degree-24 graph \(G\) let \(B_G\) be its adjacency, and let \(q_+,q_-\) be known distinct vertices exchanged by a sheet involution. Set \(u=(|q_+\rangle-|q_-\rangle)/\sqrt2\). Given a positive index \(M\) polynomial in the input size and the promise that the spectral measure of \(u\) under \(B_G\) is supported in \([-2\sqrt2,2\sqrt2]\), define
\[
      Q(G,u,M)=\langle u|T_M(B_G/(2\sqrt2))|u\rangle ,
\]
where \(T_M(\cos\theta)=\cos(M\theta)\). Compare it with zero, promised \(|Q|\ge1/(3\sqrt2)\). This is a signed linear combination of walk contrasts, not a usual single transition probability. Since the involution exchanges the marks,
\(\langle u|B_G^m|u\rangle=(B_G^m)_{q_+q_+}-(B_G^m)_{q_+q_-}\).

Quantum membership holds on the whole indicated spectral promise. Estimate an eigenvalue of \(B_G/24\) on \(u\) to inverse-polynomial error using sparse Hamiltonian spectral estimation, and evaluate \(T_M\) after scaling and clipping the argument to \([-1,1]\). Neighbor lists are computable by the given explicit classical circuits and can be coherently implemented at polynomial cost. Equivalently use the standard edge-walk isometry \(|v\rangle\mapsto 24^{-1/2}\sum_{w\sim v}|v,w\rangle\), whose compression of edge reversal is \(B_G/24\); reflections about the image can be implemented by uncomputing the small neighbor superposition. The walk phase on the corresponding two-dimensional eigenplanes has cosine \(\lambda(B_G/24)\). The normalized filter is bounded by one on the promised support, and after clipping it is globally \(O(M^2)\)-Lipschitz, by the Chebyshev derivative bound. Polynomial repetitions suffice for constant additive accuracy. We give a deterministic many-one physical gap reduction below. Thus deterministic bit-polynomial evaluation at fixed additive error smaller than the promised gap (or the sign decision) on the constructed class implies \(\mathrm{PromiseBQP}\subseteq\mathrm{PromiseP}\), hence \(\mathrm P=\mathrm{BQP}\) on total languages.

## 2. A clock with a fixed absolute adjacency for every source of the same size

Take a real source circuit \(C\) on zero input over \(X,H,\mathrm{CNOT},\mathrm{Toffoli}\) with designated flag \(f\), and ordinary acceptance probability \(p\in[0,1/3]\cup[2/3,1]\). Real universality of the alphabet is standard [Hadamard--Toffoli universality](https://arxiv.org/abs/quant-ph/0301040). A fixed schedule of single-wire \(H\)'s, interleaved with programmable diagonal signs, suffices to implement every such \(C\) of the same width and length. The gate *locations of the Hadamards* do not encode \(C\).

* Optional \(X,\mathrm{CNOT},\mathrm{Toffoli}\) are \(H_t D H_t\) on the intended target \(t\), with \(D=I\) in the inactive case and \(D=Z_t,\mathrm{CZ},\mathrm{CCZ}\) as appropriate when active.
* For an optional \(H\) on a logical line, include one common dummy line. Put \(F=H\otimes H\) on the logical and dummy lines, and \(D=\mathrm{CZ}\) between them. The fixed layout \(D F D F D\) is \(\mathrm{SWAP}\,F\) with all three phases active and is \(I\) with them all switched off. Indeed \(FDF\) has entry \(2^{-1}(-1)^{(x+x')(y+y')}\), and the outer \(D\)'s leave \(2^{-1}(-1)^{xy'+x'y}\). Append three optional CNOTs implementing the corrective SWAP in the active case. This realizes \(H\) on the logical line and \(H\) on the separate dummy, or realizes identity on both. Each \(F\) is two individual prescribed \(H\)'s on distinct wires.

At each source slot enumerate all possible active gate types and wire locations, and activate only the matching gadget using its diagonal phases; inactive ones are exact identities. Include an inactive slot convention for padding. This costs only a polynomial (there are \(O(n^3)\) candidate locations and all gadgets have constant length). The resulting word \(\bar C\) implements \(C\) tensored with a known dummy unitary independent of the data, even though the count of active logical Hadamards varies. Use the reflected word \(\bar C^\top (Z_f\otimes I)\bar C\), and append one more fixed Hadamard on a *different* fresh dummy line \(a\). The holonomy over the whole resulting word is
\[
       U=(C^\top Z_f C)\otimes I_{\rm dummy}\otimes H_a .
\]
This is a real symmetric involution with equally many \(+1,-1\) eigenvalues, independent of \(C\). Its all-zero diagonal entry is \((1-2p)/\sqrt2\).

Collect neighboring diagonal signs between consecutive prescribed \(H\)'s into any adjacent step. The resulting word has an odd length \(M\) (twice the forward number plus one), and each step \(G_t\) is one fixed single-wire \(H\) with diagonal signs. Pad source slots if needed so \(M\ge5\). Each \(G_t\) and its transpose has exactly two nonzero entries of magnitude \(1/\sqrt2\) per row. The positions depend only on the forced wire schedule, not on the source phases. Each sign is computed efficiently from the gate tape, its clock address, and a basis label.

Let \(W\) be the orthogonal clock shift on \(M\) clock positions and all data bits, applying \(G_t\) at clock edge \(t\) and wrapping. Let \(A=\sqrt2(W+W^\top)\). This is a symmetric signed zero-diagonal matrix with four nonzero entries \(\pm1\) in each row: forward and backward clock values are distinct, and each local edge has two data options. Its absolute adjacency \(|A|\) is fixed within a size class. On this active clock region its norm is at most \(2\sqrt2\).

The spectrum of \(A\) is fixed too. Conjugate by the block-diagonal accumulated real basis changes at each clock position, gauging all edges but the last to identity; the wrap is \(U\). For each \(U\) eigenvector the gauged shift is an \(M\)-cycle with the corresponding phase \(\pm1\) on its last edge. Thus \(W\)'s spectrum comprises the \(M\)-th roots of the two fixed holonomy eigenvalues with fixed multiplicities, and \(A\)'s follows via \(\lambda\mapsto\sqrt2(\lambda+\bar\lambda)\). Its **spectral weights on the marked clock-start zero-data basis vector \(j\)** need not be fixed. In fact the measure there is a mixture of two explicitly known lists: put uniform mass on the \(M\) values \(2\sqrt2\cos(2\pi l/M)\) for the positive wrap and on the \(M\) values \(2\sqrt2\cos((2l+1)\pi/M)\) for the negative wrap, counting repetitions. In a clock-cycle eigenvector the clock-start amplitude squared is \(1/M\). The two mixture weights are the data-start squared projections onto \(U\)'s positive and negative spaces, with difference \(\langle 0|U|0\rangle\). Thus even at the marked pair the task does not require searching for unknown eigenvalues; the hard datum is a single weight.

## 3. Convert to a simple graph with a uniform mixing gap

Pad the signed clock base to \(L^2\) vertices for a power of two \(L\), choosing this square between two and eight times its original size. On the surplus vertices put an independent unsigned 4-regular circulant with offsets \(\pm1,\pm2\); there are at least five surplus labels. The active clock subspace and \(j\)'s spectral measure are unchanged. Keep the names \(A\) for the padded signed matrix and \(A_0=|A|\) for its unsigned version. The latter is known independent of \(C\); both have norm at most four.

Use a base coordinate \(v\in\mathbb Z_L^2\) and a layer \(a\in\mathbb Z_{11}\). The following 10-regular simple layer expander \(E\) avoids loops and multiplicities of the square-board Gabber--Galil generators. Let \(s_1,\ldots,s_4\) be the four permutations
\[
 (x,y)\mapsto(x+2y,y),\quad(x+2y+1,y),\quad
 (x,y+2x),\quad(x,y+2x+1).
\]
Use undirected layer edges \((v,a)\leftrightarrow (s_i(v),a+i)\) for \(1\le i\le4\), and \((v,a)\leftrightarrow(v,a+5)\). These give ten distinct nonzero incident layer offsets even when a base generator fixes \(v\). On layer-constant vectors the adjacency is the degree-eight board generator sum plus \(2I\), with nonconstant top eigenvalue at most \(5\sqrt2+2\). The subspace of vectors with zero average within layers over every \(v\) is invariant as well; on it the eight generator part has norm at most eight and the fiber cycle has top eigenvalue \(2\cos(2\pi/11)\). Thus
\[
       \lambda_2(E)\le10-g,\qquad
       g=\min(8-5\sqrt2,\ 2-2\cos(2\pi/11))>0.
\]
Here \(E\) also denotes its real adjacency. All its neighbors use ordinary arithmetic on succinct labels.

Now add a sheet sign \(\sigma\in\{+,-\}\). Within each layer \(a\), lift the signed \(A\) in the usual way: along edge \((v,w)\) multiply the sign by \(A_{vw}\). For each edge of \(E\), connect both signs of its first endpoint to both signs of its second endpoint. The new edges always change layer; none duplicates a signed-lift edge. The resulting \(G\) is simple and 24-regular, with a known sheet switch automorphism. In the symmetric and antisymmetric sheet bases its adjacency splits as
\[
 \begin{array}{ll}
  \text{even:}&A_0\otimes I_{11}+2E,\\
  \text{odd:}&A\otimes I_{11}.
 \end{array}
\]
The paired expansion block has two-by-two all-ones matrix, so it vanishes **exactly** on every odd vector, not just perturbatively. On even vectors orthogonal to the global uniform one the top eigenvalue is at most \(4+2(10-g)=24-2g\); the odd top is at most four. Therefore the lazy simple random walk \((I+B_G/24)/2\) has constant spectral gap at least \(g/24\), and total-variation mixing time \(O(\log |V(G)|+\log(1/\eta))\) to accuracy \(\eta\). The entire graph family for equal source sizes has the same adjacency eigenvalues, including multiplicities: the even matrix is identical and the odd spectra are fixed by the holonomy. All stationary data and all adjacency trace moments are identical within that class.

The graph neighbor circuit uses the signed clock options, arithmetic for labels and padding, and the fixed layer shift maps. Its size and the label width are polynomial in source width and length. No exponentially large graph or oracle truth table is supplied.

## 4. Recover the source's full physical gap

Mark the two sheets of \((j,0)\), with the chosen clock-start zero-data address and layer zero. The odd vector \(u\) is exactly the basis start on the unchanged signed sector, so it has the required spectral support. The Chebyshev identity for any orthogonal \(W\),
\[
           T_M((W+W^{-1})/2)=(W^M+W^{-M})/2 ,
\]
follows from the three-term recurrence. At the marked start the \(M\)-fold winding is precisely \(U\), with the backward winding \(U^\top=U\). Thus
\[
          Q(G,u,M)=\frac{1-2p}{\sqrt2}.
\]
This is exact on both sides of the full promised gap; no condition on uncomputed intermediate amplitudes, and no conditioning on a rare graph event, is imposed in this equality. Take the negative sign to indicate source acceptance.

Even a single (longer) ordinary unweighted walk-count difference suffices with inverse-polynomial **signed-sector** normalization, as in the Janzing--Wocjan problem. Set \(m=16M^2+1\), which is odd. Expand \(((W+W^{-1})/2)^m\) binomially. A diagonal clock contribution requires the exponent \(S_m\) (sum of \(m\) fair signs) to be a multiple of \(M\). Since both \(m,M\) are odd, the corresponding winding is odd, so its data action is \(U\). Consequently
\[
 \frac{(B_G^m)_{q_+q_+}-(B_G^m)_{q_+q_-}}{(2\sqrt2)^m}
   =\Pr[S_m=0\bmod M]\,\frac{1-2p}{\sqrt2}.
\]
The factor is positive and at least \(1/(32M)\). For instance Chebyshev's variance inequality puts at least \(3/4\) mass on \(|S_m|\le2\sqrt m\), with at most \(3\sqrt m\) lattice points. The central point \(S_m=1\) is maximal, so its mass is at least \(1/(4\sqrt m)\). The binomial ratio at \(S_m=M\) is \(\prod_{j=1}^{(M-1)/2}((m+1)/2-j)/((m+1)/2+j)\), at least \(1-M^2/m>15/16\). This one point already gives the claimed bound. Estimating this normalized signed contrast by quantum spectral estimation also has polynomial cost, using the clipped power filter with Lipschitz constant \(O(m)\). This second formulation preserves sign with an inverse-polynomial gap; the Chebyshev formulation preserves a strictly constant one.

For clarity, the **ordinary Markov** probability contrast instead divides by \(24^m\), not by \((2\sqrt2)^m\). It can be exponentially small even though the underlying quantum decision gap is constant. In fact for two different programs in the same size class, the ordinary endpoint laws from \(q_+\) after \(m\) nonlazy steps differ in total variation by at most \(6^{-m}\): use the same unsigned base/layer walk, and on the first paired expansion step refresh the outgoing sheet uniformly. Subsequently it can be coupled at the endpoint because a fixed sequence of signed permutations sends a uniform incoming sheet to a uniform outgoing sheet, and neither skeleton nor expansion labels depend on the phases. A path with no expansion step has probability \((4/24)^m\). The assertion is about **endpoint samples at the marked length**, not about full observed paths, local access, or deterministic white-box algorithms. Those see other information.

## 5. Scope and the remaining white-box problem

The completeness survives fixed expanders, exact global cospectrality, a fixed magnitude-only clock description and a fixed even-sector transition matrix. Even an algorithm given the full eigenvalue list for free (but no marked eigenvectors or eigenmeasure) still needs program-dependent information; the opposite decisions already occur at the same sizes. This rules out deriving the marked statistic from those global invariants alone, not from the full neighbor program. The remaining route to \(\mathrm P=\mathrm{BQP}\) in this model would be a deterministic efficient way to recover the relevant **marked spectral weights** from that explicit program. No such method or separation is claimed.
