# Square Bell checks: easy uniformity and pointwise readout, hard spectral optimization

Take one standard product-magic source on m supplied Bell pairs, with m independent signed commuting Bell-type checks (one check per pair in count, not necessarily in support). Exact uniformity is decidable in deterministic polynomial time, and a nonuniform instance has an explicitly findable nonzero Fourier character. When the checks are uniform the square affine sampler is necessarily triangular after a known row reduction and site order.

The cost of finding the **largest** nonconstant coefficient, or even evaluating the global collision, is different. We give a square subfamily with a single directed cycle and exactly specified exponentially small maximum relative probability deviation. Each pointwise syndrome probability is evaluable in polynomial bit time. Nevertheless finding a largest-magnitude nonconstant Fourier coefficient is NP-hard, and exact scaled chi-squared collision is #P-hard. This is a separation of structural computation tasks: on precisely this hard-spectral subfamily, we also give a deterministic constant-gap algorithm for arbitrary supplied Pauli observables.

## 1. The uniform square case is an acyclicity test

On each pair use signed word H(x,z)=(XX)^x(ZZ)^z. On the standard source its moments for I,X,Z,Y labels are respectively 1,0,+1/2,−1/2, where the Y label is the actual signed word −YY. Represent the m supplied generators by two binary m×m matrices A_X and A_Z (generators are rows; pair sites are columns). In the check-group Fourier coordinates a row vector u specifies physical labels x=u^T A_X, z=u^T A_Z. Overall generator signs only translate the syndrome.

If A_X is singular, find a nonzero u with x=0 by elimination; its independent-group word is not the identity and contains no X-only pair label. It is therefore a nonzero syndrome character. If A_X is invertible, change check basis to put A_X=I and A_Z=C. This is a known invertible linear relabelling of the output syndrome and characters (with signs tracked as usual). Include a directed arc i→j iff C_ij=1, including loops. A Fourier coefficient can be nonzero at nonzero u iff the induced directed subgraph on S=supp(u) has odd selected indegree at every vertex of S, since z_j is the parity of incoming selected arcs. Such a nonempty induced subgraph must contain a directed cycle.

Conversely the vertices of a shortest directed cycle induce only the consecutive cycle arcs (a loop is its own cycle). An additional arc between these vertices other than the consecutive one would give a shorter directed cycle by following the original directed path back to its origin. Each selected vertex therefore has indegree one on that set, and gives a nonzero Fourier witness. Thus uniformity holds exactly when A_X is invertible and the directed graph on C is acyclic. This gives a deterministic polynomial-bit-time algorithm to recognize uniformity and find a witness otherwise, by elimination and shortest directed-cycle search. It is not a weighted optimization of the chosen witness, whose support outside the cycle can matter.

This also classifies the square case of the [uniform Bell condition](FactorUniformBellReadout.md) more explicitly. With Bell outcomes (a_i,b_i)=(1+s_i,r_i s_i) and latent r_i fair, the row-reduced syndrome equations have the form s=t+C(r⊙s). Here t is an explicitly shifted syndrome. Acyclicity of C puts this system in triangular order (reverse topological order for the arc convention above). Its normalized diagonal readout consists exactly of the known stochastic affine recursions z_i=r_i s_i, s_i affine in previously generated z_j. Exact uniformity and finding any nonzero character are thus much easier on the square class than on [arbitrary Bell check ranks](FactorBellUniformityHardness.md). This structural result does not derandomize the general triangular readout.

## 2. A single-cycle square check family

From a finite simple undirected graph G with v≥1 vertices and e edges, define m=2v+e Bell pairs and m independent checks in the form A_X=I. Use Fourier variables zeta_i (tags), x_i (cut bits), and h_a (edge auxiliary bit), with one slot of each respective type. To avoid confusion, below "second label" refers to the z-component of the physical pair label. The first component at any slot is its named Fourier variable. Define the second components by the following linear rules:

    tag slot i:            zeta_prev(i)
    cut slot i:            zeta_i
    edge slot a=ij:       zeta_i + x_i + x_j

