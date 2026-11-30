# A uniform prime-only divisor-cover reduction

This is a conditional reduction, not a construction of a divisor cover. It makes the data-generation requirement explicit and only needs coverage of primes, not coverage of all integers up to the scale. The modular enumeration works with nonproper sums of arithmetic progressions.

## Hypotheses and conclusion

For each scale \(H\) needed below, suppose a **uniform deterministic generator** supplies nonempty, disjoint finite sets \(S,T\subset\mathbb Z\), each specified as a sum of ordinary finite arithmetic progressions. An ordinary progression is specified by its integer start, step, and nonnegative last index; the sum of sets is the Minkowski sum. Let \(D_{\rm in}\) be the total bit size of these descriptions, \(r\) the total number of summands, and \(W=|S|+|T|\). All differences \(s-t\) are nonzero by disjointness. The stronger condition \(\min S>\max T\) also suffices.

Assume:

1. For every prime \(p\le H\), some \(s\in S,t\in T\) satisfy \(p\mid s-t\).
2. One uniform deterministic procedure, given the description and an exact difference \(|s-t|\), lists all of its prime divisors up to \(H\) in time at most \(F(H)\). No prime powers or larger prime divisors need be listed.
3. The generator runs in time \(G(H)\). In the all-input conclusion the data are available for \(H=\lfloor\sqrt N\rfloor\), or for a scale at least this large obtainable uniformly within the time bound. Factoring does not require verifying that the global coverage condition holds.

For \(N\ge 2\), these data suffice for deterministic prime factorization of \(N\) in time
\[
\widetilde O\!\left((G(H)+D_{\rm in}+rW+F(H))\operatorname{poly}(\log N)\right).
\]
Here and below \(\widetilde O\) suppresses polylogarithmic factors from sorting and arithmetic. In particular, if the generation, description and listing bounds are \(H^{\alpha+o(1)}\), \(r=H^{o(1)}\), and \(W\le H^{\beta+o(1)}\), the exponent is \(\max(\alpha,\beta)/2+o(1)\) for \(H=N^{1/2+o(1)}\). This is conditional on the stated data and is not a general-input runtime claim without those hypotheses.

## Output-sensitive enumeration modulo an integer

Fix any modulus \(m\), not assumed prime. To add a progression
\[
P=\{a+j b:0\le j\le d\}
\]
to a set of already enumerated residues \(U\subseteq\mathbb Z/m\mathbb Z\), first translate by \(a\). If \(b\equiv0\bmod m\), translation is the whole update and index \(j=0\) is a valid witness. Otherwise put \(g=\gcd(b,m)\), \(L=m/g\), and let \(c\) be the inverse of \(b/g\bmod L\). In an orbit with residue \(r_0\bmod g\), write an element after translation as \(r_0+gq\); the coordinate \(x=cq\bmod L\) makes adding \(b\) into adding \(1\) on the cycle of length \(L\).

For each predecessor, its attainable coordinates are therefore one cyclic integer interval starting at its \(x\), of length \(\min(d+1,L)\). Split a wrapping interval at the boundary, producing at most two ordinary intervals. Sort all intervals by the orbit and their lower endpoint. Sweep through them, emitting only the part of an interval not already emitted. Each emitted point \(y\) has a witness in the interval that emitted it: its predecessor is the source of that interval, and \(j=(y-x)\bmod L\), taken in \([0,L-1]\), is at most \(d\). Undo the orbit coordinate to obtain the output residue. This procedure gives exactly the union, not a list of its possibly repeated representations.

