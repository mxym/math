# BQP decision gaps can be invisible in linearly many exact Clifford jets

Start with the [fixed-alphabet row-two Ising amplitude](FactorSingleRowIsing.md). In an \(N\)-by-\(N\) square, horizontal disagreement weights are \(0,i\), vertical disagreement weights are \(1,i\), and the single field \(h\) is imposed on **every** spin-one of row 2. Write \(A(h)=Z(h)/2^{N+a/2}\), with \(a\) the number of active horizontal bonds. This is a polynomial of degree at most \(N\) in the **same** variable at all field entries. Set \(h_\star=e^{-i\pi/4}\).

**Theorem.** From a standard Clifford+\(T\) decision circuit with acceptance probability \(p\) one can construct, in deterministic polynomial bit time, such a square with \(N=512k\) for an even \(k\), for which
\[
 A(h_\star)=2p-1,\qquad (h^4-1)^k\mid A(h).
\]
The integer \(k\) can be any sufficiently large even integer compared to the size of the bare transfer word produced by the earlier compiler. Thus the first \(N/512\) Taylor coefficients at **each** of the four exactly simulable Clifford field values vanish, regardless of the source decision. On all four *complex* disks \(|h-\xi|\le1/4096\), \(\xi^4=1\), one has
\[
                              |A(h)|\le \exp(-N/1536).
\]
There are equal-width instances taking the values \(+1\) and \(-1\) at \(h_\star\), with identical indicated jets. These are barriers to using the easy-point jets alone, or easy-neighborhood values from an inverse-polynomial-additive-accuracy oracle alone. They are not a separation of complexity classes, a barrier to an algorithm that exploits the underlying instance, or a bit lower bound on an oracle that supplies exponentially fine values.

## 1. Transfers and a homogeneous field marker

Use the transfer identity in the [earlier row-two note](FactorSingleRowIsing.md), obtained by summing each column spin assignment against its horizontal and vertical factors. In the all-Hadamard basis, the input and return test are vacuum \(|0\rangle\). The horizontal primitive on wire \(j\) becomes \(R_j=\exp(i\pi Z_j/4)\), and the vertical primitive on \(j,j+1\) becomes \(E_j=e^{i\pi/4}\exp(-i\pi X_jX_{j+1}/4)\), with the phases as displayed. The field on wire 2 is
\[
                      D_h=I+(h-1)(I-X_2)/2.
\]
Only these gates and idle columns are used. For now call a layer consisting only of horizontal gates, or only of vertical gates, a *bare* layer. Actual physical execution of a bare layer \(G\) uses its chosen bonds in one column followed by seven idle columns. It is exactly \(D_h^8G\), not \(G\) away from \(h^8=1\). A pure \(D_h^s\) uses \(s\) idle columns. The initial column and its seven immediately following idle columns contribute \(D_h^8\).

On \(m\) active wires, use the Majoranas
\[
 c_{2j-1}=Z_1\cdots Z_{j-1}X_j,\qquad
 c_{2j}=Z_1\cdots Z_{j-1}Y_j .
\]
In particular \(X_2=-i c_1c_2c_3\). Define \(G_A=\prod_{j=1}^{m}R_j\), \(G_B=\prod_{j=1}^{m-1}E_j\), and \(T=G_B G_A\). Each product is a single bare layer; the \(E_j\) commute despite sharing physical wires. The Majorana adjoint action of \(G_A\) exchanges \((1,2),(3,4),\ldots\) up to signs, while \(G_B\) exchanges \((2,3),(4,5),\ldots\). This follows from \(i c_{2j-1}c_{2j}=-Z_j\) and \(i c_{2j}c_{2j+1}=-X_jX_{j+1}\). Hence the *unsigned* forward action of \(T\) is the cycle
\[
              (1,3,5,\ldots,2m-1,\,2m,2m-2,\ldots,2).
\]
A forward step uses two layers; a reverse step uses first three copies of \(G_B\), then seven copies of \(G_A\), since these are the actual inverse powers, not just inverse adjoint actions.

