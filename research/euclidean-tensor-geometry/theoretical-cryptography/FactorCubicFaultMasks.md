# A cubic Fourier-mask target for deterministic bounded-error simulation

Consider a finite, explicit real quantum circuit over \(H,X,\mathrm{CNOT},Z,\mathrm{CZ},\mathrm{CCZ}\), all-zero input, and a specified terminal \(Z\) on one wire. An independent \(Z\) fault follows each \(H\), with probability \(p=(1-\eta)/2\); all other gates and the final readout are ideal. There are no measured intermediate bits, external feedback, or postselection. The problem is to distinguish the standard promised expectation \(\mu_\eta\ge1/3\) from \(\mu_\eta\le-1/3\).

**Result.** For each fixed rational \(0<\eta\le1\), this promise problem is PromiseBQP-complete. Nevertheless every coefficient of its explicitly defined Boolean Fourier expansion in the Hadamard fault mask is exactly computable by quadratic binary elimination. Pointwise deterministic estimates follow at fixed error if \(h\eta^2=O(1)\), where \(h\) counts the Hadamards, or with polynomial dependence on inverse error under the bounded rooted graph and fixed damping condition in §3. The logarithmic budget \(h\eta^2=O(\log N)\) instead gives a randomized polynomial-time estimate, where \(N\) is the input description size.

Thus a deterministic polynomial-time additive estimator at **any one fixed positive bias**, without one of the extra promises, would imply the ordinary language equality P=BQP. We do not establish that estimator. The promised reduction is stronger than the implication needed for total BQP; no converse from equality of language classes to this whole promise problem is asserted.

## 1. Every Fourier coefficient is a quadratic Gauss sum

Label a computational path by \(x=(x_1,\dots,x_h)\), the chosen output bit at every Hadamard. Other basis bits along the path are affine functions of the already chosen bits: \(X\) toggles a constant and CNOT is binary linear, while diagonal gates do not change those bits. The raw weight is \(2^{-h/2}(-1)^{F(x)}\), where \(F\) has Boolean degree at most three. Hadamards add the product of their input and output bits; diagonal gates add the product of their one, two, or three incident bits. Write the terminal basis string as \(b+Lx\), and the readout parity as the affine function \(\ell(x)\) given by the appropriate row. These descriptions are constructible uniformly in polynomial bit time, including at \(h=0\).

A fault mask \(z\) adds \(z\cdot x\) to \(F\). Let \(g(z)\) be the exact noiseless expectation for that specified mask of inserted \(Z\)'s. In squaring real path amplitudes, a pair \(x,x+d\) survives precisely when \(Ld=0\). Therefore
\[
  g(z)=\sum_{d\in\mathbb F_2^h}(-1)^{z\cdot d}a_d,\qquad
  a_d={\bf1}_{Ld=0}\mathbb E_{x}(-1)^{F(x)+F(x+d)+\ell(x)}.
\]
For fixed \(d\) the exponent is quadratic. The signs and zero cases are exact binary operations. For example, eliminate a cross term \(x_i x_j\) by writing the quadratic as \(x_i x_j+x_i A(y)+x_j B(y)+C(y)\); averaging that pair leaves \(2^{-1}(-1)^{A(y)B(y)+C(y)}\). Repeat until an affine exponent remains, whose bias is either zero or its constant sign. This uses polynomial bit time, with a dyadic result of at most \(h+1\) bits. No exponentially small tolerance is supplied to an approximate counting oracle. If \(\ell=0\) is used instead, the same construction is identically \(g(z)=1\) for every mask, so all its nonzero-frequency coefficients vanish identically.

Independence of the physical faults and Parseval give
\[
  \mu_\eta=\sum_d \eta^{|d|}a_d,\qquad \sum_d |a_d|^2=\mathbb E_z |g(z)|^2\le1.
\]
The second inequality depends on unitarity of every fixed fault pattern, not on the number of paths or any average-circuit assumption.

## 2. Two dimension-dependent estimates

If \(h\eta^2\le C\) for a fixed constant \(C\), the error from omitting weights above \(K\) is bounded by
\[
  \Big(\sum_{k>K}\binom hk\eta^{2k}\Big)^{1/2}
  \le\Big(\sum_{k>K}C^k/k!\Big)^{1/2}.
\]
For fixed additive error, choose constant \(K\) and enumerate these \(h^{O(K)}\) coefficients deterministically. This time bound does not assert polynomial dependence on inverse error in this particular regime.

