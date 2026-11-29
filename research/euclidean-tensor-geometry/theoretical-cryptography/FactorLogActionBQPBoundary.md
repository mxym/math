# A BQP-complete logarithmic-action boundary for bounded-degree two-local dynamics

[The bounded-action full-state theorem](FactorIntegratedExcitationAction.md) makes two resources separate. For the fixed initial product reference, remove the part of each Hamiltonian that preserves the total excitation count \(M\). On the remaining part let \(\lambda\) be the centered coupling spectral norm plus the largest centered local field norm, and let \(f\) be the square root of the variance on the initial reference. Denote their time integrals by \(L\) and \(S\). For bounded \(L,S\), the earlier theorem gives a deterministic classical algorithm for a specified product readout at fixed additive error.

**Theorem.** Starting with the computational vacuum, a specified one-qubit computational readout is BQP-complete at bounded promise gap for a uniform family with
\[
                      L=O(\log n),\qquad S=\pi/2.
\tag{1}
\]
This holds on degree-at-most-three trees; throughout a segment, terms act on disjoint edges or vertices; and all pieces are selected from a fixed bounded, rational-matrix palette with durations from a fixed finite set of rational multiples of \(\pi\). The variance on the original vacuum is zero for **every** segment after the first. The same geometry also admits a resource tradeoff: for any \(0\le r\le h\), a universal computation on up to \(2^h\) logical qubits on \(n=3\cdot 2^h-1\) physical qubits can be compiled with exactly the following charges in the fixed Pauli expansion described below,
\[
                 L=\frac{\pi}{2}(r+1),\qquad
                 S=\frac{\pi}{2}\, 2^{(h-r)/2}.
\tag{2}
\]
In particular, universal circuits also occur at constant \(L\) when the source \(S\) can be of order \(\sqrt n\).

The conclusion is a classification of a restricted promise problem in the usual unrelativized model. It does not establish whether BQP equals P. It shows that extending the deterministic theorem to all logarithmic-\(L\), constant-\(S\) instances below would entail P \(=\) BQP, even with the specified graph, pulse palette and output. It does not show a lower bound on computation within a promise strictly between bounded and logarithmic \(L\).

## 1. A fixed tree and exact action accounting

Take a full rooted binary tree of height \(h\), of \(2^{h+1}-1\) vertices. At each of its \(2^h\) leaves attach one private new leaf. Regard each original leaf and its attachment as the two rails of one logical qubit. The original leaf is its zero rail and the private attached vertex its one rail. The graph has maximum degree three, including at the original leaves. All \(n=3\cdot 2^h-1\) vertices start at \(|0\rangle\).

Let \(P=|1\rangle\langle1|=(I-Z)/2\). In the first segment, run \(X\) simultaneously on all \(a=2^{h-r}\) vertices at depth \(h-r\) of the original tree for duration \(\pi/2\). This produces exactly those occupied seed sites, up to a scalar phase. It has \(\lambda=1\) and \(f=\sqrt a\): the unit one-site fields are centered and their vacuum output vectors are orthogonal.

For the next \(r\) levels, fill the two children of each occupied vertex from the preceding level. For one subsegment, match all vertices of that level to their left children and apply \(P_{\rm parent}X_{\rm child}\) for duration \(\pi/2\); for another use the analogous right-child matching. Each is a matching. On a control known to be 1 this pulse is \(-iX\) on its child; the parent remains 1. It acts as identity with control 0. Each layer thus creates all occupations on the next level, never occupying any attached rail. By the end each logical pair is in \(|10\rangle\), with any internal occupations forming a known product spectator outside the pairs.

For each such matching, the interaction is entirely number changing. In the centered Pauli expansion about the very first all-zero reference, each summand is
\[
             P_{\rm parent}X_{\rm child}
                =-\tfrac12 (Z_{\rm parent}-I)X_{\rm child}.
\tag{3}
\]
There is no centered local field. The real symmetric coefficient array \(J\), with the \(1/2\) convention in the companion theorem, consists of disjoint two-by-two blocks with off-diagonal entries \(-1/2\), on the relevant parent \(Z\) and child \(X\) labels. Thus \(\lambda=1/2\) independently of the matching size. The full generator kills the original vacuum, so \(f=0\). The total cost of a level is \(2(\pi/2)(1/2)=\pi/2\). Set \(r=h\) to get a single seed and (1); set \(r=0\) to get just the initial source layer. These are exact charges for the displayed centered Pauli expansion, not a minimization over expansions.