Reserve wires \(1,\ldots,q\) for the source (take \(q\ge2\)), and wire \(q+1\) as a phase dummy. Put \(j_0=\lceil(q+2)/3\rceil\), \(t_{\max}=3(j_0+k-1)\), and \(m=t_{\max}+2\). Run the reverse clock through \(t_{\max}\) steps. After step \(t=3j\), for \(j_0\le j<j_0+k\), place four idle columns, i.e. \(D_h^4\). Reset the clock by \(t_{\max}\) forward steps. At \(h_\star\) the inserted \(D_{h_\star}^4=X_2\) and the overhead \(D_{h_\star}^8=I\). In the interaction frame each selected gate is
\[
                              Q_j=T^{3j}X_2 T^{-3j}.
\]
The triple of indices \((2,1,3)\) is consecutive in the unsigned cycle. At step \(t=3j\) it has moved to \((2t-1,2t+1,2t+3)\). Thus \(Q_j\) is a signed cubic Majorana with a computational flip on each of the three distinct wires \(t,t+1,t+2\). These disjoint triples lie strictly after the dummy and source. The net operator at \(h_\star\) is the Pauli \(P=Q_{j_0+k-1}\cdots Q_{j_0}\), flipping exactly \(3k\) reserved outer wires. At every \(\xi^4=1\), all \(D_\xi^4,D_\xi^8\) in this marker clock are identity, so the clock's actual unitary is identity.

Now append a bare Clifford correction realizing \(P^{-1}\) on the dummy-vacuum sector, still executing each bare layer as \(D_h^8G\). To give the correction explicitly, denote by \(x,z\) the binary computational flip and sign strings of \(P^{-1}\). The vector \(x\) has even weight because \(k\) is even. It equals the path incidence boundary of the unique edge selection whose \(j\)-th entry is \(\sum_{\ell\le j}x_\ell\bmod2\). Two parallel vertical layers on these edges implement exactly the product \(X^x\) because \(E_j^2=X_jX_{j+1}\). Two parallel horizontal layers on the \(z\) coordinates implement \(Z^z\) times a known power of \(i\), since \(R_j^2=iZ_j\). Take the horizontal layers first to obtain \(X^xZ^z\) in this convention. At most seven bare \(R_{q+1}\) repetitions supply the compensating phase on dummy vacuum. No chosen \(Q_j\) flips that dummy, although its Jordan–Wigner string may contain \(Z_{q+1}\). At \(h_\star\), the corrected marker has exact identity action on the initialized input. At \(\xi^4=1\) the unperturbed corrected marker flips exactly the outer \(3k\) wires, up to phases; the sign or phase of that unperturbed amplitude does not enter the zero argument.

## 2. Why the compulsory padding does not fill in the low jets

We prove divisibility with the actual fields in **all** columns. In the marker and correction the only field powers are \(D_h^4,D_h^8\). Put \(y=h^4-1\). They are exactly \(I+y(I-X_2)/2\) and \(I+(2y+y^2)(I-X_2)/2\). Move the bare Clifford layers to the left while preserving order. In every resulting field factor the \(X_2\) axis is conjugated by a prefix of the bare Clifford layers. Every such layer, including the bare correction layers and the dummy pulses, acts by a signed permutation on the Majoranas. The transformed axis is therefore still a signed cubic Majorana, affecting at most three computational flip coordinates. This argument also covers the first \(D_h^8\): its preceding bare product is identity.

An order-\(d\) coefficient in \(y\) uses nonidentity terms from at most \(d\) field factors; within each one, choose either its identity term or its cubic Pauli term. It can only create a computational word of weight at most \(3d\) from vacuum. The unperturbed product on the left is the correction, since the bare clocks exactly undo. Consequently for \(d<k\), after that correction the coefficient has **zero projection** onto joint vacuum of the \(3k\) marked outer wires. This is a vector statement before the final data acceptance test, not a numerical cancellation. Any subsequent circuit acting only on rows \(1,\ldots,q\), with arbitrary polynomial dependence on \(h\), cannot change it. Each of the four roots of \(h^4-1\) is simple; exact simultaneous Taylor vanishing follows.