For \(\eta>0\), instead sample \(d\) from the product law
\[
  Q(d)=\eta^{2|d|}/Z,\qquad Z=(1+\eta^2)^h.
\]
The estimator \(X=Za_d/\eta^{|d|}\) has mean \(\mu_\eta\) and second moment \(Z\sum_d|a_d|^2\le Z\). Estimate the mean by median of means in time polynomial in the description size, \(Z\), inverse error and log inverse failure probability. Exact rational arithmetic on a sample has polynomial bit length: \(Z\) and powers of a rational input \(\eta\) have at most \(O(h)\) times its bit length. To get bounded running time for the random sampling, approximate each Bernoulli marginal \(\eta^2/(1+\eta^2)\) with enough binary bits for total variation error below the reserved failure budget over all samples. The case \(\eta=0\) is a single exact coefficient. In particular \(h\eta^2=O(\log N)\) is a BPP estimation regime, not a deterministic polynomial-time statement.

## 3. A pointwise deterministic region from rooted supports

Make an undirected simple graph \(G\) on the \(h\) path variables: place a clique on the support of each monomial of \(F\) and on each row support of \(L\). Make a new graph \(J\) by squaring \(G\), then adding a root adjacent to any path variable in the closed \(G\)-neighborhood of the linear support of \(\ell\). Let \(D\ge1\) bound the maximum degree of \(J\).

**Support lemma.** If \(a_d\ne0\), the support of \(d\) together with the root is connected in \(J\). In fact each component of the support in \(G^2\) touches the root.

To prove this, assume \(Ld=0\) and split the support into \(G^2\)-components \(S_i\), with difference submasks \(d_i\). A row of \(L\) touches at most one component, so \(Ld_i=0\) for each. A monomial of \(F\) also touches at most one, hence \(F(x)+F(x+d)\) is the sum of the separate derivatives. The \(i\)th such derivative depends only on \(x\) in the closed \(G\)-neighborhood of \(S_i\), and these neighborhoods are disjoint. The uniform average therefore factors, including the corresponding portions of the affine \(\ell\), with any remaining \(\ell\) contribution outside all neighborhoods. If a component's neighborhood misses the linear support of \(\ell\), that component's factor is its identity-readout coefficient. Since \(Ld_i=0\), \(d_i\ne0\), and the identity response is exactly one for every physical fault mask, the factor is zero. This proves the lemma without a locality assumption on the physical circuit.

At most \((4D)^k\) connected sets of \(k\) additional vertices can meet a fixed root. Choose a rooted embedded spanning tree for each set, encode it by a plane rooted tree shape (at most \(4^k\)) and \(k\) outgoing neighbor indices (each at most \(D\)). Enumerating all shapes and available indices, rejecting repetitions inside a tree, and deduplicating their vertex sets is also an algorithm at this size bound. Because \(|a_d|\le1\), the absolute omitted error beyond weight \(K\) is at most
\[
   \frac{(4D|\eta|)^{K+1}}{1-4D|\eta|}.
\]
For fixed \(D\) and any fixed margin \(4D|\eta|\le1-\gamma\), \(\gamma>0\), this yields a **deterministic** polynomial-time pointwise estimate in the input size and inverse additive error. All retained coefficients are summed by the exact procedure of §1; rational powers of \(\eta\) or rounding with a budget per term are sufficient. This degree concerns the actual affine-expanded path phases and terminal linear map, not merely contact degree of two-qubit gates. It cannot be assumed from a circuit drawing with local gates.

## 4. Each positive fixed bias still covers arbitrary BQP

It is not sufficient to propose a simulator only for a very small **fixed** \(\eta\) and then suppose every computation is trivial at such a bias. We exhibit explicit universal compilation in precisely the same noise model.

Let \(|\chi_x\rangle=Z^x|+\rangle\), where \(x=0,1\). One noisy \(H\) on zero gives an independent mixture with \(x=1\) of probability \(p<1/2\). Three independent copies admit a three-to-one purification without extra noise on the retained wire:
1. With wires \(0,1,2\), keep 0. CNOT from 1 into 0 and from 2 into 0 transforms the \(X\)-labels into \((x_0,x_1\oplus x_0,x_2\oplus x_0)\).
2. Apply noisy \(H\) on wires 1 and 2. Their labels become ordinary basis bits; subsequent \(Z\) faults do not change them.
3. Apply one ideal CCZ on the three wires, using the two basis-bit wires as the controls of \(Z\) on wire 0. The retained sign is \(x_0\oplus[(x_1\oplus x_0)(x_2\oplus x_0)]\), exactly the majority of the original signs. The two old wires are thereafter ignored.