with a fixed cyclic vertex order and a fixed orientation of each edge. Apart from the directed cycle through all tags, this graph has only arcs toward cut slots or edge sinks; in particular it has just one directed cycle. The one-vertex case uses a loop. Row independence is immediate from the identity first components.

Any supported Fourier word with a tag 1 must have the preceding tags 1 and hence all tags 1; if all tags are zero then the cut-slot and edge-slot no-X tests force the zero word. Once all tags are 1 the cut assignment x is arbitrary. Put u(x)=#{ij∈E:x_i=x_j}, its number of unsatisfied cut edges. Edge slot a has its second component 1 exactly when that edge is unsatisfied, and then its auxiliary bit h_a is free; it must be zero otherwise. Thus for each cut assignment there are 2^u(x) supported nonzero Fourier words. Each of their moments has magnitude 2^−(2v+u(x)), since all 2v tag and cut pairs and exactly u(x) edges are occupied. The sign of the moment is

    (−1)^(v+sum_i x_i+sum_a h_a),

as every tag carries −YY and the other two types acquire a minus exactly at first label 1. A degree-Δ graph gives supplied generator weights at most 2(3+Δ); this is immediate from each tag's next-tag arc, its own cut slot, and the incident edges oriented out of it.

## 3. Every syndrome probability is easy and uniformly near calibrated

Write syndrome bits b as (b_tag,b_cut,b_edge) in the displayed generator order; take all positive generator signs in the convention H. Summing the edge auxiliary h_a in the Fourier expansion cancels the contributions for a cut assignment whenever some unsatisfied edge has b_edge(a)=0. For an unsatisfied edge with b_edge(a)=1 the two contributions add, compensating its factor 1/2. Therefore

    2^m p_b − 1
      = (−1)^(v+sum_i b_tag(i)) 2^−(2v)
        sum_(x : x_i+x_j=1 whenever b_edge(ij)=0)
               (−1)^(sum_i (1+b_cut(i)) x_i).

This is a single parity character sum on an explicit binary affine set. It is zero if the set is inconsistent or the sign character is nonconstant on the solution space; in the remaining case it is ± the cardinality of that space. One Gaussian elimination computes the exact numerator and sign. The formula handles unselected edges, isolated vertices, and even incompatible systems without exceptions.

All syndrome probabilities therefore have maximum relative error at most 2^v2^−(2v)=2^−v. All-one syndrome bits attain this bound positively, so the exact maximum is 2^−v independently of the graph G. In particular every mass is positive. In the bounded-degree subfamily the error is exponentially small in m as well as in v. Neither exact nonuniformity, a nonzero witness, nor any stipulated syndrome's exact probability hides the hardness below.

## 4. The two genuinely harder spectral tasks

The largest nonidentity Fourier magnitude is

    M_max = 2^−(2v+e−MaxCut(G)).

