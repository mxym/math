# Coherent positive witnesses for equal-duration trajectory lattices

## 1. Model and theorem

Let G be a finite strongly connected directed multigraph with at least one edge. Each edge e has a positive integer duration t_e given in binary and a label a_e in Q^d; let T in GL_d(Q), d ≥ 1, have only roots of unity as eigenvalues. For an actual path P=e_1…e_l, put t(P)=Σ t_e and

    A(P)=Σ_i T^(t_e1+⋯+t_e(i−1)) a_ei.

The empty path at any vertex has pair (0,0). Fix a base o. A positive word below means an actual directed walk using no inverses; it may be empty. Write

    Δ = { A(P)−A(Q) : P,Q actual o-loops and t(P)=t(Q) }.

A straight-line program (SLP) is a directed acyclic graph with leaves the empty path or an original individual edge and gates concatenating two paths with matching endpoints. A binary power gate is notation for O(log(k+1)) ordinary gates forming a k-fold repetition of a closed walk; there is no inverse or signed-edge gate. A parameterized description can contain finite lookup tables for suffixes, but each query returns an ordinary SLP.

**Theorem.** The set Δ is a rational lattice Γ. Deterministic polynomial bit time in the input produces a basis β_1,…,β_r of Γ, actual equal-duration positive SLP pairs for these basis vectors, and the positive gcd g of o-loop durations. Given a nonnegative integer B in binary, one can additionally produce, in polynomial time in the input and log(B+1), a common-duration family of actual o-loops, represented by a polynomial-size table which includes a base o-loop Q_B and admits queries c=(c_i) in [-B,B]^r∩Z^r. Each query returns in polynomial bit time an actual o-loop P_B(c), in SLP form, such that

    t(P_B(c))=t(Q_B)=τ_B,   A(P_B(c))−A(Q_B)=Σ_i c_i β_i.

For an explicit positive integer L_0 computed from the basis pairs independently of B, one may take

    τ_B ≤ L_0 · 2^[d(3r+1)k],   k=ceil(log_2(B+1)).

For B=0 or r=0 use the empty o-loop and τ_B=0. In particular for a fixed system the upper bound on elapsed duration is polynomial in B+1, and its bit-length is polynomial uniformly even when d,r and the graph vary.

For each endpoint v choose a fixed explicit connector R_v:o→v. The algorithm computes a threshold U_{v,B} of polynomial bit-length. For any binary n≥U_{v,B} with n≡t(R_v) (mod g), the base and all selected loops can be extended to actual paths o→v of exactly time n, with the same difference to a single baseline independent of c. All paths o→v of duration n belong to that baseline plus Γ. The theorem does not test whether an arbitrary prescribed point of the affine lattice is a trajectory at a prescribed n and does not give an efficient expanded path.

If d=0, the observations are empty tuples and all box claims reduce to the elementary duration padding in §6; this also treats the rank-zero case.

## 2. Exact powers with binary exponents

Let q be the characteristic polynomial of T. Every eigenvalue is a root of unity; thus q is a product of cyclotomic polynomials with integer coefficients, is monic, and has constant coefficient ±1. A cyclotomic factor Φ_m has φ(m)≤d, giving m≤2d²: indeed φ(m)^2/m = ∏_{p^e||m}p^(e−2)(p−1)^2, whose factors other than the possible one for p=2,e=1 are ≥1. Factor q by trial division by the cyclotomic polynomials Φ_m for m≤2d². They themselves are calculated successively from X^m−1=∏_{a|m}Φ_a(X); all degrees and bit heights here are polynomial, using the unit modulus of all roots and the resulting coefficient bound 2^m. Let M be the least common multiple of the occurring m (use M=1 for empty q). Its logarithm is O(d² log(d+1)), regardless of its numerical size; (T^M−I)^d=0.

There is a deterministic polynomial bit algorithm for T^n for signed binary n. For each primary cyclotomic factor Φ_m^e of q, take n=m u+r, 0≤r<m. In Q[X]/(Φ_m^e) put Z=X^m−1. Then Z^e=0 and

    X^n = X^r Σ_{j=0}^{e−1} binom(u,j) Z^j.