Thus the error transforms exactly by \(p\mapsto3p^2-2p^3\). Distinct subtrees are independent. At every fixed \(\eta>0\), finitely many levels put the error below \(1/4\); equivalently the bias obeys \(\eta\mapsto(3\eta-\eta^3)/2\). Further levels square the scaled error bound \(3p\), so \(O_\eta(1)+O(\log\log(1/\delta))\) levels give error \(\delta\), using \(3^{O_\eta(1)+O(\log\log(1/\delta))}\) physical leaves. No measurement is used in this circuit: the would-be outcome wires remain in the computational basis and are used only as controls.

To realize a logical \(H\) on old wire \(u\), take a fresh purified wire \(v\), apply ideal CZ from \(u\) to \(v\), apply noisy \(H\) to \(u\), then CNOT from \(u\) to \(v\), and retire \(u\). Conditional on its computational value \(m\), before CNOT the state on \(v\) is \(X^mH|\psi\rangle\) for the correct resource, up to scalar. With resource \(|\chi_1\rangle\) there is an additional \(Z_v\), after the correction up to an irrelevant sign. The fault after \(H_u\) cannot affect the survivor: it is a phase on the value \(m\), only used as a computational control and then traced out. This channel identity holds on entangled inputs as well, since its two basis columns use the same scalar for each outcome and resource sign. All other logical gates are already ideal and are addressed on the current physical wires.

Using \(\delta\) a small constant divided by the logical circuit size bounds the total trace distance error by a small constant, either by coupling with the run in which all resources are correct or by channel telescoping. First amplify the source constant gap to acceptance at most \(1/6\) or at least \(5/6\). Real Hadamard–Toffoli universality applies, with Toffoli written as \(H\), CCZ, \(H\). The final measurement remains a single ordinary \(Z\) on the appropriate wire, and signs after compilation retain the standard \(\pm1/3\) margin. Gate list, all-zero initial work, and the retirement schedule are explicit polynomial-time outputs at fixed \(\eta\). The only nontrivial noise in the constructed instances can be assigned to initial product \(H\) preparations: all other Hadamards convert their wire to a retired computational control, on which their \(Z\) faults are irrelevant. This is an abstract selective noise model with otherwise ideal gates, not a noise-threshold assertion for arbitrary devices.

Membership in PromiseBQP is immediate from simulating the stated independent rational phase faults with fresh coins to enough total variation accuracy and using standard estimation of the final bit. If \(\eta=0\), the coefficient \(a_0\) is the entire answer; membership in P also follows from classical uniform random bits replacing fully dephased Hadamards and an affine propagation of computational labels. This special case does not extend to any fixed positive \(\eta\) by continuity uniformly in length.

## Scope and sources

[Montanaro](https://arxiv.org/abs/1607.08473) gives the cubic path-polynomial encoding. [The Fourier framework for noisy circuit simulation](https://arxiv.org/abs/2410.13856) treats coefficient damping and application-specific contractibility in broad settings, and distinguishes averaged Fourier bounds from pointwise estimation. The particular ingredients used here are **exact** aggregation of each Boolean fault-mask coefficient by quadratic elimination, rooted support from the identity readout for this coefficient grouping, and an explicit compiler within the same masked circuit alphabet. [Wild–Alhambra](https://arxiv.org/abs/2210.11490) is relevant previous connected expansion for short-time observable estimates. Three-bit polarization concentration and one-bit teleportation are established primitives, see [three-bit majority cooling](https://arxiv.org/abs/quant-ph/0703194) and [Zhou–Leung–Chuang](https://arxiv.org/abs/quant-ph/0002039). We make no novelty claim for those primitives. [Gheorghiu–Gupte](https://hexagonmath.org/2611.01287v1) use recent exact counting algorithms to simulate sparse circuits in subexponential time, a different guarantee from the deterministic polynomial regions here.

In the universal compiler, expanding the parity labels in its majority subtrees can create high-degree cliques in the graph of §3. Neither the graph rule nor the dimension-dependent estimates currently cover the compiler at any fixed positive bias with unbounded circuit length. This is the concrete remaining step toward P=BQP, not an implicit claim that the sufficient promise holds for arbitrary source circuits.

Normal exact replay:

    python3 theoretical-cryptography/verify_factor_cubic_fault_masks.py

Finite checks compare true fault-mask expectation tables, direct signed paths, binary Gauss elimination, and the rooted support condition; verify all three-copy and teleportation sectors, including the physically present \(Z\) faults. They test finite identities, not the asymptotic error or complexity statements.