This follows by minimizing the number of unsatisfied edges, and any maximum character gives the optimizing cut x in its displayed formal coordinates. Thus finding one or comparing M_max to a dyadic threshold is NP-hard by [unweighted MaxCut](https://doi.org/10.1016/0304-3975%2876%2990059-1). The exact optimization hardness already holds at check generator weight at most 12 by using [cubic MaxCut](https://doi.org/10.1016/S0304-3975%2898%2900158-3). Membership of the threshold problem in NP follows from the witness and its directly calculable Pauli weight. Even returning a constant-factor approximate strongest character or estimating M_max to any fixed multiplicative factor F remains hard: insert a constant number r of identical edge slots per edge with 2^r>F², after which successive possible optimum exponents are separated by factors 2^r. These slots are distinct Pauli pairs and their auxiliary bits remain independent; the graph of tags still has exactly one directed cycle. This is a relative task concerning exponentially small characters.

On the other hand the sum of squared nonconstant coefficients is

    χ² = 4^−(2v) sum_x 2^−u(x),

because there are 2^u(x) words at magnitude 2^−(2v+u(x)). The sum is the two-spin partition function with positive symmetric interaction matrix [[1/2,1],[1,1/2]]. Its rank is two, so exact evaluation is #P-hard by [Bulatov and Grohe](https://www.sciencedirect.com/science/article/pii/S030439750500530X). The integer-scaled quantity 2^(2m)χ² is a #P function, since each supported nonidentity word of physical weight w contributes 2^(2m−w). Thus that exact global moment is #P-complete under polynomial-time function reductions on the stated single-cycle family.

The example does not require a hard-to-read rare syndrome: p_b itself is accessible at all b even to exact relative precision. What is hard is optimization or summation over the hidden character labels, not the value of any individual character when supplied, nor finding any nonzero one. This distinction is relevant to schemes for deterministic character truncation, but the result makes no hardness claim about a bounded-error BQP simulation with an actual constant decision gap.

## 5. A deterministic constant-gap algorithm without locating the largest character

For this same one-cycle family, we can approximate the **actual normalized expectation of any supplied physical Pauli** to additive δ∈(0,1) in m^O(1+log(1/δ)) bit time (polynomial for any fixed decision gap). This includes Paulis off-diagonal in the Bell coordinates. It therefore does not follow from easy pointwise probabilities alone, but also does not incur either of the hard spectral optimizations above.

After the known Bell Clifford let the Pauli have shift mask f, phase-character mask g, and an overall phase i^j. If its shift changes the syndrome (the linear check matrix on f is nonzero), the expectation is zero. Otherwise expand the selected projector in its Fourier variables. The scaled numerator 2^m tr(Π_b O ρ) is i^j times the sum over those variables of their signed syndrome factors and the product of local kernels

    K_f(a,z;g) = sum_y (−1)^(((a,z)+g)·y)  conjugate(φ(y+f)) φ(y).

The condition that f leaves the syndrome fixed means no extra phase from shifting the check character. Here y is a pair of Bell outcome bits, and the amplitudes in integer order y=y_X+2y_Z are (1/2,1/√2,i/2,0). Use A=a+g_X, Z'=z+g_Z, and identify f with its integer f_X+2f_Z. Direct expansion gives these compact tables (unspecified entries in a case are zero):

| Shift f | Nonzero condition | Kernel value |
| --- | --- | --- |
| 0 | Z'=0 and A=0 | 1 |
| 0 | Z'=1 | (−1)^A/2 |
| 1 | A=0 | 1/√2 |
| 2 | Z'=1 | −i/2 |
| 3 | A+Z'=1 | i (−1)^Z'/√2 |

For any fixed second input z, the absolute sum over a is at most one, and at most 1/√2 for the heavy-to-light shifts 1 and 3. At tag slot i the possible transition is from tag bit t_prev to t_i. The product of the corresponding nonnegative absolute 2×2 transition matrices has maximum row sum at most one, with an additional factor 1/√2 for each heavy-to-light tag slot. Summing cyclic tag choices is its trace, at most twice that row-sum bound. At fixed tags, cutting variables can then be summed in absolute value, and at fixed tags and cuts the edge auxiliaries can be summed, each with the same absolute row-sum bound. Thus if a_* is the number of heavy-to-light shifts anywhere, the raw scaled numerator is at most 2·2^−(a_*/2). Its normalized magnitude is at most 4·2^−(a_*/2), since §3 gives 2^m p_b≥1−2^−v≥1/2.

Fix K=ceil(log₂(8/δ)). If a_*≥2K we may return zero. Otherwise there are fewer than 2K heavy-to-light slots to account for. The following contraction handles all remaining cases.

1. **Sum each edge auxiliary exactly.** At an edge ij, its second input is t_i+x_i+x_j. Multiply its kernel by its syndrome sign (−1)^(b_edge h_a) and sum over h_a. The table shows the result is either zero, a known scalar times the indicator of one binary equation x_i+x_j+t_i=c, or a known scalar times a linear sign in x_i+x_j+t_i. Specifically f=0 and b_edge=0 imposes Z'=0, whereas f=0 and b_edge=1 gives the constant (−1)^g_X. Shift 2 gives zero when b_edge=1, and otherwise imposes Z'=1 with constant −i. Shifts 1 and 3 prescribe h_a and give a scalar of modulus 1/√2 with an affine sign in the second input. Collect such signs by individual t_i and x_i and collect all scalar factors. Let G_lin be the graph of those edges which impose a binary equation; any identically-zero factor gives immediate zero.

2. **Prune only by the rank on free cut bits.** For fixed tags, each cut slot either forces a specific x_i, permits both with a common magnitude 1/2 and linear signs, or is identically zero. From the table, for f=0 the free/fixed status determines t_i, for f=2 the permitted case fixes t_i and is free, and for f=1 or 3 the cut bit is always fixed and its value is an affine function of t_i. Consequently the absolute cut sum for fixed tags is at most 2^−r, where r is the rank of the homogeneous edge equations restricted to the free cut variables. In each nontrivial connected component of G_lin, if all variables are free this rank is the size of the component minus one, and if some are fixed it is the number of free vertices. This follows because the kernel of the edge-difference incidence matrix consists of vectors constant on each component, with value zero on any component containing a fixed vertex. Thus if there are more than 2K free vertices among the nonisolated vertices, then r>K. Omitting all such tag patterns costs at most 2·2^−K in scaled numerator, by the trace bound, and hence at most 4·2^−K in normalized expectation. Isolated vertices do not enter this cost; their rank is zero.

3. **Sum the retained cases explicitly.** Enumerate the subset of nonisolated vertices which have free cut bits, of size at most 2K. These choices fix all their tags except at heavy-to-light cut slots, whose tags can be enumerated in at most 2^(2K) ways. For each case, the cut kernels on nonisolated vertices and the edge equations give one binary affine character sum, times known scalar factors, computed by Gaussian elimination. For an isolated vertex, sum its cut bit independently to obtain a two-valued factor of its tag. For every tag multiply the corresponding 2×2 matrix entry by its linear phases and, at an isolated vertex, this local factor. At nonisolated vertices exclude entries incompatible with the enumerated tag. The trace of the resulting 2×2 product sums every remaining tag assignment and gives the complete contribution for the case. No double counting occurs: a permitted cut kernel and the pattern of tags uniquely specify which cut bits are free.

All scalar arithmetic takes place in the fixed field Q(i,√2), with bit lengths polynomial in the given instance size and accuracy specification. The real part of the retained sum (with the overall Pauli phase) divided by the exact 2^m p_b from §3 approximates the true normalized expectation within δ; the rank and heavy-shift exclusions use the same fixed error budget and are not combined with estimating an exponentially small normalization. Only the indices of O(log(1/δ)) cut sites and heavy-shift tags are ever enumerated, giving the asserted bound.

This algorithm in a structured one-cycle family bypasses computing χ² or optimizing a Fourier character, even though both are hard on that very family. It does not show how to compile arbitrary BQP, even with given true gap, into this structure. On general uniform square Bell checks §1 gives an acyclic stochastic recursion and the earlier randomized method applies, but neither that characterization nor the rank-pruning above gives a general deterministic algorithm there.

Replay: `python3 verify_factor_square_bell_spectrum.py`. The script verifies the square acyclicity criterion against all binary local choices and explicit Fourier words for small matrices; the one-cycle formulas against full small Fourier tables, independent Bell probability convolutions, and direct cut counting; it also checks the local off-diagonal Pauli kernels and the retained versus brute-force numerator on exact small instances.
