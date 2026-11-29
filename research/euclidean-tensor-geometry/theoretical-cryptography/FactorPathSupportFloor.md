# Near-flat path codes with no low-rank support class

The [support-orbit readout criterion](FactorSupportOrbitReadout.md) can go above the universal extremal case χ²≤1/16, and [exact Schur sampling](FactorSchurAxisSampler.md) makes its search efficient at logarithmic active rank. But a bound on χ² alone does not force its low-rank mass hypothesis as far as 1/12. We give explicit arbitrarily large one-logical path codes with strictly 1/16<χ²<1/12 and every viable support rank growing linearly. Indeed we determine the exact **minimum positive** defect among all single parity restrictions of each path. These examples are themselves exactly simulable by a two-state graph transfer; they are a limit on a structural inference, not a complexity lower bound.

## 1. Compatible words are complements of independent sets

On n≥4 sites let M be the binary adjacency matrix of the ordinary path P_n, labelled 1 through n. For a nonzero binary parity mask R use the rank-(n−1) check space

    L_R = {(Mz,z) : z∈F₂^n, R·z=0}.

This is isotropic by the symmetry of M, and its pure-X subgroup is zero. A support S=supp z is viable precisely when every vertex outside S has even degree into S. If S is nonempty, both path endpoints must lie in S: otherwise the first outside vertex next to the nonempty S has just one neighbor in S. There cannot be two consecutive outside vertices, by applying the same argument at the boundary of an outside run. Conversely any independent set J of internal vertices gives S equal to the complement of J with the required parity at each outside vertex. The syndrome-space restriction retains exactly those J for which |J∩supp R| has the same parity as |supp R|.

There is one possible Pauli word per support because its x-label is determined by z. Its weight is |S| and its squared standard-magic moment is 2^(-|S|). Thus its support rank in the [support-orbit sense](FactorSupportOrbitReadout.md) is also |S|. Every viable support has rank at least

    n − ceil((n−2)/2) = floor(n/2)+1.

In particular every fixed cutoff misses all supports on sufficiently large members of the family.

## 2. A signed hard-core recurrence and its exact extremum

Write m=n−2. On the m internal vertices let s_i be −1 for an entry of R and +1 otherwise. Denote the two independent-set sums by

    Z_m = sum_(J independent) 2^|J| = [2^(m+2)−(−1)^m]/3,
    E_m(s) = sum_(J independent) product_(i∈J)(2 s_i).

The first equality for Z_m follows from Z_0=1,Z_1=3 and Z_j=Z_(j−1)+2Z_(j−2), the ordinary path independence-polynomial recurrence (compare [the path and cycle literature](https://arxiv.org/abs/1810.05317)). The signed maximum below concerns the extra constraint from the Pauli parity mask. Extracting the desired parity gives

    ν(R) = χ² = 2^(-n-1) [Z_m + (−1)^|supp R| E_m(s)].

An endpoint bit changes the sign in front of E_m without changing s. If there are no negative s_i, this gives zero or the total unconditioned defect, which cannot be its minimum positive value. Otherwise both parities occur on internal independent sets (use the empty set or a marked singleton). Hence minimising the positive defect reduces to maximising |E_m(s)| with at least one negative s_i.

Put p_j=2^(-j) Z_j=4/3−(−1/2)^j/3, and g_j=2^(-j) E_j(s_1,...,s_j). Then g_0=1, g_1=1/2+s_1, and

    g_j = (g_(j−1)+s_j g_(j−2))/2       for j≥2.

The absolute values are bounded by the positive recurrence u_j=(u_(j−1)+u_(j−2))/2 started from any two corresponding absolute-value upper bounds. Given u_(j−1)=a,u_j=b its continuation is u_(j+d)=c+(b−c)(−1/2)^d, with c=(a+2b)/3.

Reflect the whole path if necessary so the first marked internal position j is at most (m+1)/2. There are three cases.

* If j=1, then |g_1|=1/2 and |g_2|≤3/4. The positive bound from these two values is attained exactly by the signs (−1,−1,+1,...,+1), since all terms from g_1 on are negative while the later coefficients are positive. The value at m is 2/3 + (−1/2)^m/3.
* If j=2 then g_1=3/2,g_2=1/4. The positive bound is attained by (+1,−1,+1,...,+1) and its value is 2/3 − 5(−1/2)^m/3.
* If j≥3, then |g_(j−1)|=p_(j−1)≤11/8 and |g_j|=|p_(j−1)−p_(j−2)|/2=2^-j≤1/8. Here c≤13/24 and b≤c. Also d=m−j≥2 by reflection. If d is even, u_m≤c; if d is odd it is at least three, so u_m≤(9/8)c≤39/64<2/3. This case cannot improve the larger of the first two.

It follows for every m≥2 that the exact maximum absolute normalised signed sum is the larger of the first two displayed values. For even m the two adjacent initial marks attain it; for odd m the single mark at position two attains it. The case m=2 is covered by the adjacent marks even if reflection precludes j=2 as the first marked position. Choosing the favourable endpoint parity now gives

    min_(R≠0, ν(R)>0) ν(R)
        = (1/12) [1−2^(-2 floor((n−2)/2))].

The minimisers just used can be read without changing endpoint bits. For even n, mark the first two internal vertices; their adjacent marked sites cannot both be in J, and the required even parity excludes both. For odd n, mark the second internal vertex; the required odd parity forces it into J. Both formulas agree directly with the unmarked remaining path sum. The minimum positive defect is 1/16 at n=4,5, 5/64 at n=6,7, and increases to 1/12.

## 3. What this rules out, and what it does not

For every fixed support-rank cutoff, arbitrarily large n in this construction have defect strictly between 1/16 and 1/12 while their mass below the cutoff is exactly zero. Applying the support-mass criterion with such a cutoff therefore cannot cover every code in that numerical interval. This does not show what happens in every smaller open interval above 1/16, nor that any of the path instances are difficult to evaluate.

In fact every L_R in the path family has exact deterministic polynomial-bit-time readout, even when its defect is large. Exchange X and Z on every qubit by local Hadamards, acting on the input and check/readout tableaux together. The same path matrix M is then the symmetric graph matrix in the X-injective presentation {(z,Mz):R·z=0}. The standard graph Clifford reduces the signed syndrome to an affine line of two X-basis labels. Each of its two amplitudes is a sum over binary strings of product input coefficients times the path edge signs (−1)^(u_i u_(i+1)) and a known linear character. Scan the path, retaining only the last bit; the two-state update evaluates the amplitude exactly in Q(ζ_16), with the normalising Hadamard factors in the same fixed field and polynomial bit length. Contract the transformed Pauli on the two labels and divide by the true nonzero syndrome mass. This is the [ordered-cut transfer](FactorAlternatingChainLeaves.md) applied to an explicitly given compact graph, not to low support rank.

Consequently a general low-defect theorem, if one can prove it, needs either a different structural invariant or a route allowing nonconstant support rank. No general BQP compiler to such a family is established.

Exact replay: `python3 verify_factor_path_support_floor.py` checks the physical support rule, the signed recurrence maximum against all short sign patterns, the optimum across all parity restrictions on small paths, and the phase-sensitive two-state amplitude transfer.
