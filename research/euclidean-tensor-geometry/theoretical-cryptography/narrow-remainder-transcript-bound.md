# A transcript bound with bounded remainders and free narrow bit reads

This is an average-case theorem in a particular **arithmetic gate** model. It does not use a word-length cap. It is distinct from the [pointwise capped-register theorem](./capped-floor-arithmetic-registers.md), which permits unrestricted divisors, remainders, and operand gcd but uses a different invariant.

## Model and result

Let \(N=pq\), with \(p,q\) selected independently and uniformly from nonempty disjoint sets \(P,Q\) of primes at least \(2^b\). The only initial large integer is \(N\). Fix \(1\le w\le b\). Any integer of magnitude less than \(2^w\) may be injected for free, even as a function of the input, of earlier values, or of randomness. In particular bit windows of width \(w\) at any positions are permitted for free. Arbitrary control flow, comparisons, and copying are free; they cannot create further large output registers.

Charged gates are integer \(+,-,\times\), reduction modulo \(N\) (optionally fused with those operations), a unit inverse modulo \(N\), and \(\gcd(U,N)\). A partial signed floor gate is also allowed: for a divisor \(V\) with \(\gcd(V,N)=1\), it returns the integer \(T=\lfloor U/V\rfloor\) when the actual remainder \(r=U-VT\) has \(|r|<2^w\). This includes floor by any nonzero small divisor, and exact division by arbitrary units of the model. The remainder itself may be injected for free. Undefined gates are not executed. Success means a register is a proper positive divisor, or exhibits a proper gcd with \(N\). The output cannot be a separately assembled arbitrary bit string.

For \(t\ge1\), the probability that there **exists** any successful legal run of at most \(t\) charged gates is at most
\[
 \min\!\left\{1,\,
 (C(t+2)^2 2^{3(w+1)})^t
 \frac{4t\,4^t(w+2)}{b\min(|P|,|Q|)}\right\}
\]
for an absolute constant \(C\). Thus for the usual balanced distribution using prime intervals \([2^b,6\cdot2^b/5]\) and \([5\cdot2^b/4,3\cdot2^b/2]\), with input bit length \(L=2b+1\), constant success probability needs
\[
                          \Omega\!\left(\frac{L}{w+\log L}\right)
\]
charged gates. In particular this is \(\Omega(L/\log L)\) when \(w=O(\log L)\). The bound includes randomized or adaptive strategies, not only a fixed straight-line program. It restricts the realized arithmetic transcript rather than the computation used to choose it.

## 1. Rational shadow of a transcript

Stop just before the first proper gcd readout, or immediately upon constructing the register used in the readout. For a direct divisor readout, keep all gates through its production. Each earlier gcd gate of the form \(\gcd(U,N)\) had result \(1\) or \(N\); record this one-bit choice. Record the actual small remainder at each partial floor gate. Record all small literal operands needed by the charged gates, but not the computations that chose them.

Given such a syntactic transcript, start with the rational shadow \(0\) for \(N\) and exact rational shadows for literals. Apply the three ordinary rational arithmetic operations for \(+,-,\times\). Reduction modulo \(N\) leaves the shadow unchanged. Modular inversion becomes rational reciprocation. A unit floor gate with recorded remainder \(r\) becomes the rational expression \((U-r)/V\) on the two shadows. A recorded trivial gcd produces shadow \(1\) or \(0\) as appropriate. Stop a symbolic propagation at division by the rational zero. Shadow fractions may be kept unreduced with signed integer numerator and nonzero denominator.

Call a prime exceptional for the transcript if it divides any nonzero numerator or denominator appearing in the symbolic propagation. At every other prime dividing the actual input \(N\), the shadow reduces to the correct residue for each register processed. The proof is an induction: floor gates use the exact identity \(U-r=TV\) and \(V\) is a unit; reduction and inverse modulo \(N\) respect its reduction modulo the prime. A division by symbolic zero cannot occur on a legal run for which the prime is nonexceptional, since it implies that the actual divisor or inverse operand is zero modulo that prime. On a run with no exceptional prime factor, a register is zero modulo \(p\) exactly when its shadow is rational zero, and likewise modulo \(q\). No proper divisor or proper gcd can be read out. This is why the theorem concerns an arbitrary successful strategy but can be proved by looking at syntactic transcripts only.

## 2. Size and counting

Let \(H\) denote the maximum of \(w+2\) and the current binary lengths of absolute numerators and denominators. Each symbolic step changes the bound from \(H\) to at most \(4H\); a partial floor combines one subtraction by a \(w\)-bit constant and one rational division, for which \(3H+1\) suffices. The stopped transcript uses at most \(2t\) nonzero numerators and denominators beyond literals, and no literal is divisible by a chosen prime unless the literal is zero. Therefore each transcript has at most \(2t\,4^t(w+2)/b\) distinct exceptional primes at least \(2^b\). The elementary bound here is that a nonzero integer of absolute value at most \(2^H\) cannot have more than \(H/b\) different prime factors at least \(2^b\).

