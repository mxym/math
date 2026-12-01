# Global parity elimination versus a moment certificate on an explicit gate trace

**Candidate.** Bound the final acceptance by a real sum-of-squares (SOS) relaxation on the full gate trace of a reversible suffix. Besides all named gate equations and Boolean equations, grant the certificate all exact mixed moments through its degree at two clean boundaries. A uniformly sound fixed-degree version that could also handle coherent gates would be a candidate route to deterministic gap computation, provided its extra constraints and numerical optimization were both accessible in polynomial time. The following obstruction already occurs for a reversible affine suffix. It is a failure of the specified certificate, not a lower bound for processing the whole word.

**Theorem.** There are explicit H/CNOT circuits of size `L` bits, starting on all-zero wires and using one final computational-basis readout, with acceptance exactly zero, for which the raw trajectory relaxation gives acceptance one through degree `Omega((L/log L)^(1/3))`. This persists with all joint moments of that degree on the input bank and a later syndrome bank fixed to their true values. The circuits are uniformly constructible. The obstruction can be appended to arbitrary BQP circuits without changing their actual probability. Nevertheless a deterministic polynomial affine rewrite removes it *exactly*, even when the input registers are in an arbitrary quantum state. This identifies a nonlocal preprocessing step that is stronger than the tested real moment hierarchy here.

## 1. Native circuit and precise relaxation

Use signs `x=(-1)^b` for bit `b`. A fresh zero bit is sign +1, and CNOT with control `q` and target `u` leaves `q` in place and gives equation `u'=u q`. Put a variable on every new written value, identifying wire values that did not change. The moment system at order `r` is a real linear functional on polynomials of degree <= `2r`, normalized on 1, nonnegative on `P^2` whenever `deg P <= r`, and zero on each gate or Boolean equation times any polynomial for which the expanded product has degree <= `2r` before Boolean reductions. Use these equations as displayed; this is not arbitrary unrestricted symbolic use of their ideal. Also impose all the specified exact boundary moments. A sign observable `o` yields claimed probability `(1-E[o])/2`.

Take the nearest-neighbor square torus of side `m`, with `m` a multiple of four and sufficiently large; it has `N=m^2` vertices and `2N` edges. Choose `r=floor(m/32)`, and `k=2r+1`. Apply H separately to `k` raw zero wires `x_{e,i}` for each edge. The ordinary input law to the CNOT word is exactly uniform and independent. Compute the following signs with clean CNOT accumulators:
~~~text
z_e = product_{i=1}^k x_{e,i},
p_v = product_{e incident to v} z_e,
y_v = copy of p_v to a fresh wire,
o = product_v y_v.
~~~
The uppercase H gates simply prepare the stated law; the suffix relaxation starts after this preparation, and uses its exact input moments. The raw inputs are preserved; the syndrome boundary is after all copies and before combining them. Every edge appears twice in the final sign, so `o=+1` for every assignment: the output bit is never one. The genuine syndrome vector `y` is uniform on the even-parity sign class. Indeed the edge products are independent uniform signs, and the connected incidence map onto the even class has equal-sized fibers (the edges of a spanning tree span that class over the binary field). The size is `O(m^2 k log(m k))` bits, with only constant-arity instructions.

## 2. A Tseitin moment functional with conditioned charge

