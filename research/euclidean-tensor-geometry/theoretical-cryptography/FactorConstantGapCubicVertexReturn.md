# A constant additive gap for single-vertex return on unweighted cubic graphs

**Theorem.** Given a finite graph by a Boolean neighbor circuit, a designated vertex v, a nonnegative rational evolution time t with an integer upper bound written in unary, and rational thresholds separated by at least 1/100000, deciding which threshold bounds
```
|⟨v| exp(−it A_G) |v⟩|²
```
is PromiseBQP-complete. The reduction uses only simple, connected, unweighted, bipartite 3-regular graphs of girth exactly eight. It takes t=Θ(T) for a program of T Hadamard-with-sign steps (including wire-coverage padding), and obtains a threshold separation of at least 1/100000. The marked vertex also has degree three. No oracle beyond the supplied explicit classical description is used. The graph may have exponentially many vertices in that description.

The result complements [the linear-time, inverse-polynomial-gap 3-regular construction](./FactorCubicSingleVertexReturn.md); it does not simply amplify the measurement in that graph. A different clock with endpoint-localized zero mode, an odd mirror fold and a ninefold cubic completion makes the signal constant. The quantum measurement is the ordinary probability to find **the same basis vertex** after one evolution, not a controlled-evolution amplitude test. A deterministic polynomial-time decision procedure on the above promised inputs would imply P=BQP for total languages. We prove no unconditional separation and no assertion that all PromiseBQP collapses follow in the reverse direction from equality of total-language classes.

## 1. An unweighted clock, with a scalar model only for analysis

