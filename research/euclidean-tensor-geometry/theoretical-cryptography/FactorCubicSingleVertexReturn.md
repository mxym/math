# The degree-three threshold for single-vertex quantum return

The input is a classical Boolean circuit listing the neighbors of a succinct graph G, one vertex v, a nonnegative rational time τ, and two rational thresholds a<b. The time and inverse promise gap 1/(b−a) are polynomially bounded (or supplied with unary bounds). The promise asks whether
```
|⟨v| exp(−i τ Adj(G)) |v⟩|²
```
is at most a or at least b, with exactly the same single computational basis vertex at preparation and at output.

**Theorem.** This problem is PromiseBQP-complete even for **simple connected bipartite 3-regular unweighted graphs of girth eight**. On graphs of maximum degree at most two it instead has a deterministic polynomial-time additive estimator, sufficient to decide the promise. The reduction to degree three has time Θ(T) and probability gap Ω(T^(−2/3)) for a padded source clock length T. This is a hardness threshold in degree, not an unconditional separation of P and BQP.

This strengthens [the prior degree-six construction](./FactorRegularSingleVertexReturn.md). [Childs](https://arxiv.org/abs/0806.1972) proves cubic quantum walk universality with different preparation and readout. [Janzing–Wocjan](https://arxiv.org/abs/quant-ph/0610235) give two-vertex walk count or classical mixing comparisons, including degree-four hardness for the path-count question. [Wocjan's 2026 seminar](https://www.cft.edu.pl/nauka/seminaria/identifying-hidden-graphs-with-quantum-walks-from-bqp-completeness-to-an-exponential-separation/) discusses interferometric return amplitude. These are not the single ordinary return probability below. The new idea is to **compute**, rather than dynamically cancel, the unsigned sector of a lower-degree lift. A compilation to single-wire Hadamards with diagonal signs makes that exact reduction to random broken one-dimensional cycles possible.

## 1. Splitting the signed clock into degree-three ports

Start from a real quantum circuit with acceptance probability p deciding a PromiseBQP instance (YES p≥2/3, NO p≤1/3), compiled to H, X and Toffoli as in the degree-six proof. Bias its output so the new acceptance probability is r_+=(3+p)/4: OR the old output with the condition that two additional fair H-prepared bits are not both zero, retaining all work registers. Let B denote the complete resulting circuit, including one inactive catalyst qubit as needed.

Rewrite X and Toffoli as target-wire H's before and after a diagonal sign gate (Z and CCZ, respectively), and add H_j H_j identity pairs at the beginning for every data wire. Diagonal sign gates may each be implemented as H_c D followed by H_c, where H_c acts on the independent catalyst. Thus every chronological layer U_j is a one-wire Hadamard with a diagonal sign immediately before or after it. Each row and column has exactly two nonzero entries ±1/sqrt(2), and
```
|U_j|_entrywise = sqrt(2) P_(+,a_j),
```
where P_(+,i) is the projection onto the plus state on wire i and a_j is the explicit Hadamard wire of layer j. The U_j inverse has the same unsigned support.

Use B, a signed output reflection, and B† in that chronological order. For the reflection use −Z_out or +Z_out (on the biased output), split with a pair of catalyst H's of the same support in either case. The monodromy V is B†(−Z_out)B or its negative. Its +1 spectral weight in |0⟩ on the full data register is r_+ or r_−=1−r_+=(1−p)/4, respectively. The choice of reflection **does not change the unsigned support or any Hadamard-wire index**. The total number of layers is even. Add three spare wires a,b,c used only for identities. Ensure cyclically adjacent Hadamard wires are distinct: at any repeated wire insert the four-layer identity H_u H_w H_u H_w using two different spare wires other than the repeated wire. If needed, include a six-layer identity H_u H_w H_v H_u H_w H_v with three distinct spare wires to correct the length modulo four; choose its first and last wires different from the adjacent layers on the outside, which is always possible with three spare wires. Once the length is divisible by four, pad to a power of two T≥8 with four-layer identities, using a fixed safe insertion between two layers (choose two distinct spare wires avoiding the left and right outside equality, respectively). All inserted products are identity because disjoint-wire H's commute. The initial connectivity prefix includes identities touching every input and spare wire, and these insertions may be interleaved with that prefix without changing the argument. The whole schedule is chosen independently of the reflection sign. Let N be the data-register dimension.

The unitary forward shift of a T-cycle of data registers is
```
W = Σ_j |j+1 mod T⟩⟨j| ⊗ U_j .
```
For each clock–data label create an in-port and an out-port. Join the two ports of the same label with signed weight +1. From each out-port at time j, also connect to the two in-ports at time j+1 with the signed entries of sqrt(2) U_j. This is a signed simple 3-regular graph with bipartition in/out, adjacency
```
S = [ 0   B_0   ]       B_0 = I + sqrt(2) W .
    [ B_0†  0   ]
```
Each column and row of the forward part has two distinct entries and the identity edges are at a different time, so no overlaps occur. Replace each signed edge by a two-sheeted unweighted lift: preserve the sheet for a positive edge and switch it for a negative edge. The lifted graph is simple, 3-regular, and still bipartite by ports.

The unsigned split-clock support is connected. A forward walk alternating same-label in/out edges with the two branch choices can pass through the initial identity pairs and set any desired data bits: each H layer permits either output value on its wire. A reverse walk through the same pairs can then keep those values to return to clock zero. Every other port has a backward route to that time. A single Hadamard layer contains a signed four-cycle between its out/in layers with sign product minus one, unchanged by any diagonal signs before or after the gate. The unsigned connected graph's lift is therefore connected: reaching that cycle and going around it switches sheets. Neighbor lists are deterministic polynomial-time in the source description, using only the explicit index of one gate, one data-bit flip choice and the corresponding diagonal sign evaluation. This produces a Boolean circuit on ordinary binary vertex labels.

In fact the lift has girth eight. In each gate block the external edges alone form disjoint eight-cycles: the raw Hadamard K_(2,2) has negative sign product, so its connected two-lift is an eight-cycle. The internal edges form a matching joining neighboring gate blocks around the T-cycle. Any simple cycle of length less than eight uses zero or two internal edges: it cannot use four or more since internal edges cannot be consecutive, and on the block cycle of length T≥8 its signed block shifts must sum to zero and hence their count is even. Zero internal edges is impossible for such a short cycle. With two internal edges it crosses the same block boundary forward and back, so within each of the two neighboring gate blocks the two endpoints are on the same bipartite side. Each external segment thus has length at least two, and a cycle shorter than eight would require both lengths exactly two. Two distinct same-side vertices joined by a two-step path in a lifted Hadamard block differ in their raw data bit on that gate's wire: two steps that return to the same raw data label would retrace the same lifted edge. The two internal edges preserve their raw labels, so the differing bit would have to be the wire of both neighboring blocks. The schedule forbids that equality. The eight-cycles attained in each block give exact girth.

## 2. The unsigned sector can be computed classically

Fourier decomposition on the deck bit gives a signed sector S and the entrywise unsigned sector S_abs. The return amplitude from the chosen local vertex (clock zero, all-zero data, in-port, sheet zero) is half the sum of the two sector amplitudes. Both are real; each sector is bipartite and only even walks contribute its diagonal amplitude.

In S_abs all branch transitions are sqrt(2)|U_j|=2 P_(+,a_j). These are simultaneously diagonal in the X basis of all the data qubits. In that basis, for each word w of plus/minus axis choices, the projection is 1 if its specified wire is plus and 0 otherwise. The initial data-zero basis state puts uniform weight on these words. Therefore the unsigned return amplitude F(τ) is the expectation of a one-dimensional local return amplitude on a 2T-port cycle: the same-label edge at each time has weight 1; the edge out(j)→in(j+1) has weight **2** if the named wire is plus, and is absent otherwise. There are no other edges.

Only the component of clock zero matters. If all branch edges survive it is the whole weighted cycle. Otherwise record the ordered two missing branch edges a,b immediately before and after the component containing clock zero (they may be the very same missing edge when all other edges survive). There are at most T² patterns. A pattern fixes the wires of a,b to minus and all branch edges strictly between them along the component to plus, with that cyclic arc required to contain the specified port. In the a=b case use the full cycle except for that one edge. Conflicting assignments give probability zero; otherwise the pattern weight is 2^(−d) with d the number of distinct fixed wires. No conditions are imposed on the rest. These events and the all-surviving event are disjoint and exhaustive, and their weights and component matrices are computable directly in polynomial time. The probability of all edges surviving is likewise an elementary count of required plus wires. Thus F(τ) is a sum of polynomially many known weighted path or cycle returns, with no dependence on the underlying quantum acceptance p.

A weighted component has at most 2T vertices and norm at most 3. At polynomial time it can be evaluated to error ζ by truncating the exponential series; O(T+log(1/ζ)) terms suffice with sufficiently large absolute constants from n!≥(n/e)^n. One may keep exact rational terms for rational approximations of τ: the sums can be very large before cancellation but have polynomial bit length. Rational approximation of an ideal time introduces at most 3 times its absolute timing error in this sector. In the phase analysis below, F at the ideal time is computable by these methods. This step avoids making an unproved mixing estimate or assuming independent edge deletions; repeated Hadamard wire labels are explicitly handled by the shared-bit constraints.

## 3. A turning point for the signed sector

Since W is unitary, B_0 is normal and
```
B_0 B_0† = 3I + sqrt(2) (W+W†).
```
The in-port return amplitude of S is the diagonal entry of cos(τ sqrt(B_0 B_0†)). Gauge by the cumulative U_j as in the ordinary signed clock; only the monodromy V remains at the wrap, and clock zero is unchanged. Thus the signed return is r g_+(τ)+(1−r)g_−(τ), where
```
g_±(τ) = (1/T) Σ_(k=0)^(T−1) cos(τ E((2πk+φ_±)/T))
E(θ)=sqrt(3+2sqrt(2) cos θ),    φ_+=0, φ_−=π .
```
One may choose τ on the grid 2πZ within O(1) of T. The result is
```
D = g_+−g_− = c_* T^(−1/3)+o(T^(−1/3)),    c_*>1/6 .
```
The signed mean M=(g_++g_−)/2 is readily computable from the finite sums; the proof below also gives M=O(T^(−1/2)), though the reduction does not need its smallness.

Here are details of the uniform turning point. Let c_n=(1/(2π))∫_(-π)^π cos(τ E(θ)) exp(i nθ)dθ be the real Fourier coefficients; c_−n=c_n. Root-of-unity averaging gives D=4 Σ_(j≥1 odd) c_(jT) and M=c_0+2 Σ_(j≥2 even) c_(jT). Put θ*=3π/4. The derivative satisfies |E'|≤1 because
```
3+2sqrt(2)cos θ − 2 sin² θ = (1+sqrt(2)cos θ)² .
```
The point θ* is the unique minimizer of E' modulo 2π, and
```
E(θ*)=1,      E'(θ*)=−1,      E''(θ*)=0,      E'''(θ*)=1 .
```
The derivatives follow by differentiating E², or direct substitution.

For n≥2T, express c_n as the real part of the integral of exp(i(τE(θ)+nθ)); evenness justifies this expression. The phase derivative is bounded below by n−τ≥n/3 for all sufficiently large T. A periodic integration by parts, with no endpoint term, bounds the absolute value by O(τ/(n−τ)²), since E'' is bounded. The sum over n=jT, j≥2, is O(1/T). For n=0 the stationary points of E at 0,π are nondegenerate, giving c_0=O(T^(−1/2)) by cutting out T^(−1/2)-length neighborhoods and integration by parts on the remaining monotonicity intervals.

For n=T analyze τE(θ)+Tθ. At θ* its value τ+Tθ* is 0 modulo 2π by the grid and T being divisible by eight. Write θ=θ*+u T^(−1/3). For each bounded u, the phase minus its stationary value tends uniformly to u³/6: the linear term is (T−τ)u T^(−1/3), E'' vanishes, and the third derivative above is one. Outside a Q T^(−1/3) neighborhood of θ*, the scaled integral tail is O(Q⁻²)+o(1) for fixed Q. Indeed, near θ*, 1+E'(θ) is bounded below by a constant times (θ−θ*)², and E' is monotone on each side near the minimum. Thus the phase derivative at distance Q T^(−1/3) is at least a constant times Q² T^(1/3) minus O(1), and the elementary first derivative integration bound applies on each side. On the remaining compact part of the circle it is bounded below by cT and a direct integration by parts gives O(1/T). The same integration argument controls the cubic limiting tail. Consequently
```
lim T^(1/3) c_T = (1/π) ∫_0^∞ cos(u³/6)du
                = 6^(1/3) Γ(1/3) cos(π/6)/(3π) > 1/24 .
```
The equality is the convergent oscillatory power integral, obtained by substituting u³/6 and, if desired, taking Abel damping to zero; it is the same integral as in the degree-six proof. This yields the asserted positive D at time Θ(T) with all rational-rounding choices uniform.

## 4. Turning signed contrast into probability without changing the background

Let C=F+M. The actual localized return amplitude is
```
A(p) = [ C + (r(p)−1/2) D ] / 2 .
```
Compute the sign of a sufficiently accurate approximation to C using Sections 2 and 3. If it is nonnegative, choose the reflection giving r=(3+p)/4; if it is negative, choose r=(1−p)/4. These two graph choices have **the same F,M,D** because they have the same unsigned layers and clock grid; no circularity occurs. If the approximation error is at most D/16, then in the first case A≥3D/32, derivative dA/dp=D/8, and in the second case A≤−3D/32, derivative −D/8. In both cases the ordinary probability A² is monotone increasing with derivative at least D²/64. At p=1/3,2/3 the gap is thus at least D²/192=Ω(T^(−2/3)).

For a completely uniform rational reduction, let g=1/(100 ceil(T^(1/3))). Compute D to error g²/1000; if its estimate is smaller than 10g, double T by four-layer identity padding with the same adjacent-wire rule and repeat. The uniform asymptotic proves only a bounded initial range needs padding, so T remains polynomial. At a passing T, D≥9g. Compute F and M to error g²/1000 each, which is enough for the sign rule even when the true C is extremely small. Compute the midpoint of the two ideal probability values at p=1/3 and p=2/3 to error g²/100 (the quantities F,M,D are all available to finer precision). Use thresholds below and above this rational midpoint by g²/16. Supply a rational time within g²/10000 of the ideal time. On a 3-regular graph the return probability is 6-Lipschitz in time, since the adjacency has norm at most three. With the preceding gap these rounded thresholds satisfy both promises, and the finite cosine sums and path calculations are polynomial in the specified bit precision. This is a deterministic polynomial-time many-one reduction. It never needs the actual p to construct the graph, thresholds or readout.

PromiseBQP membership follows from standard [sparse Hamiltonian simulation](https://arxiv.org/abs/quant-ph/0508139) with the supplied neighbor circuit made coherent by reversible evaluation. The degree/norm bound is constant, and polynomially many measurements at the same vertex estimate the probability to the inverse-polynomial promise gap.

## 5. Degree at most two

For maximum degree two, a ball of walk radius K about the vertex contains at most 2K+1 vertices. Explore this ball by the given neighbor circuit and compute exact walk moments up to degree K by ordinary sparse transfers. Every such walk from v is contained in the ball, even on exponentially long paths or cycles. Its return amplitude is approximated by the corresponding truncated Taylor sum of exp(−iτ Adj), with error at most ζ using K=O(τ+log(1/ζ)), because the adjacency norm is at most two. Exact rational evaluation (or sufficiently fine rounding) uses polynomial bit length. Squaring the amplitude gives a deterministic additive estimate of the return probability, hence a classical promise decider in the polynomial-time regime. The degree-three result thus closes the degree threshold for this localization and probability model.

Normal replay:
```
python3 theoretical-cryptography/verify_factor_cubic_single_vertex_return.py
```
The companion compares the split signed/unsigned lift moments, explicitly enumerates the broken-cycle sector using both methods, and includes numerical turning-point diagnostics. The asymptotic gap is proved in Section 3, not inferred from those diagnostics.
