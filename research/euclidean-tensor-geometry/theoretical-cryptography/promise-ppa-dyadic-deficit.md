# Exact dyadic-deficit criterion for a PPA promise reduction

**Scope.** This is a statement about an abstract total search oracle and a distribution of pairs of primes. It gives no ordinary polynomial-time algorithm for finding factors, supplies no implementation of the oracle, and does not concern any concrete system or instance. The prime-factor statistics below are used to prove a promise and to measure its coverage; the reduction is not given these statistics.

For an odd \(n>1\) and a unit \(a\bmod n\) with Jacobi symbol \(+1\), let \({\sf FacRoot}(n,a)\) be the total search relation returning either a nontrivial divisor of \(n\) or a square root of \(a\bmod n\). [Jeřábek, Definition 3.1 and Theorem 3.4](https://users.math.cas.cz/~jerabek/papers/factor.pdf) proves \({\sf FacRoot}\in{\sf PPA}\). His Lemma 3.11 already gives the chain starting at \(-1\) that either yields a factor or stops at a Jacobi-negative unit. We determine exactly when the square-root-chain analysis forces the factor outcome, extend the analysis to arbitrary seeds, and calculate the coverage of finite predetermined seed sets.

## 1. Exact criterion against all oracle choices

Write \(n=\prod_{i=1}^r p_i^{e_i}\) and fix a seed \(a\) coprime to \(n\). Put
$$
 w_i=v_2(p_i-1),\qquad
 h_i=v_2\big(\operatorname{ord}_{\mathbf F_{p_i}^*}(a\bmod p_i)\big).
$$
Call a component active if \(h_i>0\). The abstract chain has state \(a\) initially, advances by any square-root outcome of \({\sf FacRoot}\) when the Jacobi symbol permits the query, and terminates at any divisor outcome or at a Jacobi-negative state. A factor guarantee means that every valid sequence of oracle replies has a divisor outcome within a number of calls polynomial in the input length. No other information is extracted from an oracle transcript here.

**Theorem 1.** If at least one component is active, set \(T=\min_{h_i>0}(w_i-h_i)\). The chain forces a divisor for every choice of replies if and only if both conditions hold:
$$
 \sum_{\substack{i:h_i>0\\w_i-h_i=T}}e_i\equiv0\pmod 2,\qquad
 \text{no }i\text{ satisfies }h_i=0,\ e_i\text{ odd},\ w_i\le T.
$$
If they hold, at most \(T+1\) calls suffice. If no component is active there is no forced factor outcome for this chain.

At an odd prime power, the existence of a square root is equivalent to existence modulo the prime (by simple-root lifting), and the \(2\)-part of a unit's order is unchanged by reduction to the prime. In the cyclic prime-field unit group, an element with order-valuation \(h\) is a square if and only if \(h<w_i\). If \(0<h<w_i\), both of its square roots have order-valuation \(h+1\). If \(h=0\), one root has order-valuation zero and the other has order-valuation one. These alternatives lift at the prime power, and are independent between components by the Chinese remainder theorem.

Thus an initially active component reaches its nonsquare state at the exact time \(w_i-h_i\), with the start counted as time zero. An inactive component can stay inactive or become active by a root choice. If it first becomes active at time \(j\ge1\), then it reaches its nonsquare state at time \(j+w_i-1\); the earliest such time is \(w_i\). A state has no square root just when some component has reached its nonsquare state; at the first such time its Jacobi sign is \((-1)\) to the sum of the \(e_i\)'s over those components.

If the two conditions hold, any earlier obstruction before \(T\) involves only inactive components with even exponent, hence has Jacobi symbol \(+1\). At \(T\), the initially active obstruction has even weighted multiplicity, and all newly obstructing components also have even exponents. Consequently the first nonsquare state always permits the query, forcing its divisor outcome. Before that state all components are squares, so its Jacobi symbol is \(+1\); earlier voluntary divisor outcomes only help.

Conversely, if the first condition fails, take odd-order roots on all inactive components until \(T\), giving a Jacobi-negative first obstruction. If the first condition holds but the second fails, activate one offending inactive component at the first step and keep the others inactive. It contributes an odd exponent: if \(w_i<T\) it first obstructs alone, and if \(w_i=T\) it flips the parity at \(T\). Both paths are feasible because every component is locally a square before the stated obstruction. Without initially active components, keeping every component of odd order gives an indefinitely extendible factor-free path. These are statements about admissible replies, not about any chosen implementation of the oracle.

For distinct odd primes \(p,q\), Theorem 1 reduces to: **both components are active and their deficits \(w_i-h_i\) are equal**. In particular, the seed \(-1\) works for \(pq\) exactly when \(v_2(p-1)=v_2(q-1)\). More generally for \(-1\) on arbitrary odd \(n\) the condition is that the smallest shell \(w=\min_{p\mid n}v_2(p-1)\) has even total exponent. This is equivalent to \(v_2(n-1)>w\), by multiplying the prime powers modulo \(2^{w+1}\).

The promise search "find a nontrivial divisor" on a forcing family has a deterministic polynomial-oracle reduction to \({\sf FacRoot}\) using only \(n\) and the specified seed(s). Each seed requires at most \(1+\lfloor\log_2 n\rfloor\) calls under the model; an unpromised chain may be truncated at that length without affecting the guarantee. Every input, residue and Jacobi-symbol computation has polynomial bit size. By [Buss–Johnson, *Propositional proofs and reductions between NP search problems*](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/NPSearch/) §6 proves that the standard class \({\sf PPA}\) is closed under polynomial-time adaptive Turing reductions, yielding the claimed abstract promise reduction to a single PPA-complete relation. If needed, totalize the promise search by allowing, in place of a divisor, verifiable root-only transcripts for all prescribed seeds ending at a Jacobi-negative state or at the cap. Those transcripts cannot be valid on the forcing promise. The promise is not being recognized in polynomial time, and \({\sf PPA}\) is not asserted to have a polynomial-time solver. For semiprimes a nontrivial divisor determines the prime decomposition; for arbitrary composite inputs no recursion preserving the promise is claimed.

## 2. Coverage of a finite menu on pairs of large primes

Take the seed \(-1\) and \(m\) distinct fixed odd rational primes \(\ell_1,\ldots,\ell_m\). Here a menu *covers* \(pq\) if at least one seed individually forces a divisor in the above model. Consider \(p,q\) chosen independently and uniformly among primes in disjoint intervals \([aX,bX]\), \([cX,dX]\), where \(0<a<b<c<d\) are fixed. In particular both primes go to infinity, their sizes are comparable, and their difference is of order \(X\).

**Theorem 2.** The exact limiting failure fraction for this menu is
$$
 F_m=2\sum_{k\ge1}4^{-k}\left(\frac23+\frac{4^{-k}}3\right)^m
 =\frac{2}{3^m}\sum_{j=0}^{m}\binom m j\frac{2^{m-j}}{4^{j+1}-1}.
$$
Thus the coverage is \(1/3\) with \(-1\) alone and \(23/45\) with \(-1\) and one odd prime seed. The formula is independent of the values of the distinct fixed odd primes. It does not claim any success criterion for other procedures using several transcripts jointly.

For a prime \(p\) let \(t=v_2(p-1)\). Given \(t\), the deficit of an odd prime seed is the largest \(j\le t\) such that the seed is a \(2^j\)-th power in \(\mathbf F_p^*\); the value \(j=t\) means inactive. Indeed writing the seed as a power of a generator makes this exactly the truncated \(2\)-valuation of its exponent, which is \(t-h\). For fixed \(t\), put
$$
 L_t=\mathbf Q(\zeta_{2^{t+1}}),\qquad
 K_t=L_t\bigl(\ell_1^{1/2^t},\ldots,\ell_m^{1/2^t}\bigr).
$$
The degree \([K_t:L_t]\) is \(2^{tm}\). In an inductive proof, all previously adjoined splitting fields are unramified at the new odd prime \(\ell_i\): the discriminants of the corresponding binomials permit ramification only at their own primes and at \(2\), and the cyclotomic field is unramified at \(\ell_i\). Therefore the new polynomial \(X^{2^t}-\ell_i\) is Eisenstein at any place above \(\ell_i\) of the preceding field. This proves the full degree and the independence of the \(m\) cyclic Kummer coordinates. The extension \(K_t/\mathbf Q\) is Galois.

The condition \(v_2(p-1)=t\) fixes the cyclotomic Frobenius to \(1+2^t\bmod 2^{t+1}\), which acts trivially on \(\mu_{2^t}\). On any fixed corresponding Frobenius lift \(g\), the Kummer action on each chosen root is multiplication by a \(2^t\)-th root of unity, with exponent \(u_i\in\mathbf Z/2^t\mathbf Z\). The lift set runs through all tuples \(u_i\) exactly once, by the full degree. The condition that \(\ell_i\) is a \(2^j\)-th power in the residue field is exactly \(2^j\mid u_i\): a root of its degree-\(2^j\) binomial is fixed, and the relevant roots of unity are fixed. These conditions are conjugacy invariant. Chebotarev's density theorem therefore makes the \(u_i\)'s conditionally uniform and independent for these residue tests. In particular each active deficit value \(j=0,\dots,t-1\) has probability \(2^{-j-1}\), and the inactive probability is \(2^{-t}\).

The limiting probability of \(t=k\) is \(2^{-k}\) by prime distribution in the fixed progression \(p\equiv1+2^k\bmod 2^{k+1}\). This applies in each fixed dilated interval. Conditional on \(t\) for \(p\) and \(s\) for \(q\), one odd prime seed succeeds with probability
$$
 \sum_{j=0}^{\min(t,s)-1}4^{-j-1}
 =\frac13\bigl(1-4^{-\min(t,s)}\bigr).
$$
The events for distinct odd prime seeds are independent under this conditional law. If \(t=s\), \(-1\) already succeeds. The total probability for \(t\ne s\) and \(\min(t,s)=k\) is \(2\cdot4^{-k}\). Multiplying the \(m\) conditional failures and summing gives the first formula. Expanding the binomial and summing the geometric series gives the second. Passing from fixed \(t,s\) to all \(t,s\) requires no uniform Chebotarev estimate: the tail for \(t>T\) or \(s>T\) is bounded in the limit by \(2\cdot2^{-T}\) via the single fixed progression modulo \(2^{T+1}\), and \(T\) can then tend to infinity.

For fixed \(m\) the criterion is unconditional. One may make its limiting coverage arbitrarily close to one by increasing \(m\); even an arbitrarily slowly growing initial prime menu with polynomial bit budget has limiting coverage one, by comparison against every fixed initial menu. No uniform rate for growing fields is asserted, and no novelty is claimed for density-one applicability of various older small-witness reductions. The additional information here is the exact finite-menu forcing law, including all *positive* matched deficits rather than just common quadratic nonresidues.

## 3. Positive deficits beyond fixed quadratic tests

The extension is not confined to the same valuations or to quadratic nonresidue seeds. Fix an odd prime \(\ell\), a finite set \(A\) of nonzero rational numbers (it may include \(\ell\)), an integer \(k\ge1\), and two distinct integers \(t,s\ge\max(3,k+2)\). There are prime sets of positive density with valuations \(t,s\), respectively, on each of which every probe from \(A\) is a square and \(\ell\) is a \(2^k\)-th power but not a \(2^{k+1}\)-th power. Consequently the seed \(\ell\) forces on the cross-family of pairs, although \(-1\) does not, and a fixed direct test requiring a common nonsquare from \(A\) cannot apply.

To verify the density claim, choose \(R>\max(t,s)\) and put
$$
 F=\mathbf Q\bigl(\zeta_{2^R},\sqrt{\ell},(\sqrt a)_{a\in A}\bigr),
 \qquad K=F(\rho),\qquad \rho=\ell^{1/2^{k+1}} .
$$
At the odd prime \(\ell\), the multiquadratic extension has ramification index at most two, since its tame inertia is cyclic of exponent two. The \(2\)-power cyclotomic extension is unramified there. As \(\sqrt\ell\) already ramifies, the index in \(F\) is exactly two, giving normalized valuation \(v(\sqrt\ell)=1\). Thus \(X^{2^k}-\sqrt\ell\) is Eisenstein over \(F\) at this prime and is the minimal polynomial of \(\rho\) over \(F\). The field \(K/\mathbf Q\) is Galois since it contains all the conjugate radicals and both defining base fields are Galois.

For \(v=t\) or \(v=s\), the cyclotomic automorphism \(1+2^v\) is compatible with the identity on the multiquadratic part: the intersection is inside the maximal exponent-two subextension \(\mathbf Q(\zeta_8)\) of \(\mathbf Q(\zeta_{2^R})\), and \(v\ge3\). Extend the corresponding automorphism of \(F\) to \(K\) by \(\rho\mapsto-\rho\), using the minimal polynomial just proved. It fixes \(\mu_{2^{k+1}}\) because \(v\ge k+2\). Its conjugacy class has the same actions on the base fields and takes \(\rho\) to \(-\rho\): another automorphism first multiplies \(\rho\) by a \(2^{k+1}\)-th root, which is fixed by the indicated automorphism. Hence the class fixes every root at depth \(k\) and no root at depth \(k+1\), while fixing all the specified quadratic probes. Chebotarev gives the two desired positive densities. In either class the deficit of \(\ell\) is exactly \(k\) and the component is active. This comparison is against an arbitrary fixed *finite* set of direct quadratic probes; it does not assert separation from growing input-dependent panels such as those considered in Jeřábek's Theorem 3.10.

## Verification and limitations

An exhaustive abstract-state check compared the criterion of Theorem 1 against all legal transitions on 128,598 small tuples of cyclic \(2\)-order levels and exponent parities, including initial inactivity and adversarial activation. Twelve rational controls checked the two expressions for \(F_m\) by comparison with truncated series and a rigorous tail bound. These are finite combinatorial checks, not oracle implementations or empirical factoring tests.

Jeřábek already supplies the square-root-or-factor relation, its PPA membership, the chain from \(-1\), and unconditional PPA membership for other promised families (Theorem 3.10); his main general reductions use randomization or GRH for derandomization. The new scope here is exact forcing irrespective of replies, explicit finite-menu coverage on double-large-prime families, and separated positive-deficit classes. This does not give a deterministic reduction on *all* inputs, a polynomial solver for the oracle, or an unconditional polynomial-time factorization theorem.