Write a real bounded-error quantum circuit with initialized work wires and measured output bit as a sequence of T gates of the form H_j D_j, where H_j is a single-wire Hadamard and D_j is a diagonal ±1 circuit with an efficiently computable sign. Toffoli is H–CCZ–H and NOT is H–Z–H; a diagonal sign by itself is the product of H D and H on a chosen wire in that order. [Aharonov's universality theorem](https://arxiv.org/abs/quant-ph/0301040) supplies the real gate set for a polynomial-time reduction from any PromiseBQP computation. Amplify the original computation before compiling into real gates if necessary, so the compiled circuit still has acceptance at most 1/3 or at least 2/3 as promised. Make every wire the target of some H_j by adding canceling H pairs. Encode the classical input in the gate list so that the initial computational basis state is x₀=0 on all work wires. Include three more wires for the end test: two fair bits prepared by H acts and a separate readout wire r also prepared in |+⟩. They are not otherwise used in computing the program acceptance p.

The left half of the scalar clock has these positive edge weights, in order:
```
m copies of [1,√2,1,1,1,√2], then [1,1],
then T copies of [√2,1,1], then [1],
m = 4 + ceil(log₄(T+1)),   k = 6m+3T+3.
```
Its k edges are w_0,…,w_{k−1}. The full scalar path has 2k edges, the reflected weights w_{2k−1−j}=w_j, and vertices 0,…,2k. Call its adjacency matrix J. The clock has an odd number of vertices, including the fixed center k.

The weights are not physical weighted edges. On the left endpoint barrier (the first m six-edge blocks), realize each block as an identity edge between singleton positions, then two disjoint parallel paths of length five with the same singleton endpoints. All edges have weight 1. At each of the four internal positions between those two endpoints there are two twin-path vertices. Reflection exchanging the two parallel paths, for each work label separately, confines a singleton source to the equally weighted twin coordinates. The compressed weights in this subspace are precisely the displayed six-edge block. After the barrier, the prefix [1,1] and every weight-one step other than the last are identity matchings on the work labels. Each bulk weight √2 corresponds instead to the signed bipartite edge block √2 H_j D_j: it gives exactly two incident edges per work vertex on either side, each of sign ±1. The physical central edge block is defined next.

## 2. Fold at an involution, then remove the signs

On the work space let
```
V_σ = σ X_r D,       σ∈{−1,+1},
D(x) = −1 if the program output is 0 and both fair bits are 1, and +1 otherwise.
```
The permutation part flips r, so each orbit is a pair {x,x′}, and the diagonal sign is the same on both entries. V_σ is a real symmetric involution with no fixed basis labels. For each such pair take a single middle vertex, labeled by the member x with r=0. From the preceding layer connect x to this vertex with sign +1, and x′ to it with sign σ D(x). These two edges have magnitude one, replacing the last scalar step. This specifies the entire signed half graph.

To verify the fold, first replace barrier twins by their symmetric coordinates. On the unfolded clock j=0,…,2k attach a work space at every j and transfer by the left-half gate list on the first k edges, with I on the last one. On the first edge after k transfer by V_σ, and on each remaining edge use the inverse of its reflected left gate. Each transfer block is multiplied by the appropriate scalar weight. This unfolded Hamiltonian commutes with the involution that exchanges levels j and 2k−j by the identity off the middle, and acts by V_σ at level k. In the even subspace the pair of distant clock copies is normalized by 1/√2. At the center an even vector in a paired work orbit is (|x⟩+σ D(x)|x′⟩)/√2. The factor √2 from the two adjacent clock edges cancels the 1/√2 in that work vector, giving exactly the two signed edges above since w_{k−1}=1.

On the unfolded path, a block-diagonal change of basis by accumulated gate products transforms the Hamiltonian to J⊗I. There is no consistency constraint for this change on a path. If P is the original forward program including padding and end-test preparation, the accumulated gate product through the far endpoint is PᵀV_σP. Write
```
a(t)=(exp(−itJ))_{0,0},     b(t)=(exp(−itJ))_{2k,0},
q=⟨x₀|Pᵀ V_+ P|x₀⟩=1−2(1−p)/4=(1+p)/2.
```
Both endpoint levels have the same adjacency parity, so a(t), b(t) are real. Reflection makes the two endpoint self amplitudes equal; restricting to the normalized even source yields signed half-graph return amplitude a(t)+σ b(t) q. This includes the signed source barrier exactly, without any approximate edge simulation.

Now remove signs by the ordinary two-sheeted cover. A + edge connects equal sheets and a − edge connects opposite sheets. Its even sheet block is the unsigned half adjacency; its odd block is the signed half adjacency. Start at the one vertex (v,0) in the actual unweighted graph. The resulting amplitude is
```
( c(t) + a(t) + σ b(t) q ) / 2,
```
with c(t) the ordinary return amplitude on the unsigned half graph. There is no superposition preparation requirement in the reduction.

**Classical computation of c(t).** By the same middle fold, in the unsigned graph the end involution is simply X_r. Conjugate all wires into the X basis: the unsigned gate blocks √2 |H_j D_j| (absolute value entrywise) become 2P_{+,j}, simultaneously diagonal; an identity matching remains identity. In each X-label sector the unfolded barrier and present edges are scalar, and the transition on every occurrence of H_j vanishes if that wire's X eigenvalue is −1. If the first absent step in the half clock occurs at edge j, the source lives on the corresponding prefix path and the center is unreachable. In the full unfolded problem the two endpoint prefix components then give equal self and zero cross amplitude, so the source return in the folded sector is just the prefix self amplitude. If no step is absent, all wire signs used by a gate are +1; this includes r, so the central transition is +1 with scalar weight 1. The sector then gives self plus transfer on the folded scalar path with bulk √2 changed to 2. The computational-basis x₀ has uniform independent X-label weights. There are at most T+1 possibilities for the first missing occurrence (plus the no-missing case, counted within this bound), each with an exactly computable dyadic weight by counting distinct earlier tested wire signs. Thus c(t) is a polynomial-size convex combination of computable scalar amplitudes and is real. Absolute edge signs from D_j and from the middle never enter this computation.

## 3. The scalar zero mode and base graph

Because J is a path with 2k+1 vertices and positive weights, its zero eigenspace is one-dimensional. A nonnormalized zero vector z has z_0=1, z_{2i+1}=0 and recurrence
```
z_{2i+2}=−(w_{2i}/w_{2i+1}) z_{2i}.
```
In each successive six-edge barrier block, the even-site magnitude relative to its first vertex is 1, 1/√2, 1/√2, 1/2. Thus on sites strictly before the left barrier's end the sum of squared entries is (8/3)(1−4^(−m)). The reflected right barrier has the same norm because uniqueness of the zero vector makes it a reflection eigenvector, hence |z_{2k}|=1. The left half's later Hadamard edges alternate parity (they occur every third edge). So until the center the ratio of products of their weights on opposite parities stays in [1/√2,√2]. By reflection every one of the at most 6T+7 middle sites has squared value at most 2·4^(−m). It follows that
```
||z||² ≤ 16/3 + (12T+14)4^(−m) < 6,
| (projection to ker J)_{2k,0} | = 1/||z||² > 1/6.
```

For an inverse polynomial gap from zero, order even then odd vertices and write J=[[0,B],[Bᵀ,0]] with B of size (k+1)×k. The first k rows of B are a lower bidiagonal matrix C with diagonal w_{2i}, subdiagonal w_{2i−1} for i=1,…,k−1. For i≥j each inverse entry is a signed product of w_odd/w_even along a contiguous paired interval, times 1/w_{2j}. In the left barrier the ratio of strong factors is at most 2^m. In the right barrier every strong factor lies on an even edge (reflection reverses the edge parity), so it cannot increase the product. Each of the two bulk halves contributes at most √2 because its strong edges alternate parity. For a column j in left barrier block h=⌊j/3⌋, there remain at most 2(m−h) strong factors from that barrier, so every entry in that column has magnitude at most 2·2^(m−h). Columns j≥3m omit the left barrier and every entry in them has magnitude at most 2. Count at most k entries per column and three columns per left barrier block:
```
||C⁻¹||_F² ≤ 4k² + 4k·3 Σ_(h=0)^(m−1) 4^(m−h)
           ≤ 4k² + 16k 4^m < (80k)².
```
The final inequality uses 4^m≤1024(T+1) and k≥3(T+1). This finer Frobenius bound, rather than using the maximal entry in all columns, is what keeps the evolution time linear. The least singular value of B is no smaller than that of C. All nonzero eigenvalues of J therefore have absolute size at least 1/(80k).

The signed double cover obtained so far has no loops or multiple edges; each edge runs between successive levels including at the center, so it is bipartite. The diamond endpoints have at most three incident edges, twins have two, each bulk Hadamard incidence has one other identity neighbor, and the last middle vertices have two incident edges. Thus maximum degree three is valid, and is attained. A barrier is attached at just one vertex per work label and sheet to the other layers, and inside each such barrier the only elementary cycles are the individual length-ten diamonds. Delete the barriers when considering any shorter cycle. On the Hadamard layers the signed K₂,₂ on each pair of source/target labels has sign product −1; its two-sheeted lift is one simple 8-cycle, not two 4-cycles. A cycle lying within a single non-identity edge block can therefore only be such an 8-cycle (the middle alone consists of stars). If it uses more than one non-identity block, its span crosses the two identity matchings between any two consecutive such blocks, as well as both non-identity blocks, and must traverse each of these at least twice. Its length is then at least eight. For justification of this dichotomy, a connected path of the identity matchings alone has only one vertex in each visited layer and cannot join distinct vertices of a non-identity block, so no simple cycle runs out and back along just that chain. Girth is exactly eight.

Every vertex in the bulk can reach a copy of a work label at the source layer by reversing identity and nonzero gate edges. To connect two source labels differing on one wire, go to an H gate on that wire, use a two-edge passage in its underlying K₂,₂ to toggle the wire, then retrace the route at the modified label. Routes to that H gate may be chosen never to change any wire: each Hadamard has a nonzero diagonal. Sheet changes on return are immaterial since any source can also change its sheet via a traversal of a negative-sign projected 4-cycle based at a Hadamard and the route there and back. This proves connectedness of the lift. Twin-path and center vertices always reach a singleton layer, so none are omitted.

## 4. Ninefold completion to degree exactly three

Use three distinct one-dimensional subspaces A,B,C of F₃², for example spans of (1,0),(0,1),(1,1); let D₀ denote its unused fourth direction. Start with nine copies of the simple subcubic graph above, labeled by z∈F₃². For each base vertex v of even level with one missing edge use a port of direction A; if it is missing two edges use both A and B. For each base vertex of odd level with a missing edge use C. Only the initial singleton layer has degree one, so no odd vertex needs two ports. For every such port of direction L and each coset of L, add a new hub and connect it to all three copies (v,z) with z in that coset. This completes every original vertex to degree three. Hubs themselves have degree three; color them opposite to v. The actual measured vertex is the original source (including its specified sheet) in copy 0.

The new graph is connected because each base copy is connected and the two ports A,B at the marked vertex generate arbitrary changes of its copy label. It is simple and bipartite. To check its girth, contract a two-edge traversal through a hub into a nonzero displacement of the copy coordinate in that port's direction, with no change of the base vertex. A base edge changes only the base vertex. A cycle of length four or six cannot have zero hubs, by the previous girth proof, or just one hub, by its nonzero displacement. With two hubs the displacements must be negatives of each other and hence use the same direction. There can be at most two base edges, so the two participating base vertices coincide or are adjacent (the base projection is closed). At adjacent vertices the direction sets are disjoint; at a common vertex both hubs would lie in the same coset in that direction and be the very same hub. With three hubs there are no base moves. At one vertex there are at most two independent directions; three nonzero moves using both cannot sum to zero, and using only one forces a repeated hub. This excludes all shorter cycles. Each base copy still contains its length-eight cycle.

### The exactly computable scalar sectors

Translate the copy index by F₃², simultaneously translating the hub cosets. For each character χ of F₃², the normalized character vector on the nine copies has weight 1/9 in the squared overlap with the marked copy. A direction-L hub contributes to this character space exactly when χ is trivial on L (the characters of the coset space); then the incidence between a vertex and its hub block is √3. Thus the χ-sector consists of the base graph and an added pendant leaf of weight √3 at each port where χ is trivial on the direction. This statement is an exact unitary change of basis. For example, choosing the same conjugation convention in the character vector on copies and on cosets, summing the three copy amplitudes on a coset multiplies their normalized magnitude by √3. No phase remains at a surviving incidence.

Leaf availability is independent of sheet, work label and, within each barrier diamond, the corresponding choice of rail. The sheet-even/odd splitting and the rail-symmetry compression therefore still apply. Use the same mirror unfold as in Section 2, now with the attached leaves reflected as well, each having its attachment's work basis. A center leaf, when present, sits at a fixed position of the reflection and carries V_σ just like its center attachment; projection to the even work vector at both vertices preserves its √3 edge. Then the same change of basis along the original path also transforms each leaf by its attachment's accumulated gate, leaving identity on the leaf's incidence. Therefore the signed block in character χ has amplitude a_χ(t)+σ b_χ(t)q, where a_χ,b_χ are the original endpoint self and transfer entries of the scalar full path J_χ obtained by adjoining its (mirrored) weighted leaves. These entries are still real by bipartiteness and the same parity of the endpoints. The unsigned block amplitude c_χ(t) is computed by the previous first-missing-step grouping with these leaves attached: the source component in the cut case is the prefix with its own leaves, while the no-cut case is a fully decorated scalar path with bulk √2 changed to 2. All underlying scalar matrices have polynomial size. Denote averages over the nine characters by ā,b̄,c̄. The amplitude at the **single measured vertex in the actual 3-regular graph** is
```
(c̄(t) + ā(t) + σ b̄(t) q) / 2.
```
The formula averages amplitudes, not probabilities: each invariant orthogonal sector contributes its spectral weight to the same-vertex matrix element.

### The averaged transfer is still bounded below at a searchable time

In five of the nine character sectors (the trivial character and the two nontrivial characters for each of kernels A,B), the clock source has an attached leaf ℓ, and J_χ|ℓ⟩=√3 |0⟩. Thus
```
| W⁻¹∫₀^W b_χ(t) dt | ≤ 2/(√3 W).
```
Indeed integrate d[exp(−itJ_χ)]/dt=−i exp(−itJ_χ)J_χ against the endpoint and |ℓ⟩, then apply the unitary norm bound. This argument needs no gap in these five sectors.

The remaining four sectors have no endpoint leaf: the two with kernel D₀ have no leaves anywhere; the two with kernel C have leaves only at odd clock sites. For the latter, their bipartite off-diagonal block B_χ is obtained from B by adding an even-color row for each leaf. Its columns are exactly the k original odd clock sites. Consequently its least singular value is at least that of B. The zero projection on the even side is I−B_χ(B_χᵀB_χ)⁻¹B_χᵀ. Its far-to-near entry equals
```
−w₀ w_(2k−1) ((B_χᵀ B_χ)⁻¹)_(k−1,0).
```
Here B_χᵀB_χ is positive definite tridiagonal with positive adjacent off-diagonal entries (adding the leaves adds only diagonal terms). The indicated inverse entry has sign (−1)^(k−1) by the endpoint cofactor: its numerator, apart from that sign, is the product of all positive off-diagonal entries. Thus the zero transfer projection has sign (−1)^k, exactly the common sign in the two undeformed sectors. Cancellation of their zero-mode contributions is impossible. In each of these four sectors the time average differs from its zero contribution by at most 160k/W, from the spectral theorem and Cauchy–Schwarz sum of absolute endpoint spectral weights at most 1.

Put W=576·80k, an integer O(T). Averaging across sectors gives
```
| W⁻¹∫₀^W b̄(t) dt | > (2/9)(1/6)−1/288 = 1/27−1/288.
```
For the absolute error use at most 1/288 in each of the four no-source-leaf sectors and at most 2/(√3 W)≤1/288 in each of the other five. Each J_χ has norm less than 6 (bound its absolute row sum using the two path edges and optional attached leaves), so b̄ is 6-Lipschitz. Search the rational grid at step 1/4096 in [0,W], estimating b̄ to error at most 1/4096. Since 1/27−1/288−7/4096>1/32, there is a grid point with computed magnitude at least 1/32. Take any such point; it has |b̄|≥1/32−1/4096>1/40. In fact it has t>k/(12e): the endpoints of each J_χ are at distance 2k even with leaves attached, and at t≤k/(12e) the exponential series for their transfer has no term of order below 2k and is bounded by Σ_(n≥2k)(6et/n)^n≤Σ_(n≥2k)4^(−n)<1/40. Thus the reduction takes t=Θ(T).

All scalar amplitudes used above admit direct rational bit-polynomial estimation. Approximate the square roots within O(ε/(t+1)) and telescope the unitary difference by the Duhamel bound t||ΔJ||; dyadic precision O(log(t+1)+log(1/ε)) suffices. For example one may exponentiate a rational matrix −itJ by first scaling it to norm≤1, computing a truncated Taylor series with error reserved for O(log(t+1)) successive squaring steps, and rounding intermediate entries. At most O(log(t+1)+log(1/ε)+log k) bits past the binary point and a polynomial number of scalar operations suffice: the matrices being approximated are unitary, so at every step errors grow by at most a factor 3 provided they stay below 1/4, and rounding entrywise accumulates at most dimension times the entry error. This covers all searched times and all prefix/whole scalar matrices above, whose norms are bounded by an absolute constant.

## 5. Thresholds and complexity

At the selected time abbreviate α=ā+c̄ and b=b̄(t). Choose σ so that σb has the same sign as a constant-accuracy approximation to α, estimating α to error 1/4096 and using the known correct sign of b. If the sign is wrong, |α|≤1/4096. In all cases σbα≥−b²/4 since |b|≥1/40. For q∈[1/2,1], the squared amplitude F(q)=(α+σbq)²/4 has
```
F′(q)=(σbα+b²q)/2 ≥ b²/8 ≥ 1/12800.
```
The original two acceptance cases give q≤2/3 or q≥5/6. Their separation in F is therefore at least 1/76800. Choose a rational **upper** approximation to F(2/3) and a rational **lower** approximation to F(5/6), each within 2^(−20). The induced promised threshold separation exceeds 1/100000.

The neighbor circuit reads the clock/rail position, work label, sheet bit, and copy or hub label. A base edge evaluation uses one H step's sign (or the end-test sign); a hub's neighbors are its three coset labels. A base copy vertex's ports depend only on its original degree and clock parity. These data fit a polynomial-size Boolean circuit even when the full adjacency list is exponential. Address validity can be incorporated in this circuit; unused basis addresses can be simulated as isolated vertices outside the described graph. The unary budget preserves polynomial-time sparse-Hamiltonian simulation in the general promised problem. A circuit can simulate the evolution to small constant operator-norm error via [standard sparse-Hamiltonian simulation](https://arxiv.org/abs/quant-ph/0508139) and measure equality to the start vertex; taking sufficiently many (constant in the input size) samples distinguishes the promised thresholds. This yields PromiseBQP membership, and the reduction from the real gate sequence proves hardness.

## 6. Scope versus prior work and checks

[Childs](https://arxiv.org/abs/0806.1972) already achieves quantum-universal computation via unweighted low-degree graphs using scattering, with different preparation and readout. [Janzing–Wocjan](https://arxiv.org/abs/quant-ph/0610235) encode computation in a difference of classical path counts or a suitably rescaled difference of diffusion probabilities. [Cifuentes et al.](https://doi.org/10.1103/g5x4-jcsz) address constant-precision complexity of the more general sparse-matrix exponential entry problem (preprint [arXiv:2410.13937](https://arxiv.org/abs/2410.13937)). [Wocjan's 2026 seminar](https://www.cft.edu.pl/nauka/seminaria/identifying-hidden-graphs-with-quantum-walks-from-bqp-completeness-to-an-exponential-separation/) describes a return-amplitude interferometric readout, and [the related preprint](https://arxiv.org/abs/2605.11228) studies hidden-graph oracle identification. These are relevant comparisons, not claims of priority clearance. Here the new scope relative to our first linear-time 3-regular proof is the **constant absolute probability gap at the same linear-time scale**, obtained with a different graph and no turning-point approximation.

Normal replay from the enclosing research directory:
```
python3 theoretical-cryptography/verify_factor_constant_gap_vertex_return.py
```
The checks use small explicit unweighted lifts, exact integer graph moments with independent rational-algebraic clock moments, sparse component grouping, exact zero-vector/gap-certificate inequalities, the nine Fourier blocks, and 3-regular lift graph checks. They test the finite constructions and are not used to infer asymptotic hardness.
