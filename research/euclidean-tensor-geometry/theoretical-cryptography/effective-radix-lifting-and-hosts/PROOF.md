# The first-overflow threshold for guarded radix-lift fibres

## 1. Sharp fixed-radix theorem

Fix \(b\ge 2\) and a nonnegative integer coefficient bound B. A *lift* of a positive integer N is a nonzero polynomial with coefficients in \(\{0,\ldots,B\}\), positive leading coefficient and value N at \(X=b\). A *guard* is a fixed polynomial-time decidable set of explicitly encoded coefficient words, read low degree first. We count or recover only lifts accepted by the guard. Each guard is fixed before the input N arrives, and all running times below are bit costs.

**No overflow, \(B<b\).** Every N has at most one lift. Its admissibility, exact count and reconstruction are deterministic polynomial-time for every guard. Indeed the allowed coefficients are ordinary radix digits. Compute the canonical expansion, test that its digits lie in the alphabet and apply the guard. This remains true for \(B=0\), when every positive N has an empty fibre.

**First overflow, \(B=b\).** Every polynomial-time verifier admits a parsimonious realization as such a guard, already using only \(\{0,1,b\}\), on N determined by the instance and unchanged by the encoded witness. A single fixed guard has NP-complete nonemptiness and \(\#P\)-complete exact counting. The corresponding universal decision/recovery under a global at-most-one bound, and decision/listing under global polynomial ambiguity, are respectively equivalent to \(P=UP\) and \(P=FewP\), with empty fibres included. The same conclusions persist for every fixed \(B\ge b\) by ignoring the extra symbols. Sections 2–3 prove these statements. No complexity-class separation is presumed.

**Finite-state exception, every fixed B.** If the guard is a fixed deterministic finite automaton, exact counting and rank reconstruction are polynomial-time even if the fibres have exponentially many lifts. Enumeration is output sensitive with polynomial delay. Section 4 proves the claim by a bounded carry construction that treats the unknown degree without duplicates.

Thus the first coefficient outside the usual radix alphabet changes the unrestricted guarded model, but not the finite-state one. This is a statement about *raw* equal-evaluation coefficient words. It does not establish hardness or easiness of calculating the genuine factor lifts of a composite integer. The appendix explains a separate positive route: true prime digit polynomials need only be *covered*, not reconstructed as one raw product lift.

## 2. Exact raw fibers with three digit symbols

Retain a fixed integer b≥2 and consider a fixed polynomial-time decidable language \(\mathcal F\) of explicitly written nonzero polynomials with coefficients in \(\{0,1,b\}\) and no leading zeros. A raw fibre at N≥1 is
$$
 \mathcal F_N=\{F\in\mathcal F:F(b)=N\}.
$$
All such F have degree at most \(\lfloor\log_bN\rfloor\), so all certificates have length linear in the binary length of N (for fixed b). This language can encode a verifier without changing the ordinary forward evaluation.

Let V(y,x) be any deterministic polynomial-time Boolean verifier. For each y of length n, take witnesses x of a fixed nondecreasing polynomial length t(n)≥1. For a verifier originally taking witnesses of variable length, store that length in a fixed-width binary header, then pad the witness uniquely with zeros to the prescribed polynomial length. Check the header and padding. Equivalently a nondeterministic computation can encode each choice once and require all unused choice bits to be zero. Thus neither conversion adds accepting witnesses. Define
$$
 T(y)=b^n+\sum_{i=0}^{n-1}y_i b^i,\qquad
 N(y)=b^{2t(n)}T(y)+\sum_{j=0}^{t(n)-1} b^{2j+1}.
 \tag{5}
$$
The high block has binary symbols followed in the highest position by a sentinel 1. Each low pair, read from low to high degree, is \((0,1)\). This is the canonical radix expansion of \(N(y)\). Put
$$
 F_{y,x}(X)=\Phi_{N(y)}(X)+(b-X)\sum_{j=0}^{t(n)-1} x_jX^{2j},
 \tag{6}
$$
where \(\Phi_{N(y)}\) is that canonical digit polynomial. Formula (6) switches the j-th pair to \((b,0)\) when \(x_j=1\); it leaves the pair unchanged when \(x_j=0\). Its coefficients are in \(\{0,1,b\}\), its leading degree is \(n+2t(n)\), and \(F_{y,x}(b)=N(y)\).

Define the fixed language \(\mathcal F\) to contain exactly these polynomials with V(y,x)=1. It is polynomial-time decidable on the explicit coefficients: find n from the strictly increasing function \(n+2t(n)\), parse the high block, read x from the low pairs, and run V. Invalid formatting is rejected. The conversion in (5) is polynomial time, and the sentinel and nondecreasing t give injectivity in y. Hence the fibre at \(N(y)\) is in bijection with the accepting witnesses to V(y,⋅); all integers outside the image of (5) have empty fibre. Without V, the t independent pair switches alone give at least \(2^t\) representations at one value, using only one symbol, b, outside the ordinary alphabet. This assertion is about raw explicit polynomials, not about true prime digit lifts, whose uniqueness is a different matter.

## 3. Decision, search and listing

The following equivalences each quantify over every fixed language of the above type, with the algorithm allowed to depend on that language. They do not ask for one polynomial-time interpreter for arbitrary verifier code.

- Deciding nonemptiness for all such \(\mathcal F_N\), or finding some lift or reporting none for all such languages, is possible in deterministic polynomial time iff \(P=NP\).
- For languages with at most one lift at **every** N, universal polynomial-time decision and universal polynomial-time recovery of the unique lift (or none) are each equivalent to \(P=UP\).
- For languages with a polynomial bound on the fibre size at **every** N, universal polynomial-time decision and universal polynomial-time total listing of the fibre (including an empty list) are each equivalent to \(P=FewP\).

For the necessity of each equality, apply the fixed-language embedding (5)–(6) to any corresponding class verifier; for a polynomial ambiguity bound in n, the bound remains polynomial in the length of \(N(y)\). For sufficiency, pad the coefficient vector with high zeros to exactly \(\lfloor\log_bN\rfloor+1\) positions, with fixed binary symbol widths. There is exactly one such padded encoding per polynomial; it is not allowed to choose a different padding as a new witness. The verifier of a supplied prefix asks if it extends to a valid F with \(F(b)=N\). This prefix-existence language lies in NP, or respectively UP or FewP when the underlying language has the stated global fibre bound: there is at most one accepting path per padded encoding. Under the corresponding collapse it is decidable in P. Walk a valid prefix to get a witness, or traverse the prefix tree, discarding any prefix that does not extend. With polynomially many leaves, only polynomially many prefixes can survive; the full listing is polynomial. Decision follows immediately from search or listing that also handles empty fibres.

For example, fix a verifier whose input y explicitly describes a Boolean circuit and its m input wires, rejecting malformed descriptions. Use an encoding with \(m\le |y|\). The verifier reads its first m witness bits as the circuit input and requires every unused bit to be zero, with prescribed witness length \(t(|y|)=|y|+1\). The resulting fixed guard has NP-complete existence, since the standard circuit satisfiability problem reduces to it through (5). Counting all lifts is \(\#P\)-complete under parsimonious many-one reductions for that same fixed language: for each original instance, its polynomial-time verification computation can be encoded in a circuit with precisely its witness bits free. The circuit solver's unique padding and (5)–(6) preserve the witness count. Membership in \(\#P\) uses the same unique padding of coefficient vectors. No unproved separation is claimed. A promise of uniqueness at a single queried N without a global bound on its language is not the UP setting asserted here.

## 4. When an inverse really is effective: a finite-state language

As a contrasting positive case let B be a fixed nonnegative integer and let the permitted coefficient language over \(\{0,\ldots,B\}\) be recognized by a fixed deterministic finite automaton in least-significant-coefficient-first order. The reversal of a regular language is regular, so this convention is not restrictive. Again leading zeros in degree order are forbidden. For any positive N there is a deterministic algorithm of polynomial bit cost that computes the exact fibre count from N and reconstructs its i-th lift in a fixed lexicographic order (with degree ordered first), or reports that the rank does not exist. For rank selection the running bound includes the binary length of the requested index i. This holds even if the fibre is exponential. Full enumeration is possible with polynomial delay and time polynomial per output plus setup cost.

Let \(\eta_j\) be the canonical base-b digits of N and \(\ell\) their number. By nonnegativity, every lift has degree D≤\(\ell-1\). For a given D, begin with carry c=0 and the automaton's start state. At position j choose a coefficient a and enforce
$$
 a+c=\eta_j+b c',\qquad c'\ge0.
$$
Update the automaton by the symbol a and move to carry \(c'\). All carries are in \([0,\lfloor B/(b-1)\rfloor]\) by induction from \(c'\le(B+c)/b\) and integrality. Require a>0 at position D, an accepting state at the end, and final carry \(\lfloor N/b^{D+1}\rfloor\). Summing the recurrence after multiplying by \(b^j\) proves that these conditions are exactly \(F(b)=N\), even when the output has more digits than the polynomial. There are no padding duplicates, and the deterministic automaton and carry uniquely fix a path for any legal coefficient word.

This is a layered directed acyclic graph with \(\ell\) levels and a constant bound on the number of states at each level. Construct one graph for each possible D and count valid suffix paths backwards. At most \((B+1)^\ell\) paths can exist, so the count has \(O(\ell)\) bits for fixed B. Summing counts over D and then subtracting blocks of suffix counts within a degree gives rank selection without listing intervening words. Computing ranks in succession yields the stated enumeration bound. This is ordinary finite-state carry normalization and path counting, with the input value and terminal carry fixed; it does not decide arbitrary polynomial-time digit constraints.

For factoring, a reconstructed lift still has to be a genuine host in the sense of §5. A regular language can admit cheap inversions but contain no factor-covering property at all; conversely a mathematically meaningful covering promise may not supply any tractable inverse. The two problems are deliberately separate.

# Appendix: a different route through effective factor covers

The sharp threshold above concerns an arbitrary rule for selecting equal-evaluation expressions. A factor extraction method does not have to solve that inversion problem: it can instead produce low-degree hosts that are proved to contain the canonical digit polynomials of the desired primes. The following criterion and capacity bound make that alternative precise, using classical univariate factorization and finite-algebra tools.

## 5. The univariate host-cover criterion

Fix an integer radix b≥2. For a prime p≥b let \(G_p\in\mathbb Z[X]\) be its canonical base-b digit polynomial, with positive leading coefficient and coefficients in \(\{0,\ldots,b-1\}\). For an input positive integer N let L be its binary length. Suppose a deterministic polynomial-time computation from N outputs nonzero integer polynomials \(H_1,\ldots,H_t\) of polynomial total degree and polynomial total binary representation length. Say a prime p≥b is *covered* if \(G_p\) divides at least one H_j over \(\mathbb Q[X]\). Include the primes below b separately.

There is then a deterministic polynomial-time procedure that obtains exactly all covered prime divisors of N, including multiplicities, and the uncovered cofactor. In particular a promise class on which all true prime divisors are covered is factorable from N alone. The residual-one test recognizes the exact class of inputs covered by this host generator; if a different semantic promise only implies coverage, the test is not asserted to recognize that other promise.

To prove the criterion, take the positive-leading primitive normalizations of all irreducible rational factors of the hosts by deterministic polynomial-time univariate polynomial factorization. Discard all integer contents; no integer factorization is invoked here. Keep the nonconstant factors whose coefficients are radix digits. Evaluate at b, keep only prime values dividing N, and remove all multiplicities by repeated exact division. The arbitrary-base Cohn theorem says each positive-degree \(G_p\) is irreducible; it is also primitive since its integer value is prime. It therefore occurs with exactly the chosen normalization for a covered p. Conversely any accepted evaluated factor is exactly the canonical digit polynomial of that prime, because valid radix expansions with no leading zeros are unique. Small primes, duplicates across hosts, and the possibility of repeated polynomial factors do not affect the argument. Sizes of the rational factors are polynomial in the input representation, and Horner evaluation at fixed b and deterministic primality testing are polynomial bit operations. The count of different eligible polynomials is at most the total degree even if hosts repeat factors.

If a separately justified decoder computes the genuine product lift \(\prod_{p^e\parallel N,\,p\ge b}G_p^e\), that one polynomial is a host. But no genuine product lift is necessary: different p may be covered by different hosts and the hosts may have irrelevant factors. Mere existence of a product lift, without an effective construction or equivalent means of listing covered factors, does not establish the hypothesis.

## 6. Constructing a host from an explicit finite algebra

Let A be a commutative unital finite-dimensional \(\mathbb Q\)-algebra. Its ordered rational basis, structure constants, unit, observable \(\theta\), and a list \(q_1,\ldots,q_s\) of elements are supplied explicitly. This is a multiplication table, not just a list of polynomial equations claimed to have finitely many solutions. Put \(I=\sum_j q_j A\), a rational subspace and an ideal by commutativity and distributivity. Let \(B=A/I\).

A character is a unital \(\mathbb Q\)-algebra homomorphism to \(\mathbb C\). The set
$$
 \{\chi(\theta):\chi:A\to\mathbb C,\ \chi(q_j)=0\text{ for all }j\}
 \tag{1}
$$
is exactly the set of distinct roots of the characteristic polynomial of multiplication by \(\bar\theta\) on B. If B=0, the polynomial is the constant 1 and the set is empty. We do not need B to be reduced.

Indeed the indicated characters are precisely the characters of B pulled back to A. Extend scalars to \(\mathbb C\). Multiplication by \(\bar\theta-\lambda\) is singular iff that element is not a unit: an inverse image of 1 under multiplication would be its multiplicative inverse, and a unit acts invertibly. A nonunit lies in a maximal ideal, whose residue field is a finite-dimensional complex field and therefore equals \(\mathbb C\). This produces a character at the eigenvalue; the converse holds because an element in the kernel of a character is not a unit. A nilpotent maps to zero under every character. More explicitly, the complex Artinian algebra decomposes as a product of local factors; on each, multiplication is a scalar plus a nilpotent, so the local dimension contributes only to the algebraic multiplicity of the corresponding value. This is the classical multiplication-matrix eigenvalue mechanism, often called Stickelberger's eigenvalue theorem.

The construction is effective in the total binary input length. For \(u\in A\), write \(M_u\) for its multiplication matrix. The columns of the \(M_{q_j}\) span I. Use exact rank and basis extraction, then augment a basis of I to a basis of A by original coordinate vectors. In that basis the lower-right block of \(M_\theta\) is its induced matrix on B, since multiplication preserves I. Take its characteristic polynomial and clear denominators. This never computes a primitive element or a complex root.

Here are explicit bit-size controls. If the dimension is r and all supplied rationals have numerator and denominator bit length at most H, each entry of a multiplication matrix is a sum of r products of two such rationals. Clearing denominators within the entry bounds its binary length by \(O(rH+\log(r+1))\). One common denominator across the \(s+1\) matrices has bit length at most the sum of at most \((s+1)r^2\) such entry bounds. Thus the integer matrices after this clearing are still of polynomial bit size. Rational row reduction, basis change and its inverse can be computed with fraction-free elimination; Hadamard bounds the logarithm of every k by k minor by \(O(k(U+\log(r+1)))\) when the cleared entries have U bits. The resulting quotient matrix has polynomial-size rational entries. Finally, clear its denominators by a common D. Integer determinants of \(jI-DM_{\bar\theta}\) at \(j=0,\ldots,\dim B\) have polynomial bit size by the same bound, and polynomial-time exact interpolation yields the characteristic polynomial of \(DM_{\bar\theta}\); rescaling gives the requested rational polynomial. Nonzero scalar multiplication of a host does not change either its roots or its rational irreducible factors.

This gives a closure rule. Explicit tensor products are allowed when their dimensions and total input lengths stay polynomial, and any polynomial list of exact algebraic relations can be imposed inside such an algebra by the above quotient. For example the fibre of the relation \(P(x)-y=0\) over a finite target \(T(y)=0\), for nonconstant polynomials over \(\mathbb Q\), has a monic tower presentation after dividing by the leading coefficients. The algebra has the ordinary product basis bounded by \(\deg P\,\deg T\). The observable x gives precisely the roots of \(T(P(X))\). Extra finite observables, relations and multiple local branches can instead be represented in a tensor product and filtered before the one-variable polynomial is extracted. The degenerate algebra may give no host roots at all. For the identity lift case one simply has \(A=\mathbb Q[X]/(F)\) and the distinguished X, with no imposed relations. These are the same host construction at different levels, not the same inversion.

For applying §5 to a list of such algebras generated from N, require every root of each promised \(G_p\) to appear in the observable set for at least one host algebra for that p. Then \(G_p\) divides that host characteristic polynomial over \(\mathbb Q\); since \(G_p\) is irreducible and the polynomial is rational, the presence of even one of its roots would in fact suffice. The direct polynomial-composition recipe of a cyclotomic trace catalogue is one example. It imposes no numerical root approximation on the algorithm.

A small exact fixture makes the distinction between an observable, a host, and a lift concrete. Work in \(\mathbb Q[x,y]/((x^2-2)^2,y^2-1)\) with observable \(x+2y\), and constrain \(y+1=0\). The two observable values are \(-2\pm\sqrt2\); each has local length two. The host is \((T^2+4T+2)^2\), even though it need not be a lift of the input. In radix 7 the irreducible \(T^2+4T+2\) is the canonical digit polynomial of 79. With \(N=3\cdot79^2\cdot11\), the routine reports 3 and two copies of 79, and leaves 11 uncovered. Imposing also \(x^2-2=0\) drops the multiplicities from the host without changing coverage; imposing \(y-1=0\) instead in addition to \(y+1=0\) yields the zero algebra. The checker evaluates all these cases by exact rational linear algebra.

The explicit-table premise cannot be replaced by a small asserted number of observable values in a general succinct system. For example impose \(x_i^2-x_i=0\) and, for each Boolean clause, impose that the product of its falsity factors is zero. Set the observable to 0. Even though the observable has at most one possible value, its exact nonemptiness decides Boolean satisfiability. The constant polynomial X still overcovers all such values without answering the decision question. Also a unique algebraic value can require an exponentially long height: \(z_0=2,\ z_{i+1}=z_i^2\) describes \(z_t=2^{2^t}\) with \(O(t)\) equations, but the monic rational linear polynomial for it has an \(\Omega(2^t)\)-bit coefficient. These observations separate small dimension or image size from efficient construction of a low-height descriptor.

## 7. Degree and signature capacity

Fix k≥2. For each large L, choose all products of k *distinct* primes in an interval
$$
 (c_1 2^{L/k},\,c_2 2^{L/k}],
 \qquad 2^{-1/k}<c_1<c_2<1
 \tag{2}
$$
with fixed endpoints. Their products all have binary length L. By the prime number theorem the interval contains \(\Theta(2^{L/k}/L)\) primes. By unique factorization the number of these products is
$$
 \Theta(2^L/L^k).
 \tag{3}
$$

Suppose the length-L catalogue depends on N only through a signature with at most \(2^{s(L)}\) values, and its total degree for every signature is at most \(D(L)\). A prime in (2) has base-b digit degree at least \(cL\) for a positive constant c depending on b,k. For any one signature there are at most \(D(L)/(cL)\) such primes with their \(G_p\) in its hosts, regardless of computational cost. Therefore the number of products in (3) whose factors are all covered is at most
$$
 2^{s(L)}\binom{\lfloor D(L)/(cL)\rfloor}{k}.
 \tag{4}
$$
In particular their proportion is \(O_{b,k,c_1,c_2}(2^{s(L)-L}D(L)^k)\). If \(D(L)\) is polynomial in L, covering any fixed positive proportion in (3) requires \(s(L)\ge L-O(\log L)\). The length-only case has \(s=0\) and covers an exponentially small proportion of (3). This is a counting restriction on this representation mechanism, not a general lower bound against algorithms with access to N, and not a cryptographic claim.