At any of the \(t\) positions the operation choice is constant-sized. There are at most two operand descriptions, each an earlier register index or a signed \(w\)-bit literal; at a floor gate one additional signed \(w\)-bit literal describes the remainder. A gcd output flag is constant-sized. Absorb variations in length and any readout into the fixed constant \(C\) (or pad a shorter transcript with zero gates of no effect). The number of candidates is at most \((C(t+2)^2 2^{3(w+1)})^t\). A union bound over transcripts and over the two independent primes gives the statement. For the specified intervals the prime number theorem gives \(\min(|P|,|Q|)=\Theta(2^b/b)\); for \(t\) a sufficiently small constant times \(L/(w+\log L)\) the bound is exponentially small in \(L\).

## Scope

This proof cannot treat floor by a nonunit, a large returned remainder, arbitrary gcd between two registers whose result is a new large integer, or a whole-word bit operation. In particular a variable right shift does not have a usable scalar shadow merely because exact division does. The capped-register theorem covers some other gates by polynomial heights; neither theorem subsumes the other.

The role of exceptional prime factors of small integer computations is already present in [Brown's straight-line factoring note](https://eprint.iacr.org/2010/047), and counting straight-line computations is classical; no claim of a new result for that narrower setting is intended. The model extension here is arbitrary selection of narrow literals, adaptive branches, unit inversion, and bounded-remainder floor, charged by arithmetic gates. The repository's [earlier exact-division note](./shamir-floor-vs-exact-division.md) considers a different zero-test model and gets a stronger linear gate bound for it.

**Finite check.** In 4,000 toy signed arithmetic transcripts, 45,484 simulated gates preceding any exceptional prime matched independent numerical residues modulo both component primes. Four proper gcd events occurred in the sample, all after a recorded exceptional prime. The check is not an input-distribution experiment for the asymptotic lower bound.

## 3. Complementary version: arbitrary divisors, but record wide modular carries

The same asymptotic bound holds in a different model, using a rational **function** shadow. Keep arbitrary free narrow literals, choices and comparisons, and ordinary integer arithmetic. Replace the modular and floor gates by the following:
- Floor by any nonzero integer register \(V\), without a unit requirement, when the actual remainder has magnitude \(<2^w\). In particular all **exact** integer divisions, including by \(N\), are permitted.
- Reduction modulo \(N\) when the actual discarded quotient \(k\) in \(U\mapsto U-kN\) has magnitude \(<2^w\). This may also be fused with \(+,-,\times\) when the corresponding quotient is narrow; e.g. canonical residue addition always has a one-bit carry.
- Inversion of a unit register \(U\) modulo \(N\) when the integer \(k\) in \(U\operatorname{inv}_N(U)=1+kN\) has magnitude \(<2^w\). This includes the inverse of every unit literal \(U\) with \(|U|<2^w\).

The two models are not nested. In the new model the explicit probability bound above still works with \(8^t\) instead of \(4^t\) and a changed absolute constant. Here is the modification. Record the signed narrow remainder, quotient, or inverse lift as appropriate. Shadow \(N\) by \(X\) in \(\mathbb Q(X)\), and record each trivial gcd as \(1\) or \(X\). Apply the exact rational gate algebra, interpreting floor as \((U-r)/V\), reduction as \(U-kX\), and least nonnegative inverse as \((1+kX)/U\). The resulting rational function takes the exact runtime value at \(X=N\). It is not necessary to choose a valuation-dependent division rule.

For each nonzero numerator and each denominator, mark only the primes dividing its **lowest-degree nonzero coefficient**. If the prime \(\ell\) dividing \(N\) is unmarked and a nonzero function shadow is \(F=P_0/Q_0\), then
\[
 v_\ell(F(N))=\bigl(\operatorname{ord}_X P_0-\operatorname{ord}_X Q_0\bigr)v_\ell(N),
\]
where \(\operatorname{ord}_X\) is the order of vanishing at zero. Indeed factoring out the lowest power of \(N\) leaves an integer congruent to that lowest coefficient modulo \(\ell\). The numerical value is an integer, so its normalized order at every unmarked prime is the same nonnegative integer. If the order is zero it is a unit at all such primes; if positive it vanishes modulo the full corresponding prime powers. A zero shadow represents the integer zero. Thus if both primes of the input are unmarked no proper divisor can occur.

The same transcript count applies since the additional scalar per modular gate is still narrow. For the polynomial pairs the \(\ell_1\) norm is submultiplicative. Measuring the height by the maximum of \(w+2\) and log norms of the two polynomials, multiplication doubles it, addition at most doubles it plus one, and the displayed formulas (including a fused modular product) increase it by at most a factor of eight. This proves the claimed bound on marked primes and hence the same union bound. No dense symbolic function needs to be computed by a putative algorithm; it is only used in the proof.

Allowing an unrestricted reduction gate **and** arbitrary exact division is not licensed by this argument: combining them can expose the entire discarded quotient, which the symbolic transcript did not retain. There is therefore no extrapolation to a full word machine here. An independent toy test compared 66,621 unmarked prime valuations on 4,000 transcripts, including 1,742 floor gates with a nonunit divisor, 5,280 narrow modular carries, and 2,105 narrow inverse lifts.

