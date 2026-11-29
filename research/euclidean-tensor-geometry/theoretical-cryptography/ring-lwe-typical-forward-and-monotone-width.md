# Typical polynomial forward evaluation and exact monotone circuit width for ring mixtures

For the given uniform-input and spherical-noise forward law, a scalar product reference becomes an accurate polynomial-time approximation at a random response well before it becomes uniformly accurate at every response. We give a finite-bit, high-probability statement and handle CRT rank defects without dropping a merely polynomial-probability public-design event. Separately, for **exact** nonnegative addition/multiplication circuits on the supplied scalar heat tables, an established code treewidth is the precise exponential complexity parameter, even when intermediate results are shared in a circuit rather than a tree. In a fully split random ring the latter restriction costs essentially the full enumeration exponent.

The two conclusions concern known forward densities, not an algorithm for finding an unknown input or general Ring-LWE decision. The circuit bound is not a lower bound on arbitrary approximation algorithms or arbitrary exact computation.

## 1. Positive result for typical supplied responses

Let \(n\) be dyadic, \(q=q_n\to\infty\) an arbitrary sequence of odd primes, and \(\ell\ge2\) fixed, with \(N=\ell n\). Draw \(\ell\) independent uniform public rows in \(R=(\mathbb F_q)[X]/(X^n+1)\). At a fixed public design \(A\), write \(F_{A,t}\) for the **known** forward density on \(\mathbb T^N\) of the stipulated uniform grid input image plus independent wrapped Gaussian coordinates with scalar \(f_t(y)=\sum_{k\in\mathbb Z}e^{-t k^2}e^{2\pi i k y}\). Let
\[
            G_t(y)=\prod_{j=1}^N f_{q^2t}(q y_j),
\]
and use the exact conditional digit entropy \(H_q(t)=\log q+h(f_t)-h(f_{q^2t})\) from [the conditional Shannon window](ring-lwe-growing-prime-shannon-window.md). Put
\[
            \Delta_n=NH_q(t)-(\ell-1)n\log q.
\]
Restrict \(tq^{2/\ell}/\pi\) to a fixed positive compact interval.

**Theorem 1.** For each \(B>0\) there is \(K_B\) such that, if
\(\Delta_n\ge K_B\sqrt{n\log n}\), then
\[
                \mathbb E_A \operatorname{TV}(F_{A,t},G_t)=O(n^{-B})
                                                                    \tag{1}
\]
along the stated sequences. If \(\Delta_n/\sqrt{n\log n}\to\infty\), the expectation is smaller than every inverse power. No public row is conditioned to be a unit, and (1) includes all public designs in the averaging.

In particular for any predetermined accuracy and failure exponents \(b,c>0\), with \(K_B\) chosen sufficiently large in terms of them, the log of the given forward density can be approximated to error \(n^{-b}\) in deterministic polynomial bit time at a supplied response obtained from either law \(F_{A,t}\) or \(G_t\). The failure probability is \(O(n^{-c})\) over the public design and the response, including a rounding of the response to \(O_b(\log n+\log q)\) bits per coordinate. The computation evaluates only the scalar product \(G_t\) and needs neither CRT factors nor any unknown input.

This can hold when the largest relative density error over responses is exponentially large: for example when \(tq^{2/\ell}/\pi\) stays in a fixed closed interval in \((e^{-1},1)\), (1) holds with every \(B\), whereas \(\|F_{A,t}/G_t-1\|_\infty\) is \(\exp(\Omega_\ell(n))\) on every design by the positive-origin bound in [the growing-prime pointwise theorem](ring-lwe-growing-prime-pointwise-window.md), §§1–2. The approximation guarantee is thus about the specified sampling or reference distribution on the supplied point, not about all points.

## 2. Exact monotone model and width