## 3. Constant decision gap, width, and quantitative interpolation boundary

Append the earlier [universal return word](FactorSingleRowIsing.md) at \(h_\star\) on the first \(q\) wires only. In brief, arbitrary cubic Majorana rotations from the single field site, the two signed-permutation layers, and a vacuum reserve yield encoded Clifford+\(T\); \(U^\dagger(-X_{\mathrm{out}})U\) then yields \(2p-1\), using a vacuum dummy inside those \(q\) wires to implement the explicit sign. \(X_{\mathrm{out}}\) here denotes the prior computational-transfer-basis readout (a \(Z\) in the present all-Hadamard basis). The forward/inverse field pulses can be taken as \(D_h\) and \(D_h^7\), so the number of bare field pulses in the entire return word is divisible by eight. All free primitives in the source word get the same compulsory eight-column realization. Let \(L\) count its bare instructions, with each single idle field pulse counted separately.

Take even \(k\ge\max(2,q,L)\). Then \(t_{\max}\le q+3k+1\le4k+1\). The initial grouping, clock, correction and source together use at most
\[
              8(1+12t_{\max}+11+L)+4k\le396k+192\le512k
\]
columns, a multiple of eight. Pad on the right with \(D_h^8\) blocks to reach exactly \(N=512k\); they act only on data, do not interfere with the zero projection, and are identity at \(h_\star\). Add completely isolated rows to make the grid square. Their partition factors exactly cancel their own normalization. All construction steps, signed permutation tracking, and materializing the bond choices have deterministic cost polynomial in the input length when \(k\) is chosen linear in \(q+L\). There is no geometric change in the field row. The field still appears in every column.

For the disk bound, the normalized bare transfers are unitary and \(\|D_h\|=\max(1,|h|)\) also for complex \(h\). Thus \(|A(h)|\le\max(1,|h|)^N\) on the whole complex plane. For \(\xi^4=1\), the function \(A(h)/(h-\xi)^k\) is entire. On the circle of radius \(r=1/2048\) about \(\xi\) its modulus is at most \(e^{Nr}r^{-k}\). Apply the maximum modulus principle on that disk and multiply by \(|h-\xi|^k\) on its radius-\(r/2\) disk. The result is
\[
          |A(h)|\le e^{k/4}2^{-k}\le e^{-k/3}=e^{-N/1536}.
\]
Choose two trivial source circuits with \(p=1,0\) and the same \(k\). Their \(h_\star\)-values differ by two, but the specified exact jets coincide and all admissibly approximate easy-neighborhood responses may be identical (zero) at inverse-polynomial tolerances for sufficiently large \(N\). No amount of adaptivity querying just those data can distinguish this pair in that oracle model. A receiver that directly uses the bonds, computes higher jet orders or a separately certified renormalized polynomial, or queries at much finer tolerances is not covered. In particular this does not exclude a different encoding of the decision problem or prove \(P\ne BQP\).

[Movassagh](https://arxiv.org/abs/1810.04681) and [Kondo, Mori and Movassagh](https://arxiv.org/abs/2102.01960) study interpolation and its precision issues for *other* circuit deformations and complexity reductions. [Quadratic Clifford expansion](https://doi.org/10.1103/PhysRevResearch.4.033012) uses local expansions near Clifford points where a low-order approximation is appropriate. The statement here is a concrete exact **linear-order** vanishing construction at all four Clifford points of one forced homogeneous planar Ising deformation, while retaining a bounded quantum decision gap at the target. It is not a general instability theorem about interpolation algorithms.

Reproduce the exact Pauli phase tracking, conveyor permutations, mandatory-field jet checks and width checks with
\(\texttt{python3 verify_factor_row_two_clifford_jets.py}\) in normal mode. The finite checks do not replace the uniform support argument above.