The finite binomial rule also holds for negative u: the truncation of (1+Z)^u multiplies by 1+Z to the truncation for u+1 by Pascal, and 1+Z is a unit. The generalized binomial coefficients are integer and have bit sizes O(e log(|u|+e+2)). Polynomial degrees before reduction are O(d³), and coefficient heights and all monic divisions have polynomial bit sizes (each division step has at most polynomially many coefficient operations, with coefficient growth bounded by repeated multiplication by the divisor's coefficient norm). Combine the remainders by rational Chinese remaindering, e.g. a rational linear solve for the d coefficients. Matrix entries are reductions of X^0,…,X^(d−1), of polynomial height, and determinant bounds control bits. The combined representative is automatically integral because X is a unit already over Z[X]/q. Evaluating it at T proves the bit bound. In particular, if D_T clears all entries of T, then D_T^(d−1) clears every signed power T^n. The routine never expands M, and uses the exponent n only in binary.

For path evaluation, assign a vertex pair, duration and observation to every SLP node, checking endpoint compatibility at each gate. The law is

    (a,t)(b,s)=(a+T^t b,t+s),   (a,t)^−1=(−T^(−t)a,−t).

It follows that all evaluation bits are polynomial in the SLP and original input sizes: an SLP with h gates has at most 2^h expanded leaves; the binary duration of any node is at most O(h) plus the largest edge-duration bit-size. Each observation is a sum of at most that many edge labels multiplied by powers of T, all with the common denominator D_T^(d−1) times one common denominator of the edge labels. Their magnitudes have polynomial logarithm by the power routine, plus at most h bits from term count. This argument also bounds powers of finitely many signed group elements used algebraically below without summing an expanded word.

## 3. Constructive right completion

For two actual o-loops F,G, construct actual suffixes U,W at o for which the pairs of F U and G W (both observation and time) are equal. If one loop is empty, append the other on its side and the empty path on the opposite side. Otherwise set L=lcm(M,t(F),t(G)), F_0=F^(L/t(F)), G_0=G^(L/t(G)). For j=0,…,d−1 form

    F_(j+1)=F_j G_j,    G_(j+1)=G_j F_j.

These are the usual Thue–Morse positive words applied to equalized blocks. Their equal durations are 2^j L and their observation differences obey

    A(F_(j+1))−A(G_(j+1)) =
        (I−T^(2^j L))(A(F_j)−A(G_j)).

Here T^L=I+N with N nilpotent of index at most d. All d multiplying matrices are polynomials divisible by N, so their product is zero. The outputs F_d,G_d of duration C L, C=2^d, begin by F and G respectively. The suffix SLPs are computed without expansion: initialize the suffixes to F^(L/t(F)−1), G^(L/t(G)−1); update by appending G_j on the F-suffix and F_j on the G-suffix, reusing the existing nodes. The size added is O(d+log(L+1)).

Consequently in the affine-time group the actual loop-value monoid S has common right multiples. Its right fractions S S^−1 contain inverses and are closed under products: from b u = c w,

    (a b^−1)(c f^−1) = (a u)(f w)^−1.

Thus they equal the group H generated by S. Orientation is important: b and c are completed on the right and f and w are concatenated in that order. When (a,b) and (c,f) are equal-duration pairs, both product components have exactly the completion duration. When their shared duration is t and M|t, that duration is C t. For arbitrary two fractions the maximum new duration is at most C lcm(M,t_b,t_c) + max(t_a,t_f) in the nonempty case and at most twice the maximum old operand duration in the empty case. If one operand is a running accumulator and the other is a fresh pair, this bounds the new time bit-length by the old bit-length plus the fresh bit-length, d+log_2 M and an absolute constant. For doubling a translation using the same pair, t_b=t_c=t; the new logarithm increases by at most d+log_2 M (and by exactly d if positive t and M|t). General repeated squaring of an unequal-duration fraction is not required.

The time map H→Z has kernel exactly {(x,0):x∈Δ}, since every right fraction at time zero has equal-duration actual numerator and denominator. So Δ is already an additive group, independently of any linear-span argument.

## 4. Polynomial-size basis, with actual witnesses

For each vertex v choose directed paths P_v:o→v and Q_v:v→o, with both empty at o. Form a finite list of actual loops P_u e Q_v (for every edge e:u→v) and P_v Q_v. Omit any zero-duration trivial loop. Their values h_i generate H: the ratio (P_u e Q_v)(P_v Q_v)^−1 as a product of group values is the connector expression P_u e P_v^−1, and these telescope along an arbitrary based loop. This uses only algebraic inversion, not reversed physical edges.

Let t_i>0 be their durations and g=gcd_i(t_i). Use extended Euclid for integers u_i with Σ_i u_i t_i=g. Define ρ_i=e_i−(t_i/g)u∈Z^s, where s is the number of loop generators and e_i is the i-th coordinate vector. These generate the integer duration kernel because Σ_i v_iρ_i=v whenever Σ_i v_it_i=0. An explicit finite set normally generating ker(t:H→Z) consists of the time-zero group elements

    h_1^(ρ_i1) ⋯ h_s^(ρ_is),  and  h_i h_j h_i^−1 h_j^−1.

Indeed in the free group on the h_i one kills these commutators and ordered lifts of the relation vectors, obtaining precisely Z^s / ker(t:Z^s→Z), identified with gZ. The preimage of the kernel under the free-group surjection is exactly this normal closure, so the images suffice in H. Write a_j for the translation vector of each displayed time-zero class. Conjugation by any element of time kg takes a_j to T^(kg)a_j. Every integer k occurs, since h_*=∏_i h_i^(u_i) has time g. Thus

    Γ = Σ_j Σ_{l∈Z} Z (T^g)^l a_j
      = Σ_j Σ_{l=0}^{d−1} Z (T^g)^l a_j.

For the second equality use the monic integer characteristic polynomial of T^g, with constant coefficient ±1, to reduce both positive and negative powers over Z. Only polynomially many explicit columns are needed, all with polynomial bit sizes. Clearing a common denominator, use column Hermite normal form with a unimodular multiplier (or transpose the row form) to obtain a lattice basis and polynomial-bit signed coefficient expressions in these columns, by the Kannan–Bachem algorithms. This proves discreteness as well as computation.

For actual witnesses to a_j, construct each factor h_i^z as a right fraction whose numerator or denominator alone is the positive SLP h_i^|z| (empty on the other side). Multiply those fresh fractions sequentially via §3. Each signed coefficient has polynomial bit-size; extended gcd for the original list is polynomial, and no high power of an already assembled unequal-duration fraction occurs. Intermediate duration bit-lengths add at each step per §3. The final pair has time zero in H and hence equal actual durations. To obtain the orbit column for l∈{0,…,d−1}, one can construct it from a signed word h_*^l w_j h_*^−l, with the short factor list for w_j and l repetitions of the signed factors of h_* and its reversal/inversion. It too has polynomially many fresh factors and produces a time-zero pair; no large fractional power is used.

For the HNF coefficient expressions, we only add translations. To make m copies of a translation for m≥0 in binary, repeatedly double its time-zero pair by §3 and append required binary digits by adding one fixed original pair, in the usual left-to-right binary evaluation. Equal-time doubling increases the bit-length additively, and addition of an original pair costs only its fixed bit-length plus d+log M+O(1). Negation swaps numerator and denominator. Combining the polynomially many powered columns sequentially again adds bit-lengths. For a rank r>0, each nonzero basis entry acquires a witness pair (F_i,G_i) of a positive duration t_i' (it cannot be nonzero at time zero); all gates and bit sizes remain polynomial. This construction does not ask for a basis expression of minimum duration.

## 5. A single baseline for the entire coefficient box

Assume r≥1 and B≥1. Set L_0=lcm(M,t_1',…,t_r'), and independently pad each F_i,G_i by the same suffix G_i^(L_0/t_i'−1). Then each pair realizes β_i at duration L_0. Let C=2^d. For j=0,…,k−1, doubling time-zero pairs through §3 makes witnesses F_(i,j),G_(i,j) of 2^jβ_i at the exact duration L_0 C^j, because M divides this duration and the common multiple used before the Thue–Morse step is just that duration.

For each position (i,j) we want the three choices s∈{-1,0,+1}. Complete G_(i,j) U=F_(i,j) W to a common pair value. With a chosen actual denominator D=G_(i,j)U, the actual numerators G_(i,j)W, D and F_(i,j)U represent respectively the differences −2^jβ_i, 0, +2^jβ_i against D. All paths in this three-choice table have the same exact duration L_0 C^(j+1), even though the alternate denominator F_(i,j)W need only agree in value, not be the same walk. Choices are always legal.

The mutable prefix family is represented by its actual common denominator Y, and for each requested prefix, its actual numerator X of the same duration. Initially take one padded G_i of duration L_0 for both. At a slot with numerators C_s and common denominator D, complete

    Y U_s = C_s W_s  (as group values).

The equal per-slot durations imply the three completions all have one exact duration L' = L_0 C^[max(a,j+1)+1], where the old prefix duration was L_0 C^a. The product fractions have actual numerators X U_s and distinct candidate denominators D W_s, all of duration L'. To give the three candidates a common value, complete the first two to time C L'. Pad the third to C L' by its own (C−1)-fold repetition as suffix, then complete its padded form and the first common denominator at equal time once more. The final duration is C² L'. Record for each s its complete positive suffix J_s leading from D W_s to this final common value, and choose one of those resulting actual loops as the new common denominator Y'. The next query numerator is X U_s J_s. This preserves group values while using one actual Y' for all preceding prefixes and all three slot choices. No branches in the emitted SLP are needed; on a query, only select one stored suffix at each slot and concatenate it. Crucially no enumeration of all coefficient vectors or all prefix numerators is made.

The exponent update is exactly a←max(a,j+1)+3 with a initially 0. Hence after rk slots a≤k+3rk. The final denominator is the requested Q_B. Write any c_i as signed bits (choose sign of c_i and the bits of |c_i|), giving k valid digit choices because B<2^k. Reading its choices through the suffix tables computes an actual P_B(c) with the desired difference and common duration. The total table size is polynomial: number of slots is rk and each completion adds O(d+log(L'+1)) gates; boundary durations are powers in one nested divisibility chain times L_0, hence log(L'+1)≤O(log L_0+d(3rk+k)). Counts of power gates and individual binary exponents obey the same bound. The asserted polynomial dependence on B for a fixed system follows from 2^k≤2(B+1).

## 6. A synchronizing threshold and affine coset

The fixed positive loop durations t_i generating the time image also give a simple computable upper bound for a valid padding threshold. Write A_i=t_i/g and choose A_1=a. The u_i used earlier satisfy Σ u_i A_i=1. For a nonnegative integer z let r_z=z mod a and v_i∈[0,a−1] be the least nonnegative residue of r_z u_i mod a. Then

    S=Σ_i v_i A_i ≡ z (mod a),   S≤(a−1)Σ_i A_i=:J.

For z≥J, put k'=(z−S)/a≥0. The actual word obtained by using v_i copies of loop i for each i and k' extra copies of the first has duration gz, in a polynomial-size SLP. This is an explicit sufficient threshold, not the least conductor. If a=1 the residues and J are zero and the first loop pads every multiple of g.

Let U_{v,B}=τ_B+t(R_v)+gJ. For n≥U_{v,B} in the stated congruence class, pad all loops of the family by the same above word at time n−τ_B−t(R_v), and then append R_v. Common durations make the differences invariant under appending the same suffix: both additions are T^τ times its observation. Baseline and selected path have exactly time n. If W is any other actual o→v path of that time, append the fixed Q_v to it and to the baseline; this yields equal-duration based loops whose difference is A(W) minus the baseline. Hence all observations lie in one coset of Γ and the displayed whole coordinate box is contained in that coset at time n. In particular the observation set contains at least (2B+1)^r distinct vectors at these durations, since a lattice basis is independent.

Expansion really can be costly. At a one-vertex graph with T=1, durations A and A+1, labels 0 and 1, a positive path's observation is its number of second edges. Equal duration forces differences of those counts to be a multiple of A, and the pair of powers of the two edges realizes the primitive generator A. At least one member of any such pair has at least A second edges. Choosing A=2^m proves exponential expanded length in the binary input, even in dimension one. This does not limit the SLP algorithms above.

## 7. Scope and attribution

The positive recursion is the classical Thue–Morse specialization of Mal’cev/Neumann–Taylor positive identities, and right fractions and Hermite normal form are classical. The construction uses a particular affine-time evaluation, not an oracle for arbitrary groups. The contribution here is the directed original-edge positive-certificate and common-baseline box result, with explicit polynomial duration overhead for a fixed instance and bit-polynomial uniform computation. The earlier nonconstructive right-Ore lattice theorem gives a group-of-fractions explanation and an arithmetic coset; it does not construct positive witness words. This proof is self-contained except for standard exact rational linear algebra and integer HNF with multipliers. There is no claim of priority about positive laws, common denominators, compressed-word evaluation, or any achieved observation outside the supplied coefficient box.
