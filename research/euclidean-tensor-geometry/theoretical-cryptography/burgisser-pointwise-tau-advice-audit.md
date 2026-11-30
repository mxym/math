# Pointwise arithmetic size does not supply length advice

This note audits a change of quantifier in Peter Bürgisser's [*On Defining Integers and Proving Arithmetic Circuit Lower Bounds*](https://doi.org/10.1007/s00037-009-0260-x), computational complexity 18 (2009), 81–103, Lemma 3.4 and Corollary 3.9. The [author's full-text version](https://www.researchgate.net/publication/226946788_On_Defining_Integers_And_Proving_Arithmetic_Circuit_Lower_Bounds) has the same issue as Lemma 3.3 and Corollary 3.6 in the [earlier ECCC version](https://eccc.weizmann.ac.il/report/2006/113/download/). A unary-index variant occurs in Proposition 2.6 of [*Intractability of Hilbert's Nullstellensatz implies algebraic hardness of permanent*, arXiv:2606.25121v2](https://arxiv.org/html/2606.25121v2#S2.SS4); it is also present in [v1](https://arxiv.org/pdf/2606.25121v1). The conclusions as stated do not follow from pointwise size, even for a computable family. The explicit monomial application in the newer paper does have the stronger premise it needs.

Here \(\tau(A)\) denotes the size of a shortest constant-free, division-free straight-line program for the integer \(A\), starting from \(1\). The issue is about binary bit cost and the input-dependence of the program descriptions, not about the number of gates needed once an appropriate description is already supplied. None of the results below is a factorization algorithm, a complexity bound for factoring, or a result about a concrete cryptographic input.

## 1. Which choice is permitted?

For a binary language \(L\), membership in \({\rm P}/{\rm poly}\) is witnessed by one fixed polynomial-time decider and one polynomial-length string \(\alpha_m\) shared by **all** inputs of length \(m\). The same advice convention applies to \({\rm CH}/{\rm poly}\) with a counting-hierarchy decider. In particular, the 2009 paper itself uses \(\alpha(|z|)\) in the proof of Lemma 2.6.

A bound on \(\tau(a(N))\) gives
\[
 \forall N\ \exists P_N\quad
       {\rm value}(P_N)=a(N),\qquad |P_N|={\rm poly}(\log N).
\]
The encoding length of a gate list is polynomial in its number of gates, since the operands of each gate are chosen from among earlier gates. Given the list \(P_N\), its residue modulo a supplied prime \(\ell\) of \(O(\log N)\) bits can indeed be evaluated in polynomial bit time. But the list depends on the **value** of the binary index \(N\); it is not a single \(\alpha_m\). The displayed proof of the 2009 lemma uses exactly this value-keyed \(P_N\) as advice. Nothing in the pointwise bound guarantees an efficiently selectable shared description. With conventional binary indices, there are exponentially many \(N\)'s of one bit length.

The 2026 paper switches the outer index \(n\) to unary but permits \(0\le k<2^{p(n)}\), with \(k\) in binary. Its bound is pointwise in **both** indices. Two programs of size one already suffice to encode an arbitrary Boolean table on the inner index \(k\). Taking \(n\) in unary therefore does not solve the selection problem. The contrast with the nonuniform treatment of the explicitly supplied coefficient index in Corollary 4.3 is that a choice depending only on \(n\), unlike an arbitrary choice for every \(k\), can be included in advice of polynomial length.

## 2. A computable counterexample, with an average-case gap

We first give a self-contained diagonalization. There is a Boolean language \(H\), decidable in deterministic space \(2^{O(m)}\) at input length \(m\), such that for each \({\rm PSPACE}/{\rm poly}\) language \(L\),
\[
 \Pr_{w\in\{0,1\}^m}[H(w)=L(w)]
       < \tfrac12+2^{-\lfloor m/8\rfloor}
 \qquad\text{for all sufficiently large \(m\).}
\tag{1}
\]
Let \(Q=2^m\), \(A_m=2^{\lfloor m/2\rfloor}\) and \(\delta_m=2^{-\lfloor m/8\rfloor}\). At length \(m\), consider all deterministic machine descriptions of length at most \(m\) together with every advice string of length at most \(A_m\). Interpret them using a universal simulation, with a cutoff of \(Q\) simulated work cells and \(2^Q\) simulated steps; output zero on a timeout or an invalid machine. Each pair defines one \(Q\)-bit truth table. The number of such tables is at most \(2^{m+A_m+2}\).

The Hamming ball of radius \(\lfloor(1/2-\delta_m)Q\rfloor\) around any fixed table has at most \(2^{Qh_2(1/2-\delta_m)}\) elements, where \(h_2\) is the binary entropy. The deficit \(1-h_2(1/2-\delta_m)\) is at least \(2\delta_m^2/\log 2\), by the second derivative of entropy. Consequently
\[
 m+A_m+2+Qh_2(1/2-\delta_m)<Q
\]
for all large \(m\): the entropy deficit in the exponent grows like \(2^{3m/4}\), whereas \(A_m\le2^{m/2}\). Choose the lexicographically first table outside the union of these balls, and use any fixed table for the finitely many smaller lengths. This rule is computable in space \(2^{O(m)}\): one can hold a candidate table, scan bounded machine/advice pairs and simulate on each word to count disagreements, using a \(Q+1\)-bit step counter. Any fixed \({\rm PSPACE}/{\rm poly}\) decider has a finite machine description and, on inputs of length \(m\) with its polynomial-length advice, uses \({\rm poly}(m)\) cells and at most \(2^{{\rm poly}(m)}\) steps by the configuration bound. It belongs to the clocked list at each sufficiently large length. Thus (1) holds. This is a diagonal language, not a claim about the complexity of a naturally specified arithmetic sequence.

For the **2009 binary index**, write \(N(w)\) for the positive integer with canonical binary representation \(1w\). Define the strictly increasing positive sequence
\[
 a(N(w))=2^{2N(w)}+H(w).
\]
Its bit length is \(2N(w)+1\), and \(\tau(a(N))=O(\log N)\): the power is obtained by repeated squaring with the binary exponent \(2N\), and either no last addition or a single last addition realizes the given choice. The residue of \(a(N(w))\) modulo \(2\) and its lowest magnitude bit both equal \(H(w)\). The paper's allowed prime range \(\ell<N^{2c}\) includes \(\ell=2\) for all sufficiently large \(N\), for example with \(c=3\) in the size bound. Hence \({\rm CR}(a)\notin{\rm P}/{\rm poly}\), and \({\rm Bit}(a)\notin{\rm CH}/{\rm poly}\), since either membership would compute \(H\) in \({\rm PSPACE}/{\rm poly}\) by the single fixed-coordinate query. The sign is trivial. Alternatively \(a(N(w))=1+H(w)\) already gives constant \(\tau\) and the same separation, with a complemented least bit. The first choice shows that the issue persists for a monotone sequence of genuinely exponential bit length.

For the **2026 unary outer index**, choose \(p(n)=n+2\). For a word \(w\) of length \(n-1\) put
\[
 c_n(N(w))=2^{2^n}+H(w);
\]
on the other inner indices \(k<2^{n+2}\), put \(c_n(k)=2^{2^n}\). All entries are positive and have bit length \(2^n+1\le2^{p(n)}\). Starting from \(1\), form \(2\), use \(n\) squarings, and use at most one final addition. This proves \(\tau(c_n(k))\le n+2\) for every \((n,k)\). Nevertheless one query to the lowest magnitude bit on \((1^n,N(w))\) yields \(H(w)\), which is incompatible even with \({\rm PSPACE}/{\rm poly}\), let alone \({\rm CH}/{\rm poly}\). This bit has a fixed small address and works also under the sign-bit convention in the source. The example can instead be \(\{1,2\}\)-valued with \(\tau\le1\).

All these projections have polynomial-length outputs. Standard polynomial-time many-one closure for advice classes suffices even if a tuple encoding varies in length: for source length \(m\), concatenate the advice strings for all possible output lengths up to a polynomial in \(m\), with boundaries. The composition is still a length-advice computation. So both counterexamples, including the bound (1) on their designated bits, do not depend on a delimiter convention.

## 3. A valid replacement hypothesis and what the two papers use

A sufficient replacement is a **polynomial-time selector given length advice**: on each permitted index tuple, a fixed deterministic polynomial-time transducer using one polynomial-length string per total input length outputs a polynomial-length description of a correct constant-free program for that tuple. With this hypothesis:

- The residue language lies in \({\rm P}/{\rm poly}\), by polynomial-time evaluation of the described program modulo the supplied polynomial-bit prime. The query and selector lengths can be aligned by the same concatenation of advice for polynomially many lengths.
- The binary-bit language lies in \({\rm CH}/{\rm poly}\) by [Allender–Bürgisser–Kjeldgaard-Pedersen–Miltersen, *On the Complexity of Numerical Analysis*, Theorem 4.1](https://people.cs.rutgers.edu/~allender/papers/slp.pdf), applied to the **supplied** description and binary address. Their sign test belongs to \({\rm CH}\) as well; when needed one can use that test and negate the described output by appending gates before reading magnitude bits. The uniform version of the selector gives the uniform \({\rm CH}\) bound. There is no claim that producing the entire possibly exponentially long output is polynomial time.

A special case needs no search for a selector: if \(n\) is unary and there are only polynomially many admissible subsidiary indices \(k\) per \(n\), all of their pointwise descriptions fit in the length advice. For inputs of a total given length one can include the lists for every \(n\) at most that length. This is why unary \(n\) **alone** is sufficient for a single value \(a_n\) of polynomial \(\tau\), but does not cover the exponential table in Proposition 2.6.

In the **monomial application in 2026 v2, Proposition 4.8**, the specific numbers are \(\prod_i x_i^{k_i}\) with polynomially many, polynomial-bit \(x_i,k_i\). Here the stronger selector is genuinely uniform: a polynomial-time transducer writes each input integer as a short doubling/addition description and appends the gates for the given binary exponent and the product. It does not compute the expanded values. The resulting description can be passed directly to BitSLP. This supplies the uniform \({\rm CH}\) fact used at that line, which the general Proposition 2.6 did not justify. The positive example \(2^k\) also has directly decidable bits, independently of the invalid general statement. [Koiran–Perifel, *Interpolation in Valiant's theory*](https://perso.ens-lyon.fr/pascal.koiran/Publis/interpolation.pdf), Definitions 2.6–2.8 and Theorem 2.11, already uses the supplied-program bit theorem with the unary/binary distinction; no new bit-extraction theorem is claimed here.

The **2009 Main Theorem 1.2** implications for factorials and the specified polynomials are proved using the separately established counting-hierarchy definability of those concrete sequences (in particular Corollaries 3.11–3.12 and Theorem 4.1). They are not deduced from the universally quantified converse in Corollary 3.9. The counterexample therefore does not refute that main theorem or the newer main result. It identifies the missing selection condition, gives a counterexample robust even against approximate advice computations, and verifies an independent justification for the explicit monomial use. No conclusion about the uniform bit complexity of evaluating \(N!\) or factoring follows merely from the existence of short pointwise arithmetic programs.