Fix any vector of vertex signs `gamma` of odd total parity, and let `R=4r`. We first construct a degree-`2R` functional on formal sign variables `z_e` that satisfies each charge equation
~~~text
product_{e incident to v} z_e = gamma_v.
~~~
The small-cut argument is a direct instance of the method behind classical Tseitin SOS lower bounds; see [Grigoriev](https://doi.org/10.1016/S0304-3975(00)00157-2) and [Schoenebeck](https://schoeneb.people.si.umich.edu/papers/Lasserre.pdf) for related proof systems and CSP lower bounds. The contribution below is the lift through written gate values with exact joint moments at both boundaries.

On this torus any vertex subset with both sides of size at least `N/4` has boundary at least `m/2`. If at least `m/4` cyclic rows are mixed, each contributes at least two horizontal edges. Otherwise the size conditions force a full row and an empty row, in which case every cyclic column contributes at least two vertical edges. Since `2R<m/2`, every cut of size at most `2R` has a unique side of size less than `N/4` (connectedness makes the two sides the only choices).

Reduce monomials with `z_e^2=1`. For `|F|<=2R` set
~~~text
E_gamma z^F = product_{v in S} gamma_v    if F is a cut, S its small side;
E_gamma z^F = 0                          otherwise.
~~~
The empty set has value 1. For positivity, index the moment matrix by edge subsets of size <= `R` and partition them into cosets modulo the binary cut space. Cross-coset entries vanish. In each coset choose a representative among the indices and let `S_F` be the small-side representative of the symmetric difference of `F` with it. Between `F,F'` the corresponding small side is `S_F triangle S_F'`: it is a side and has size less than `N/2`, hence is the smaller side. The block is the outer product of the signs `gamma^{S_F}`, and is positive semidefinite. Each charge equation holds against permitted polynomial multipliers: toggling a vertex star either changes a small side by precisely that vertex (still less than `N/2`), or preserves the non-cut coset and hence zero. This construction is a pseudoexpectation, not a joint distribution on the edges with the impossible charges.

## 3. Lift to every actual suffix gate

Sample `gamma` uniformly over the odd-parity vertex signs. For each edge sample independent honest masks `a_{e,1..k-1}`. For fixed masks make the substitution
~~~text
x_{e,i}=a_{e,i} (i<k),    x_{e,k}=z_e product_{i<k} a_{e,i}.
~~~
Interpret all early native trace variables as their true monomial values under this substitution. The edge accumulators are a mask sign times a monomial of degree at most one in the formal `z` variables. The vertex accumulators have degree at most four. At the explicit copying CNOTs to the syndrome bank, assign `y_v=gamma_v`; from that point on use exactly the trace of the CNOT word on the signs `gamma`. Each trace variable is thereby a signed monomial of degree at most four in `z`, and every Boolean equation holds identically. Each ordinary gate equation holds identically except a syndrome copy, whose discrepancy is exactly a charge equation. Fresh starts and unchanged wires are respected.

The functional on the trace substitutes in this way, applies `E_gamma`, and averages over the masks and charges. The substitution maps a degree-`r` polynomial to degree at most `4r=R`, so all required squares are nonnegative. A gate equation times an allowed multiplier maps to terms of degree at most `8r=2R`. More explicitly, in the only nonzero case the equation is a copy `y_v-p_v` after using its known clean target; a multiplier of degree at most `2r-1` contributes degree at most `8r-4`, leaving four degrees for the charge equation. With the native unsimplified CNOT equation the allowed multiplier degree is no larger. Thus all specified gate and Boolean equations hold at the stated moment order. The fake final sign is the product of the charges, always -1.

The boundary constraints also hold, even jointly. For every nonempty raw-input monomial of total degree <= `2r<k`, there is an edge with a nonempty proper set of selected raw wires. Its mask average vanishes identically as a polynomial in `z` and independent of `gamma`. Thus any mixed moment including such a raw factor vanishes, both in the pseudoexpectation and in the genuine law. For the genuine law the same mask substitution is an invertible parametrization with independent uniform honest `z`. For a monomial in the syndrome variables alone of degree <= `2r<N`, odd and even uniform parity classes have identical moments (zero for every nonempty reduced monomial). All exact joint boundary moments to degree `2r` are therefore satisfied. This assertion does not grant extra exact moments on every later *accumulator*, which could itself contain a global parity.

The resulting relaxation allows acceptance exactly one, a constant discrepancy. Since `r=Theta(m)` and the table length is at most `O(m^3 log m)`, this excludes uniform small-degree soundness to order `Omega((L/log L)^(1/3))` on this family. It is a degree statement, not a lower bound on arbitrary affine-aware certificates or on general classical simulation.

## 4. The full-gap extension and an exact whole-word rewrite

Append an independent copy of this marker circuit to an arbitrary quantum source with output bit `B`, then compute `B OR marker` reversibly into a fresh bit. The genuine marker is identically zero, so this appended family retains the unmodified complete source promise gap, without a measurement inside the circuit. For the specified relaxation of the terminal classical suffix, even if the true boundary law of the source bit is supplied independently of the raw marker wires, extend its honest Bernoulli variable by an independent copy of the pseudoexpectation and apply the literal output gates. Since the fake marker is one, the fake output remains one. The OR can be written with a fixed number of NOT/CNOT/Toffoli gates; conditioning on the honest boundary bit makes each extra substituted value constant in `z`. This statement is about the certificate for that suffix. It does not pretend to give pseudoexpectations for general noncommutative quantum gate equations.

The deterministic white-box elimination succeeds here. Maintain each sign exponent (the ordinary bit) as an affine row in the raw input bits over `F_2`. Each CNOT adds a row, and the final row of the marker is zero, including its constant term. This verifies the identity in polynomial time directly from the table, rather than granting an unexplained extra moment. The marker bit is then known zero in every computational basis component; the OR can be replaced by a copy of the source bit without changing its Born probability, regardless of entanglement with other source wires. For an all-affine suffix on independent uniform inputs the same row method computes the output probability exactly: constant rows give deterministic bits, and every nonzero linear row gives a fair bit. It does not give general BQP simulation for the part before the suffix.

Thus the full table can make a nonlocal relation cheap even when the tested high-degree gate-wise relaxation cannot see it. No statement about complexity-class equality, numerical sparsity, or the strength of hierarchies augmented by whole-word inference follows. The [companion exact finite verifier](verify_trace_moment_parity_guard.py) tests cuts, moments, masks and affine elimination; the scale of the obstruction follows from the uniform proof.
