# Physical mixed-winding tables can hide the decision from adaptive value queries

The [mixed Clifford-winding representation](FactorCliffordWinding.md) makes each supplied comparator flag value and each supplied Fourier coefficient polynomial-time computable from an explicit circuit. The previous interpolation lower bound concerned universal **linear** rules on phase monomials. We prove a related retrieval lower bound for **actual constant-gap circuits**, allowing adaptive nonlinear use of either kind of query. This is an information bound for a specified interface, not a lower bound on inspecting or simplifying the circuits.

## Statement and interface

The known parameters include \(m\ge1\), the \(2m\) marked source phase slots, all with positive \(T\) sign, and the \(2m\) physical data-Hadamard mask positions. The classical algorithm does not receive the gate description. It may query either
\[
 b(w,r)\quad\text{or}\quad \widehat b(d,\lambda),
 \qquad
    w,d\in\mathbb F_2^{2m},\quad r,\lambda\in\mathbb Z_4^{2m},
\]
at arbitrary, adaptively chosen arguments. The comparator \(b\) deletes the marked \(T\)'s and has an \(S^{r_j}\) at their locations, as in the previous normal form. The coefficient convention is
\[
        b(w,r)=\sum_{d,\lambda}\widehat b(d,\lambda)
                          (-1)^{d\cdot w} i^{r\cdot\lambda}.
\]
The flags and coefficients are given **exactly**, allowing unbounded subsequent classical arithmetic. The task is to recover the sign of the corresponding ideal one-bit expectation, promised here to have magnitude one.

There is an explicit family of ordinary size-\(O(m)\) Clifford+\(T\) circuits on which:
* Every deterministic algorithm correct on the family needs at least \(2^m\) queries in the worst case, and this many suffice.
* For \(0\le Q\le2^m\), the optimal worst-case success probability over algorithms using at most \(Q\) queries is \(1/2+Q/2^{m+1}\). In particular bounded error needs exponentially many queries even if both interfaces are available.

## 1. Exact comparator and Fourier support

Choose a hidden word \(s\in\mathbb F_2^m\) and sign \(\epsilon\in\{1,-1\}\). On wire \(j\) prepare \(|+\rangle\) from zero using a data \(H\), and use two positive marked \(T\)'s. If \(s_j=0\), conjugate the second slot by \(X\); if \(s_j=1\), instead put \(S^\dagger\) after the two slots, without conjugating the second. These fixed Clifford choices can be put in identical optional locations in every family member. Each case is identity up to a scalar unit phase at the ideal slots: respectively \(T(XTX)=\zeta I\), or \(T^2S^\dagger=I\). Add a fixed \(Z\) on the first wire exactly when \(\epsilon=-1\). Finish by probing the parity of the \(X\)'s, using one final data \(H\) per wire and a CNOT parity accumulator. Thus the ideal one-bit expectation is precisely \(\epsilon\), with no postselection, probabilistic operation, or promise about hidden arbitrary quantum inputs.

Put \(\alpha_j=2s_j-1\). After deletion of the marked \(T\)'s, the net phase angle on wire \(j\), disregarding an irrelevant scalar unit phase, is
\[
             \frac{\pi}{2}(r_{j,1}+\alpha_j r_{j,2}-s_j).
\]
The probe is its cosine. The first \(H\) on wire \(j\) has a following \(Z\) fault which only changes the sign of that cosine. Faults following the final \(H\)'s cannot affect the measured parity (the remaining computational-basis permutation only reorders diagonal phases). Therefore
\[
 b_s^\epsilon(w,r)=\epsilon\,(-1)^{\sum_j w_{j,\rm prep}}
      \prod_{j=1}^m\cos\left(\frac{\pi}{2}
               (r_{j,1}+\alpha_j r_{j,2}-s_j)\right).       \tag{1}
\]
In particular for any \(w,r\) this is nonzero for exactly the hidden word with \(s_j=r_{j,1}+r_{j,2}\bmod2\) for all \(j\).

Similarly, the independent character expansion of the cosine shows that \(\widehat b_s^\epsilon(d,\lambda)\) vanishes unless the data character marks precisely every preparation \(H\), and for some \(e_j\in\{-1,1\}\) we have
\[
      (\lambda_{j,1},\lambda_{j,2})=(e_j,\alpha_j e_j)\pmod4
                       \quad\text{for all }j .              \tag{2}
\]
If these equations hold, the coefficient is exactly
\[
                   \epsilon\, 2^{-m} i^{-\sum_j e_j s_j}.
\]
Every fixed character query is nonzero for **at most one** hidden \(s\), since its pair either has equal oriented entries (forces \(s_j=1\)) or their negatives (forces \(s_j=0\)). Thus allowing the point Fourier queries along with exact flag queries does not reduce the following information cost. The signed coefficients of the true circuit rather than comparator may also be allowed: they differ by a known nonzero unit phase at each fixed label, since all source signs are positive, and give the same supports.

## 2. The adaptive lower bound, and sharpness

For any deterministic rule, follow the transcript of zero answers. Each query on that transcript excludes at most one hidden word \(s\), by (1)–(2). After \(Q<2^m\) such queries there is a hidden word for which both signs have given that very transcript. Hence exact deterministic correctness needs \(2^m\) queries in the worst case.

Choose \(s\) and \(\epsilon\) independently uniformly. Up to the first nonzero answer the algorithm follows the zero transcript. Its probability of ever seeing a nonzero response within \(Q\) queries is at most \(Q/2^m\). Conditioned on seeing only zeros, the sign remains uniform. Thus its mean success is at most \(1/2+Q/2^{m+1}\). Fixing any random coins shows this bound also holds for randomized algorithms on average, hence for their worst-case success. For the matching upper bound, choose \(Q\) distinct hidden-word guesses uniformly without replacement, query \(w=0,r_{j,1}=s_j^{\rm guess},r_{j,2}=0\) for each guess, and return the sign of a nonzero answer, or a fair guess if none. The nonzero value is exactly \(\epsilon\). Enumerating all words instead gives the exact deterministic upper bound.

## What it does and does not rule out

This example addresses whether a cheap primitive for each character or flag point, by itself, suffices to retrieve a useful aggregate of the physical winding representation. The proof allows exact values, adaptivity, arbitrary nonlinear postprocessing, and genuine \(\pm1\) decision margins. It differs from an overhead bound on unbiased quasiprobability estimators, such as the simulation framework of [Bennink et al.](https://arxiv.org/abs/1703.00111).

In the ordinary explicit-input problem the hidden word and sign in these particular circuits are visible, and their ideal action simplifies immediately. The theorem does **not** exclude algorithms which use that structure or compute whole prefix masses or other bundled contractions. It does not posit an oracle in the underlying BQP computation or give any separation of unrelativized complexity classes. What remains for a positive proof is a uniform efficient circuit-derived aggregation or compilation, not a more elaborate point-query rule alone.

Run the companion Python script in ordinary mode for exact quantum one-wire checks, mixed Fourier signs, and disjoint query supports.
