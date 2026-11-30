# An ordered, all-plus reachable-space certificate
**Question.** Can a single small exact linear subspace for the known all-plus input stay closed under the actual local bank gates, or can a small time-dependent space represent every option of retaining those gates in the true chronological order? The first tolerance sought was fewer than half the \(2^n\) state directions at the cut before the actual four-axis readout. A gate-only certificate already exceeds that threshold on both frozen schedules. This is not an obstruction for a simulator using just the one prescribed full word and exploiting its cancellations, nor a bound on the actual bias error of an approximate method.

## Exact ordered witness directions
Use the alternating Fourier frame. Let \(a=|1\rangle\) and \(b=|-\rangle\). Their two nonorthogonal lines form a basis of a real wire. On a triple \(g\) the actual gate is \(G_g=I-2P_g\), where \(P_g\) is the product of projections onto \(a\) in a Z bank and onto \(b\) in an X bank. Fix the full chronological sequence \(G_1,\ldots,G_s\) up to a cut, ordering the disjoint gates of each bank deterministically. Define
\[
 \mathcal V_s=\operatorname{span}
 \{G_s^{x_s}\cdots G_1^{x_1}|+\rangle^{\otimes n}:x_i\in\{0,1\}\}.
\]
This is an input-selected *gate-optional* span, not the common pointwise fixed space. Since \(P_g=(I-G_g)/2\), every time-ordered product of any selected projectors is a linear combination in \(\mathcal V_s\). No swapping of gate times or changing gate tables is needed.

Select every projector of the first actual Z bank. Its perfect matching converts the all-plus input to a nonzero multiple of \(a^{\otimes n}\). Thereafter, on a product of these two basis lines, applying any optional \(P_g\) overwrites the three affected basis labels with its designated label. The coefficient is always nonzero, since both lines have nonzero inner product and neither local norm vanishes. Skipping the projector leaves the label. Thus start with label zero, and for each next actual gate update the label set by union with its image under that monochromatic overwrite. Every final label gives a nonzero multiple of a different element of the full product basis in \(\mathcal V_s\). The number of reachable labels is therefore an exact lower bound on \(\dim\mathcal V_s\). It need not be the entire dimension, because optional words not selecting the whole first bank can give additional vectors.

This may be checked on \(2^n\) **bits**, rather than evolving \(2^n\) amplitudes or all subsets of gates. For a set bitmask \(S\) of coordinate labels, writing an input bit \(w\) to zero quotients duplicates by the Boolean operation
\[
   (S\ \mathrm{OR}\ (S\gg 2^w))\ \mathrm{AND}\ M_{w,0},
\]
where \(M_{w,0}\) masks labels with bit \(w\) zero. Three such steps followed by a shift if writing all ones gives exactly the overwrite image. The proof computation is not proposed as a polynomial-time simulator.

| Frozen schedule | Cut before the four-axis suffix | Independent directions there | Independent directions after all banks | Complete real dimension |
| --- | ---: | ---: | ---: | ---: |
| 15/16 | 13 banks | \(31{,}394\) | \(31{,}771\) | \(32{,}768\) |
| 18/10 | 7 banks | \(174{,}329\) | \(239{,}141\) | \(262{,}144\) |

In particular any fixed exact subspace containing the all-plus state and preserved by every listed **individual** gate must contain all these gate-optional directions. Even allowing a fresh subspace just at the cut does not help if all chronological retention choices must be supported there. The witness uses the true noncommuting motion of projector products; it does not infer a small or large space just from the dimension of the common \(+1\) eigenspace. It does not cover an ansatz that only needs to be closed under entire banks with cancellations between their constituent gates, or only needs to handle the prescribed full word.

## Why the exact count does not prove the same approximate obstruction
The two-line product basis is not orthogonal. A distinct, optional estimate illustrates the difference. Suppose a rank-\(r\) projector must retain at least \(1599/1600\) squared norm of **each normalized reachable product witness**. The equal mixture of all \(2^n\) normalized product basis vectors is the tensor power of \((aa^\dagger+bb^\dagger)/2\); its eigenvalues are
\[
 \alpha^{n-i}\beta^i\ \text{with multiplicity }{n\choose i},
 \qquad \alpha=(2+\sqrt2)/4,\quad \beta=(2-\sqrt2)/4 .
\]
For a certified set of \(L\) directions, the projector captures at least \(1599L/(1600\,2^n)\) trace mass of the full mixture by positivity. The sum of its top \(r\) eigenvalues must reach that threshold. The exact binomial comparison in \(\mathbb Q(\sqrt2)\) gives necessary ranks \(2954,747\) at the two actual cuts and \(3786,6737\) at the ends. These are weaker, scoped bounds: they concern normalized directions from products of projectors, **without weighting them by their physical coefficients** in a full computation. They are not lower bounds for approximation of the actual all-plus trajectory or its real readout. The exact large-span result must not be used as such a bound either.

## Verification
The checker uses the frozen gate tables and integer bitsets only for the displayed sizes. Small independent controls compare literal set updates against the label bitset and also enumerate exact small gate-optional states modulo 65521. On 24 independently generated six-wire words, 270 certified product directions lie in the resulting modular state span. The exact independence and real-span inclusion of the large witness sets follow from the product-line argument, not from modular or numerical rank guesses. No frozen amplitude trajectory or bias reference is required.