Let \(C\le\prod_{j=1}^{N} G_j\) be any subgroup of a product of finite abelian alphabets, given explicitly or by generators. For \(S\subseteq[N]\) write \(C[S]\) for the subgroup of words zero outside \(S\), and write \(\pi_j C\) for the symbol projection. With one table of independent variables per coordinate, put
\[
                         P_C(x)=\sum_{z\in C}\prod_{j=1}^{N} x_{j,z_j}. \tag{2}
\]
For \(N\ge3\), consider unrooted trees whose labelled leaves are the coordinates and whose internal degrees are three. At each internal vertex \(v\), removal of \(v\) partitions the coordinates into \(S_1,S_2,S_3\). Define
\[
    L_v=\frac{|C|}{|C[S_1]|\cdot|C[S_2]|\cdot|C[S_3]|},\qquad
    W(C)=\min_{\mathcal T}
      \max\!\left(\max_{v\ {\rm internal}}L_v,\ \max_j|\pi_j C|\right). \tag{3}
\]
For a linear code over \(\mathbb F_q\), \(\log_q W(C)\) is code treewidth in the local **constraint** sense, not its maximal edge-state dimension. This is the parameter of [Forney's minimal tree realizations as developed by Kashyap, equations (20)–(22)](https://arxiv.org/abs/0711.1383). Finite groups need no vector-space dimension to define (3).

**Theorem 2.** In the model of binary-fanin circuits with \(+\), \(\times\), nonnegative real constants, and the scalar table entries as inputs, the exact circuit size for (2), counting input and internal nodes, lies between \(W(C)\) and \(O(NW(C))\). The lower bound applies to circuits with arbitrary fanout and sharing. Given the indicated tree and a linear code over a field, a size \(O(NW(C))\) circuit for its cost on that tree is constructible in time \(W(C)\operatorname{poly}(N,\log q,\text{code input})\), in the standard effective field model.

For a subgroup \(C\le(\mathbb Z/q)^N\), fix arbitrary positive real heat times \(t_j\) and replace free tables by the actual functions \(x_{j,a}(y)=f_{t_j}(y_j-a/q)\). A circuit in the same model, with these table entries its only nonconstant inputs and with constants allowed to depend on the given \(C,t_j\), computes the known uniform-input forward density **exactly for all real \(y\)** only if its formal polynomial is exactly \(P_C/|C|\). Consequently the same circuit size bounds apply, even if the circuit was not promised to be multilinear or designed for independent formal tables.

For the image code \(C=\{(A_i s)_i:s\in R\}\) of \(\ell\ge2\) fixed independent uniform public rows at fully split odd fields, with high probability
\[
                   q^{\,n-3d}\ \le W(C)\le q^n,\qquad
                  d=\left\lceil(\ell+3)n/\log q\right\rceil .     \tag{4}
\]
Thus the model of exact nonnegative arithmetic on the given heat tables needs \(q^{\,n-O_\ell(n/\log q)}\) gates there. This is a **model-specific** restriction and is compatible with the typical polynomial approximation in Theorem 1.

## 3. Proof of the typical accuracy guarantee

We use the focused notation and projection estimates from [the growing-prime Shannon-window proof](ring-lwe-growing-prime-shannon-window.md), §§2–5, with a stronger error target and an exact correction for rank-defective public designs. The common residue field size is \(Q=q^f\), \(g=n/f\), \(Q\ge2n+1\). Given the actual fine phase \(u\), the noise digit source on \(R^\ell\) has the given product distribution \(p_u\). Projecting it modulo the public image is equivalent for TV to the original mixture/reference comparison conditional on \(u\), since the uniform image shift makes the law constant on the cosets.

Let \(D\subseteq[g]\) be the public CRT slots where the whole \(\ell\)-vector of coefficients is zero, and set \(j=|D|\). Conditional on this exact set, the other slots are independent uniform nonzero \(\ell\)-vectors. The quotient has size \(L_D=Q^{(\ell-1)g+j}\). For any retained subprobability \(p\) on \(R^\ell\), its projection \(p_A\) modulo the given image at such a design satisfies
\[
 \mathbb E[L_D\|p_A\|_2^2\mid D]
   = Q^{\ell j} c^{g-j}
       \sum_{T\subseteq[g]\setminus D} W_0^{|T|}
                                      \|p_{D\cup T}\|_2^2,\qquad
 c=\frac{1-Q^{-1}}{1-Q^{-\ell}},\quad W_0=Q^{\ell-1}/c-1.         \tag{5}
\]
Here \(p_U\) in a subscript denoting a CRT subset \(U\) means projection onto those slots in all \(\ell\) rows. In a fixed zero public slot, a difference can be in the public image only if it is zero. In every remaining slot, the two collision types of the previous result apply, giving (5). Uniform input gives the exact normalized baseline
\(Q^{\ell j} c^{g-j}\sum_T W_0^{|T|}Q^{-\ell(j+|T|)}=1\).
No factorization of the conditional noise across CRT slots is assumed.

The event \(j\log Q>\Delta_n/2\) is smaller than every inverse power under the premise of Theorem 1: \(j\) is binomial with parameter \(Q^{-\ell}\), and the sum of its upper terms is at most
\(\sum_{k:\ k\log Q>\Delta_n/2}(g Q^{-\ell})^k\), with \(g\le Q\). We can ignore this event in (1). Also \(\Delta_n=O(n)\) uniformly on the compact heat scale by the scalar asymptotic. Thus each remaining pattern has \(j/g=O(1/\log q)\). For slow primes \(q<(\log n)^{20\ell}\) even \(j\ne0\) has probability smaller than every inverse power: the repeated-block bound gives \(\log Q\ge n\log q/(q+1)\). Below in the slow case take \(j=0\).

For a retained design pattern \(D\), set \(\tau_D=\log L_D\), and choose \(\gamma=(4B+20)\log n\). Remove the full input atoms of joint conditional surprisal below \(\tau_D+\gamma+C_*\), with the constant \(C_*\) of the earlier proof. The mean exceeds this threshold by at least \(\Delta_n/2-O_B(\log n)\). The centered scalar surprisals have a common exponential moment in a fixed neighborhood of zero uniformly on the given scale, with a bounded second derivative of their log moment-generating functions. To check this, at any fine phase let \(a=\pi^2/(q^2t)\) and use the shifted one-dimensional integer Gaussian lifted digit. After subtracting \(\frac12\log(\pi/a)\), its surprisal after folding lies between \(-O(1)\) and \(a(K+u)^2+O(1)\), by the periodized Gaussian maximum bound and the lifted atom bound. The latter has a uniform exponential moment by the two theta sums at \(a\) and a fixed fraction of \(a\). The same holds after averaging over phase and centering. Taking \(K_B\) large enough in the Chernoff bound gives full discarded mass at most \(O(n^{-4B-20})\).

As in the previous proof, leave the projections with \(|U|\le b_0g\) unclipped, \(b_0=1/(24\ell)\). For \(U=D\cup T\) outside this class, clip the original projected atoms at the conditional quotient rate
\[
 \tau_U=(\ell-1)|U|\log Q+j\log Q,\qquad
 \gamma_U=\gamma+\log\binom gs+2\log(s+1)+\log 2,\quad s=g-|U|.
\]
The full cutoff is at least this formula's choice for \(s=0\). For each clipped term of (5), the maximum-atom bound and
\[
 Q^{\ell j} c^{g-j} W_0^{|T|} e^{-\tau_U}
       =c^{g-j-|T|}(1-cQ^{-(\ell-1)})^{|T|}\le1
\]
make the total normalized collision contribution at most \(e^{-\gamma}\) (there are at most \(\binom gs\) projections with each \(s\)).

We detail why the discarded mass beyond the full cutoff is smaller than every inverse power, uniformly in these \(D\). At an intermediate projection \(b_0\le |U|/g,1-|U|/g\), the previous min-entropy estimate from the stable annihilator theta peak has slack \(c_\ell n\log q-o(n\log q)\). The extra \(j\log Q=O(n)\) does not alter that. Near the full projection, the threshold difference stays
\(\tau_D-\tau_U=(\ell-1)s\log Q\). Thus the affinity estimate and the allowed-loss thresholds of §3 in the Shannon-window proof apply verbatim. In the fast case the common affinity bound \(e^{-c q^{2/\ell-2b_0}}\) pays for the subsets \(s\le g^{a_\ell}\), by the same choice of \(a_\ell<2/\ell-2b_0\). For \(s>g^{a_\ell}\) retain this affinity bound instead of dropping it: the sum of the remaining factors \((s+1)\binom gs^{3/2}Q^{-(\ell-1)s/2}\) is bounded (and tends to zero if that range is nonempty and \(g\to\infty\)); bounded \(g\) costs only a constant. In the slow case, after replacing full dimension by the repeated base, the affinity bound is at most \(\exp(Cn e^{-c q^{2/\ell-2b_0}})\), while the allowed-loss suppression in each nonempty missing set supplies at least \(e^{-c' n\log q/(q+1)}\), dominating \(2^g\). This yields a superpolynomial bound in both cases.

For low projections no cutoff concentration argument is necessary: the retained source mass is almost one. In the fast case all low-projection **unclipped** peaks in (5) are at most \(Q^{-\ell |U|}(1+n^{-\omega(1)})\) uniformly in fine phase, by the centered Fourier inequality and the stable annihilator bound of that same proof: its determinant exponent is \(1-|U|/g\ge1-b_0>1/\ell\), well into the large-heat regime. For the squared mass of any retained projection, the same upper bound holds since its total mass is at most one. Sum against the exact baseline in (5), to get \(1+n^{-\omega(1)}\) as a bound for the low-projection contribution. In the slow case the empty projection gives at most one, and the nonempty contributions are bounded by
\(\exp(Cn e^{-c q^\eta})[(1+Q^{-1})^g-1]=n^{-\omega(1)}\)
for some \(\eta>0\), using the repeated-base peak bound. Subtracting the squared retained mass costs at most twice the mean discarded mass, because \(0\le c_u\le1\) implies \(1-c_u^2\le2(1-c_u)\). Thus the expected squared collision excess is \(O(n^{-4B-20})+n^{-\omega(1)}\) uniformly over the good \(D\). The TV bound (7) of the previous proof costs at most its square root plus the discarded mass. Averaging over \(D\), and adding the superpolynomial public bad-pattern probability, proves (1).

To realize the stated bit computation, for supplied rational \(y,t\), evaluate \(\log G_t(y)\) to error \(n^{-b}/4\). Each scalar heat time \(q^2t\to\infty\); the Fourier tail is Gaussian and its value is uniformly bounded away from zero. This needs only polynomial time in \(N\), \(\log q\), the rational input and the requested bits. For either law \(P=F_{A,t}\) or \(Q_1=G_t\), an event \(|\log(F_{A,t}/G_t)|>\delta\) has probability \(O(\operatorname{TV}(P,Q_1)/\delta)\) under either law for \(0<\delta\le1\), by splitting at ratios \(e^\delta,e^{-\delta}\) and integrating the corresponding positive and negative differences. Design averaging and larger \(B\) give the claimed arbitrary inverse-polynomial failure.

For finite-bit rounding, \(|(\log f_t)'(x)|\le C/t\) on the circle for \(t\le1\): differentiate the positive Poisson sum and average \(|x+k|\), reducing \(x\) to \([-1/2,1/2]\). That weighted average is uniformly bounded by the nearest-translate comparison and a Gaussian tail. The same bound, coordinatewise, applies to the log of any mixture of products of these translates, including \(F_{A,t}\) and the scalar grid averages in \(G_t\). Thus a per-coordinate rounding error at most \(c\,t n^{-b}/N\) changes either log by at most \(n^{-b}/4\). Since \(t\asymp q^{-2/\ell}\), the required bits are \(O_b(\log n+\log q)\). This statement gives a numerically evaluable **approximation of a fully specified known law** on typical points; it is not evaluation at every assigned point, not a posterior, and not an algorithm that learns from a supplied noisy observation.

## 4. A shared monotone circuit still sees the three-way constraint width

Treat the table entries first as free variables. Drop zero or unproductive gates (gates not appearing in any positive monomial derivation at the root). Any remaining gate has a **fixed footprint** of table blocks: every monomial at that gate uses exactly one variable from each block in its footprint and none from outside. To see this, choose a productive context monomial multiplying the gate along a root derivation. Every monomial of the gate combines with that context, since the operations are nonnegative; their block-degree vectors must all add to the all-ones block-degree vector of (2). Thus product children have disjoint footprints and sum children have the same footprint.

For a productive multiplication gate \(g\) with nonempty product-child footprints \(S_1,S_2\), take all its productive contexts. Equivalently cut the circuit at \(g\) and replace its output by an indeterminate \(z\). The coefficient of \(z\) in the resulting output is a nonnegative polynomial whose monomials use exactly the remaining coordinate blocks \(S_3\). No positive term has power \(z^2\) or higher, since on substitution it would use a block of the nonempty footprint at least twice. Let the supports of the child polynomials and the context polynomial be identified with symbol tuples on \(S_1,S_2,S_3\). Their Cartesian product is contained in \(C\), as all terms occur without cancellation. For any three-way rectangle contained in \(C\), fixing the other two parts and subtracting shows that differences in the first part belong to \(C[S_1]\), and likewise for the other parts. Its cardinality is therefore at most \(\prod_i|C[S_i]|\).

For each word in the output choose one of its positive derivations, expanding the circuit into a parse tree along that derivation and pruning sum gates and scalar-only factors. A nonempty-footprint gate cannot be repeated in that parse, since this would repeat its coordinate. The multiplication structure has the \(N\) coordinate leaves, and suppressing its degree-two root gives a cubic tree. If the maximum leaf alphabet already attains \(W(C)\), at least \(W(C)\) distinct input nodes are needed. Otherwise the cubic tree must have an internal vertex with \(L_v\ge W(C)\). That vertex comes from a multiplication gate with exactly the three footprints of this partition into its two children and context. Therefore every word in \(C\) is covered by a context rectangle of at least one such gate, and each rectangle covers at most \(|C|/W(C)\) words. One actual gate gives one rectangle regardless of how many times it is shared across different derivations; that is why the argument covers circuits. The covering count gives at least \(W(C)\) nodes in total.

For the upper bound, for each tree edge \(e\) with one side \(S\) use state group \(C/(C[S]+C[\overline S])\). At an internal node the jointly allowed incident states are the image of \(C\); the kernel consists exactly of the sum of the three subgroups supported in the separate parts. Indeed membership in all three cut kernels means each separate part of the word is in \(C\), and the converse is immediate. Thus the local tuple count is \(L_v\). At a leaf, the jointly allowed symbol and state have exactly \(|\pi_j C|\) options, because the leaf state is fixed by the displayed symbol. A collection of allowed local tuples agreeing on an edge glues across that edge: if words on the two sides have equal state, their difference is a sum of words supported on the two respective sides; splicing the designated two restrictions gives a word in \(C\). The states of edges strictly within either side remain unchanged since the alteration lies outside their inner cut. Inductively this proves that every accepted assignment comes from a unique \(C\)-word. Sum-product on this tree therefore computes (2) with \(O(NW(C))\) gates. In the field case the state quotients and vertex image spaces come from linear maps on \(C\); Gaussian elimination gives their bases, and each image is enumerated directly rather than enumerating all \(C\)-words. This gives the stated construction cost and the positive tractability bound whenever the decomposition is supplied.

For (4), recall [the fully split rank theorem, eq. (4)](ring-lwe-fully-split-tree-width.md): simultaneously for every coordinate set \(S\), the rank of the column restriction of a generator of \(C\) is at least \(\min(n,|S|)-d\); also \(\dim C=n\) on the stated likely event. In every cubic tree there is a leaf-weight centroid vertex whose components all have at most \(N/2\) leaves (orient an edge toward a side of weight more than half, and take a vertex with no such outgoing edge). The centroid is internal for \(N>2\). For each of its three parts \(S_i\), the complement has at least \(N/2\ge n\) coordinates, so rank-nullity gives \(\dim C[S_i]\le d\). Its \(L_v\) is at least \(q^{n-3d}\) in every tree, while every \(L_v\le|C|=q^n\). This yields (4), including two rows, where the edge-state width limit alone was only \(2n/3\).

## 5. Exact scalar heat curves do not weaken this lower bound

For \(t>0\) the scalar series \(f_t(z)\) is entire and has the elementary quasi-period identity obtained by completing the square in its Fourier index:
\[
                   f_t(z+i t m/\pi)=e^{t m^2-2\pi i m z}\, f_t(z)
                            \qquad(m\in\mathbb Z).              \tag{6}
\]
Let a nonnegative arithmetic circuit have formal polynomial \(Q(x)\), and assume it is the uniform-input density \(P_C(x(y))/|C|\) for all real \(y\) with the supplied heat tables. Fix the other \(N-1\) real coordinates at zero, and use the one-variable identity theorem in \(y_j\). At \(y_j=i t_j m/\pi\) for \(m\in q\mathbb Z\), (6) scales every table entry of block \(j\) from its strictly positive value at zero by the same real scalar \(e^{t_j m^2}\). The density on the right is linear in this scalar because it has block degree one. Thus the restriction of the nonnegative polynomial \(Q\) at this positive basepoint is linear in the scaling variable, at infinitely many distinct values. Every nonzero coefficient of \(Q\) contributes positively there, so every monomial must have block degree exactly one in block \(j\). Apply this argument to each block separately. In the remaining block-multilinear polynomial identity, the functions \(f_{t_j}(y-a/q)\) for \(a\in\mathbb Z/q\) are linearly independent: their first \(q\) Fourier modes give the finite Fourier matrix multiplied by strictly positive coefficients. Independence of the tensor products over all separate \(y_j\) now shows \(Q=P_C/|C|\) formally. This proves the exact heat-table restriction with no syntactic multilinearity promise.

## 6. Prior art and scope

The tree-width definition and sum-product upper bound belong to the classical [Forney/Kashyap tree-realization framework](https://arxiv.org/abs/0711.1383), and the monotone context idea is in the tradition of [Jerrum–Snir, *Some Exact Complexity Results for Straight-Line Computations over Semirings*](https://snir.cs.illinois.edu/listed/J7.pdf). [Cavalar–Kumar–Rossman, *Monotone Circuit Lower Bounds from Robust Sunflowers*, Theorem 7](https://link.springer.com/article/10.1007/s00453-022-01000-3) use a high-distance code and a balanced two-way rectangle lower bound for a code polynomial. [Komarath–Pandey–Rahul](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2022.83) relate a graph treewidth parameter to monotone complexity of different, graph homomorphism polynomials. Here the cost parameter is the actual three-way local constraint width of an arbitrary supplied subgroup, obtained by using an entire parse tree rather than one balanced bisection; the analytic step transfers it to actual positive wrapped heat curves. The earlier [coefficient forward tree result](ring-lwe-continuous-forward-tree.md) gives evaluation within a supplied tree architecture; its edge width by itself is not a lower bound for arbitrary shared arithmetic circuits.

The typical result uses the sharp Shannon geometry in the previous note but gives a quantitative computational consequence in the \(O(\sqrt{n\log n})\) information-margin regime, including rare dimension defects that cannot be ignored at arbitrary inverse-polynomial precision. It is distinct from a tree-width contraction or a finite precision approximation at predetermined worst-case points. These are positive forward calculations and an exact semiring barrier; they do not preclude signed cancellation, nonlinear extra primitives, approximate circuits outside the stated model, or any general classical/quantum Ring-LWE algorithm. No target or deployed input is studied.