Maintain a predecessor pointer and an index for every output residue. Following pointers at the last stage recovers one actual integer element having that residue as a sum of selected original progression terms. The work at one stage, apart from reading and reducing the parameters, is the cost of sorting at most \(2|U|\) intervals plus work linear in the number of output residues, on \(O(\log m)\)-bit coordinates. Set cardinalities modulo \(m\) never decrease under addition of a nonempty set, because the sum contains a translate of the previous set. Thus for a sum of \(r'\) progressions with final residue-set size \(w\), the cost with witnesses is \(\widetilde O(D_{\rm in}+r'w\log(2m))\) bits of work. Retrieving one exact integer representative from its witness adds only the cost of the corresponding \(r'\) original arithmetic terms, with bit sizes bounded by the description lengths plus the chosen indices. Modulus one may be handled directly with a single residue and zero indices.

This proof does not multiply the sizes of the progression summands. For example, the sum of \(c'\) copies of \(\{0,1\}\) has \(c'+1\) elements but \(2^{c'}\) index tuples.

## The zero-difference distinction and the reduction

Keeping one arbitrary representative per modular class would not in general preserve nonzero differences if \(S\) and \(T\) could overlap. For example, \(S=\{a,a+N\}\), \(T=\{a\}\) admits a nonzero difference \(N\), but choosing \(a\) on both sides replaces it by an exact zero. Distinct index tuples would not themselves prove distinct integer values either.

Disjointness explicitly prevents that obstruction here. For every pair of chosen representatives the original integer difference is nonzero, including a difference whose residue modulo \(N\) is zero. Since replacing an integer by another representative of the same class modulo \(N\) preserves all congruences modulo divisors of \(N\), any prime divisor \(p\) of \(N\) covered by an original pair is still covered by the representative pair. No oracle is ever applied to the residue zero as an integer; the oracle input is the exact nonzero difference. An extension to arbitrary overlapping sets is not claimed.

Enumerate the residues and witnesses of \(S,T\) modulo the **initial** \(N\) once. Keep fixed lists of representatives thereafter; at a later divisor of \(N\), reduce those lists without discarding their witnesses. For any composite remaining divisor \(d_{\rm rem}\) of \(N\), some prime divisor is at most \(\lfloor\sqrt{d_{\rm rem}}\rfloor\le H\). Therefore the full rectangle of representative differences has product with gcd greater than one with \(d_{\rm rem}\). To compute such a product for a rectangle \(U'\times V'\) modulo \(d_{\rm rem}\), form the monic polynomial with roots the second list and evaluate it at the first list, then multiply its values. Product and monic remainder trees give quasi-linear cost in \(|U'|+|V'|\) over \(\mathbb Z/d_{\rm rem}\mathbb Z\); no field inverses are needed for the remainder divisions.

**Check primality at the beginning of every recursive call.** A prime is output immediately and \(1\) is ignored. Only for a composite remaining divisor \(d_{\rm rem}\) does the argument above guarantee a prime at most \(H\). Let \(g_0\) be the gcd for the full rectangle. If \(1<g_0<d_{\rm rem}\), recurse on \(g_0\) and \(d_{\rm rem}/g_0\), retaining multiplicities even when these two integers are not coprime. Otherwise \(g_0=d_{\rm rem}\).

In the second case maintain the invariant that \(d_{\rm rem}\) divides the product of the current rectangle. Bisect either list of the rectangle and compute the gcd of one child's product with \(d_{\rm rem}\). There are three cases:

* For a proper nontrivial gcd, recurse on the resulting two factors immediately.
* If the gcd equals \(d_{\rm rem}\), descend into that child.
* If the gcd is one, descend into the other child; its product is divisible by \(d_{\rm rem}\) by the invariant.

Thus, if the search reaches a singleton, the **exact nonzero** difference of that pair is divisible by all of \(d_{\rm rem}\). At least one of its prime divisors at most \(H\) is then a prime divisor of \(d_{\rm rem}\) and can be recovered from the assumed list, with divisibility verified. Remove its multiplicity and recurse on any remaining factor. Merely following a block with gcd greater than one would not suffice for a list restricted to primes at most \(H\): it might keep only a larger prime. The full-gcd invariant or immediate proper split avoids that mistake.

Each rectangle search has logarithmic depth in \(W\), and its costs use at most \(W\) representatives per evaluation. Each recursive split divides the multiset of prime factors, counted with multiplicity, into two nonempty parts; a listing step either terminates a branch or removes at least one such factor. Charging the removed factors as leaves gives \(O(\Omega(N))=O(\log N)\) total nodes. Primality tests take polynomial time in \(\log N\). The generator and initial enumeration run once, and a witness retrieval or listing call is needed at most once at a node. This proves the bound.

## Scope, sources, and finite checks

[Umans–Wang, arXiv:2511.10851, Conjectures 3.3 and 5.1, Theorem 5.5](https://arxiv.org/abs/2511.10851) give the closely related conditional framework, including the product evaluation technique. Their Appendix A.1 states a product-of-lengths equality for sums of progressions that does not hold for nonproper representations; the interval enumeration above is an alternative in the integer residue setting. Also, existence of objects on infinitely many scales alone does not give the uniform generator or scale accessibility assumed here. The note does not assert that either of these additional requirements follows from existence.

[He–Sahai, arXiv:2608.06681](https://arxiv.org/abs/2608.06681) prove a lower bound for a single progression satisfying the full divisor cover, using coverage of products of two small primes. That argument does not give a lower bound for the prime-only hypothesis here. This logical distinction does not prove that a short, efficiently listable prime-only cover exists, and the prime-only condition is not offered as a substitute for the finite-field polynomial factorization argument.

A finite modular arithmetic check compared 17,551 synthetic progression-addition stages to direct residue enumeration and verified 1,190,741 returned witness values. It included 7,373 nonunit-step stages and 6,830 stages with index bound at least a cycle length. An additional 7,110 synthetic product-list tests verified that the gcd search either yields a proper divisor or reaches a leaf divisible by the full tested integer; these include the unit-gcd branch and instances with repeated prime powers. These tests are not evidence for the unresolved cover hypothesis.
