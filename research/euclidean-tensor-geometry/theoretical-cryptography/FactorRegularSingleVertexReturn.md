# Localized return probability on regular unweighted graphs is PromiseBQP-complete

The input gives a classical Boolean circuit listing the neighbors in a succinct connected simple bipartite graph, a vertex v, a rational time t≥0 bounded by a polynomial in input length, and rational thresholds a<b with b−a at least inverse-polynomial (or include unary bounds on t and 1/(b−a) in the input). Given the promise that
```
R_G(v,t) = |⟨v|exp(−it Adj(G))|v⟩|²
```
is at most a or at least b, deciding which is PromiseBQP-complete under deterministic polynomial-time many-one reductions even for **6-regular** graphs. The reduction uses a single basis vertex at both ends, with ordinary computational-basis readout and no interferometric phase measurement. From a real quantum circuit with a padded clock of length T, time is Θ(T) and the probability gap is Ω(T^(−2/3)). A 12-regular variant has gap Ω(T^(−1/3)) at the same linear time, without acceptance biasing. For the 6-regular graph, the real return amplitude itself also admits a reduction with gap Ω(T^(−1/3)) without the bias.

This is a restricted-readout refinement, not the general universality of continuous-time quantum walk. [Childs](https://arxiv.org/abs/0806.1972) gives computation with scattering, and [Zschetzsche–Mansuroglu–Molnár–Schuch, §II.3.4](https://arxiv.org/html/2512.03681v1#S2.SS3.SSS4) discuss even single-vertex initialization for a quantum-walk problem whose readout is not restricted to the probability of that original vertex. [Janzing and Wocjan](https://arxiv.org/abs/quant-ph/0610235) develop the signed clock and double cover used below for differences of path counts and small differences of classical walk probabilities. [Wocjan, arXiv:2605.11228](https://arxiv.org/abs/2605.11228) uses a return-amplitude Hadamard test in a different hidden-graph task; his [September 2026 seminar abstract](https://www.cft.edu.pl/nauka/seminaria/identifying-hidden-graphs-with-quantum-walks-from-bqp-completeness-to-an-exponential-separation/) also describes BQP-complete clock identification by interferometric return amplitude. Neither cite specifies the regular single-vertex probability-only theorem stated here. Here the characteristic new steps are exact removal of the symmetric sector at chosen real-time sampling points, a linear-time clock response, and probability-only local readout. The input is a supplied circuit, not an unknown graph oracle, and this promise completeness does not resolve P versus BQP.

## 1. A regular signed quantum clock

Start from a real quantum circuit C deciding a standard PromiseBQP instance, compiled to H and signed permutations (e.g. Toffoli and X). The [universality of Hadamard and Toffoli](https://arxiv.org/abs/quant-ph/0301040), or standard realification followed by this universal basis, justifies this source restriction. Write p for its acceptance probability, with YES p≥2/3 and NO p≤1/3. In this section denote the acceptance probability of whichever circuit is to be encoded by r. Use r=p for amplitude or the 12-regular variant, and r=(3+p)/4 for the 6-regular probability variant. This affine bias is realized coherently: prepare two fair auxiliary qubits with H, compute into a fresh output bit the OR of the old output and the event that the two fair bits are not both zero, and keep the input registers. The event and OR have constant-size reversible classical circuits. On measurement the underlying basis probabilities give exactly (3+p)/4. Nothing is postselected.

Add one separate catalyst qubit. Replace each signed permutation gate in the circuit by its tensor product with H on the catalyst, and leave H gates on their original wire. The resulting unitary is the source unitary tensored with a power of H on the catalyst. Every gate in this list has exactly two nonzero entries per row and column, each ±1/√2. Denote the modified circuit unitary by B. Follow its gate list by two gates (−Z on the output tensored with H on the catalyst, then H on the catalyst), and finally by the inverse list for B. The total monodromy is
```
V = B†(−Z_out⊗I_cat)B,
```
a real Hermitian unitary with eigenvalues ±1. In the all-zero initial basis vector the weight of its +1 eigenspace is r. The catalyst is independent at the point of reading the output before B†. Prepend identity pairs H_j H_j for every data and catalyst wire to enforce graph connectivity; pad by more identity pairs so the total length T is a power of two with T≥4. These changes do not affect V. In the hardness reduction we can also pad the total number of data bits with idle wires to be at least the source description length (and add the identity pairs on them), if the polynomial time bound is desired in the number of vertex-label bits alone.

Write the chronological gate list U_0,…,U_(T−1). The forward clock unitary and signed adjacency are
```
W = Σ_j |j+1 mod T⟩⟨j|⊗U_j,           A = √2(W+W†).
```
Each vertex (clock j, basis label z) has two distinct neighbors at clock j+1 and two at j−1, with signed edge entries ±1. There are no loops or repeated edges. Conjugating by the clock-block diagonal unitary with block U_(j−1)…U_0 at clock j makes all forward edges identity except the wrap, where they act by V. In the ±1 eigenspaces of V, the clock eigenangles are (2πk+φ_±)/T, where φ_+=0 and φ_−=π, with equal local weight 1/T for each clock mode. The conjugation fixes clock zero. Thus at the initial vertex v=(0,0), with s=2√2 τ,
```
g_±(s) = (1/T) Σ_(k=0)^(T−1) exp(i s cos((2πk+φ_±)/T)),
⟨v|exp(−iτ A)|v⟩ = r g_+(s)+(1−r)g_−(s).              (1)
```
Both g_± are real since pairing k and k+T/2 negates the cosine in the exponent.

## 2. An unweighted graph with cancellation at one vertex

Introduce two bits d and c (the deck sheet and a coin). Within equal c, lift every signed edge of A to an edge keeping d unchanged for +1 and flipping d for −1. In addition, at each original vertex and deck value, add both edges that flip c, one with the same d and one with d flipped. Let S be the resulting 0–1 adjacency matrix. Each vertex has 4+2=6 distinct neighbors; clock edges change the clock and coin edges keep the clock, so there are no overlaps. The bipartition is parity of the clock plus c modulo two.

The unsigned support of the signed clock is connected: through the initial sequence of identity pairs one can move from any basis label to any other from the initial clock to the final clock of this sequence (each individual H permits either bit value). Traversing a suitable reverse path with unchanged bits returns to the original clock with the desired label. Every vertex elsewhere reaches a clock-zero vertex by stepping backward along some available nonzero edge at every earlier layer. A Hadamard layer contains a K₂,₂ with product of the four edge signs negative. A path to that cycle, then around it and back, interchanges the deck sheets, so the deck lift of the connected support is connected as well. The coin edges then connect the two c copies. A Boolean circuit listing neighbors is built from the explicitly supplied gate list and bit labels in deterministic polynomial time; the label space is binary since T is a power of two. This is not a black-box construction.

After an abstract change of basis on d to the X eigenbasis, the deck-even and deck-odd parts of S are
```
S_+ = |A|_entrywise⊗I_c + 2 I⊗X_c,
S_− = A⊗I_c.
```
The decomposition follows edge by edge; the coin adjacency acts by (I_d+X_d)⊗X_c. The two terms in S_+ commute. At a single ordinary vertex w=(v,0,0), the diagonal amplitude is therefore
```
⟨w|exp(−iτ S)|w⟩
  = (1/2)⟨v|exp(−iτ|A|_entrywise)|v⟩ cos(2τ)
    + (1/2)[r g_+(s)+(1−r)g_−(s)].
```
For τ=(2k+1)π/4, the first term is exactly zero, regardless of the unknown diagonal amplitude in its sector. This is a cancellation in the return amplitude even though the physical input is only one vertex, not a superposition prepared in the odd sector.

## 3. A linear-time choice with separated response

Choose k so that τ=(2k+1)π/4 is within a fixed constant of T/(2√2), requiring only fixed absolute precision in determining the nearest odd grid location. Thus s=T+O(1), uniformly in T. Define
```
D(s)=g_+(s)−g_−(s),       M(s)=(g_+(s)+g_−(s))/2.
```
For these times,
```
D(s)=c_* T^(−1/3)+o(T^(−1/3)) with c_*>1/6,        M(s)=O(T^(−1/2)).  (2)
```
Here is the analytic proof, including the uniformity under rounding s by O(1).

Expand e^(is cos θ) in Fourier series using exp((is/2)e^(iθ))exp((is/2)e^(−iθ)). Its coefficient at integer n is i^n J_n(s), where J_(−n)=(−1)^n J_n and for n≥0
```
J_n(s)=Σ_(h≥0) (−1)^h (s/2)^(n+2h)/(h!(n+h)!).
```
The expansion converges absolutely. The finite averages in (1) keep only multiples of T and introduce a factor (−1)^j at multiple jT in the − sector. Because 4 divides T, this gives
```
D(s)=4 Σ_(j≥1, j odd) J_(jT)(s),   M(s)=J_0(s)+2 Σ_(j≥2, j even) J_(jT)(s).
```
All terms with j≥2 have an exponentially small total. In fact the series gives
```
|J_n(s)| ≤ (|s|/2)^n/n! · exp(s²/[4(n+1)]).
```
For T large, |s|≤6T/5. At n≥2T, use n!≥(n/e)^n and e<3; the first factor is at most (9/10)^n and the second at most exp(9n/100)≤(100/91)^n. The resulting geometric bound (90/91)^n controls the entire tail.

For integer n the same power-series expansion with the sine phase gives
```
J_n(s)=(1/π)∫_0^π cos(nθ−s sin θ)dθ.
```
For J_0(s), equivalently use the cosine phase, cut off intervals of length s^(−1/2) at 0 and π, and integrate by parts on the two remaining monotonicity intervals for the phase derivative. Both the removed intervals and the two integral bounds are O(s^(−1/2)). The elementary inequality in use is that `|∫_a^b exp(iφ(θ))dθ|≤3/min|φ'|` if φ' is monotone and does not vanish, obtained by one integration by parts.

For J_T(T+e), where |e|≤C for a fixed C, use φ=T(θ−sin θ)−e sin θ. On 0≤θ≤Q T^(−1/3), the substitution θ=u T^(−1/3) makes the phase tend uniformly to u³/6 for each fixed Q, uniformly over |e|≤C. On the remaining interval φ' is increasing and at its starting point has size at least (2/π²)Q²T^(1/3)−C; hence the scaled tail of the integral is O(Q^(−2)). The limiting integral has the same tail control by integration by parts. Consequently, uniformly over bounded e,
```
lim T^(1/3) J_T(T+e)
 = (1/π)∫_0^∞ cos(u³/6)du
 = (6^(1/3)/(3π)) Γ(1/3) cos(π/6).
```
For the last equality substitute u³/6 and use the standard Fourier integral of a power on the half-line (also obtained by adding an exponential damping and taking it to zero). This number is >1/24, since Γ(1/3)>3/e>1, 6^(1/3)>1, π<4 and cos(π/6)>1/2. Thus c_* is four times this limit, proving (2). These are asymptotic proofs, not assertions based on numeric plots.

## 4. From amplitude to ordinary return probability

At the chosen time define A_r=(M+(r−1/2)D)/2, the real amplitude in (1) after the circuit-independent cancellation. Then dA_r/dr = D/2. For the unmodified case r=p this immediately gives an inverse-polynomial gap in real amplitude, with p=1/3 versus p=2/3 separated by D/6.

For probability on the 6-regular graph use r=(3+p)/4. From (2), for all sufficiently large T we have D>0 and |M|≤D/8. Since r≥3/4, A_r≥D/16 and dA_r/dp=D/8. Hence the return probability A_r² is increasing in p, and its derivative in p is at least D²/64. The values at p=1/3 and p=2/3 are separated by at least D²/192=Ω(T^(−2/3)).

For the 12-regular alternative use r=p. Replace each vertex by two twins and each edge by all four edges between the respective pairs, so the adjacency becomes S⊗J₂, with J₂ the 2×2 all-ones matrix. Simplicity, connectivity, and bipartiteness are preserved, and degree doubles. At the same localized input and return vertex with one extra fixed twin bit, the return amplitude at time τ/2 is (1+A_p)/2: the twin-even sector evolves with 2S, and the twin-odd sector is stationary. Since |A_p|≤1/2, the return probability (1+A_p)²/4 has derivative in p at least D/8. The resulting gap is at least D/24, so no acceptance-bias circuit is needed.

### Rational time and thresholds

For example, take the rational g_T=1/(100⌈T^(1/3)⌉) and compute approximations to D and M to absolute accuracy g_T/100, by the finite trigonometric sums. If the approximations do not satisfy D_est≥10g_T and 10|M_est|≤D_est, pad to twice T by identity pairs and repeat. By (2) all sufficiently large T pass, so this is a uniform deterministic polynomial-time procedure with T within a constant factor of the unpadded size. For a passing T, D≥9g_T and |M|≤D/8. The finite sums contain T terms whose arguments have magnitude O(T); approximating π, √2, and the trigonometric functions to the needed inverse-polynomial absolute precision is deterministic polynomial time by elementary range reduction and convergent series. The noisy comparison here uses computed rational approximations to the sums at the *ideal* grid point; there is no test using the unknown acceptance probability of C.

Specify a rational time within g_T²/10000 of τ for degree six (of τ/2 for degree twelve). Return probability on a graph of degree d is 2d-Lipschitz in t: its amplitude is d-Lipschitz by the spectral theorem, and squaring absolute values changes by at most twice the change in amplitude. Thus the timing perturbation changes either return probability by at most 24g_T²/10000. Compute the midpoint of the two ideal cutoff probabilities (p=1/3 and p=2/3) to absolute error g_T²/100, still using only the finite sums; use thresholds at this rational midpoint plus and minus g_T²/16. The gap proofs above and D≥9g_T ensure both promises are met with slack. In the degree-twelve construction the threshold separation can instead be taken proportional to g_T with the same argument. This supplies a deterministic many-one reduction with rational binary data and certified inverse-polynomial separation, even though the auxiliary ideal grid uses π. No judgment depends on detecting exact equality with a trigonometric value.

Membership in PromiseBQP is the standard sparse-Hamiltonian simulation of exp(−it Adj(G)) using coherent neighbor access implemented reversibly from the supplied circuit [Berry–Ahokas–Cleve–Sanders](https://arxiv.org/abs/quant-ph/0508139). Sparsity is constant, the norm is at most the graph degree, and both the time and required inverse additive error are polynomial; measuring the basis and repeating estimates the return probability within the promise gap. There is no assumption that the one-particle evolution is a classical stochastic matrix. In particular the analogous continuous-time Markov return (generated by minus the graph Laplacian) can be estimated additively in BPP by sampling a Poissonized simple random walk. The proof neither gives an unconditional classical computational lower bound nor claims that PromiseBQP and ordinary total-language BQP coincide.

Normal replay:
```
python3 theoretical-cryptography/verify_factor_regular_single_vertex_return.py
```
The verifier checks the integer graph constraints, exact scaled even moments of the gauged and lifted blocks, the vertex/twin relation, and numerical elementary response tests for a finite set of clock lengths. The general gap is proved in §3, not inferred from the finite numerical samples.