## 2. Universality at zero additional action

Use the code \(|0_L\rangle=|10\rangle\), \(|1_L\rangle=|01\rangle\). These operations suffice:
* On a rail edge use \(X_L=(X\otimes X+Y\otimes Y)/2=|10\rangle\langle01|+|01\rangle\langle10|\). It is a real rational matrix and preserves physical excitation. The operator \(Z_L=Z\) on the one rail acts as the logical \(Z\) on the code, also preserving excitation. On the code,
\[
 e^{-i\pi Z_L/4}e^{-i\pi X_L/4}e^{-i\pi Z_L/4}=-iH_L,\qquad
 e^{-i\pi Z_L/8}=e^{-i\pi/8}T_L .
\]
* On neighboring vertices, the pulse \(\exp(-i\pi P\otimes P)\) is exact CZ. To couple distant one rails, route the first vertex's state by physical SWAPs along all but the final edge on their unique tree path, apply neighboring CZ, and undo the route. A physical SWAP on an edge is \(\exp[-i\pi(I-\operatorname{SWAP})/2]\). All these terms preserve physical total occupation. Even if the intermediate sites have unknown entangled states, the forward and backward permutations are inverse, so only the chosen logical one rails acquire the CZ phase. Router spectators thus need no reset and need not be empty.

Both the original fixed vacuum and every other joint eigenstate of \(M\) stay in their respective number sectors under these pulses. On the one-dimensional vacuum sector they act by a scalar; thus the variance on the original vacuum remains zero. More importantly their \(H_\perp\) is exactly zero, so they have \(\lambda=0\) and \(f=0\), including the intermediate router SWAPs. This does not mean their evolution on occupied sectors is trivial.

The finite generating set \(\{H,T,\mathrm{CZ}\}\) is universal (conjugate CZ by the target Hadamard to obtain CNOT). Its compiled operations preserve the dual-rail code after each complete logical operation. Reading the one rail of the specified output qubit is exactly reading the original computational output. In particular the \(2/3\) vs \(1/3\) promise applies unchanged. The global phase factors in the two explicit single-qubit identities are input independent and do not affect the readout.

## 3. Reduction size and what the boundary means

Take the least power of two at least the logical circuit's width, adding idle logical rails. The physical size is linear in logical circuit width. The tree paths have length \(O(h+1)\); their forward segments, reverse segments and logical gates are deterministically listed with polynomial overhead. The source and fanout matchings together list \(O(n)\) vertices and edges. All generators are one- or two-qubit fixed rational matrices of bounded norm, with durations from \(\{\pi/8,\pi/4,\pi/2,\pi\}\). Membership in BQP follows by compiling this fixed finite collection of one- and two-qubit unitaries to any standard finite universal basis, to per-gate error inverse-polynomial in the number of listed local pulses; the total unitary error is the sum of these norm errors. One may either use the standard equivalence of fixed efficiently computable gate sets or amplify the known circuit promise before compiling to retain constant gap. Membership is for this finite-palette promise problem, not a claim of BQP membership for arbitrary binary-specified exponentially large Hamiltonian evolution times.

For \(r=h\), the reduction establishes (1) with the single source and logarithmically many variance-zero spreading levels. At \(r=0\), all occupations needed for logical computation arise from the initial simultaneous source, giving exactly the other endpoint of (2); values between them give the stated tradeoff. Thus neither source and slope can be conflated with the other in such simulation claims. In particular, the condition "all but one segments have zero variance in the reference" does not replace an integrated number-changing bound. Conversely, (1) does not infer hardness for the action-bounded family at fixed \(L,S\).

Standard encoded quantum universality with number-preserving interactions is not new. Compare Kempe–Bacon–DiVincenzo–Whaley [arXiv:quant-ph/0112013](https://arxiv.org/abs/quant-ph/0112013) for encoded universality via exchange interactions, or the explicit photon-number-conserved dual-rail logic of [npj Quantum Information 2025](https://doi.org/10.1038/s41534-025-01147-1) for another setting. The point here is the fixed **empty** initial reference with the full preparation cost in the **same** integrated resources as the deterministic simulation theorem, the variance-zero condition after its first segment, and the degree-three matching compilation. No priority for encoded universality, logarithmic-depth fanout or number-preserving gate decompositions is claimed.

The companion script verifies exact pulse identities in the dyadic cyclotomic field, action-accounting fixtures on degree-three trees, and complete routed compiled circuits on small trees, checking amplitudes and final readout directly against independent logical gates.
