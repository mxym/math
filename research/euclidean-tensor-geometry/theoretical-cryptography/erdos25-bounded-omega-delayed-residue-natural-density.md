# Natural density for delayed residue sieves of bounded prime-factor count

**Author-checked research note, 1 December 2026.** The conclusion is for a fixed bound on the number of prime factors counted **with** multiplicity. It does not settle unrestricted Erdős Problem 25.

Let \((m_i,a_i,T_i)\) be a countable list, with \(m_i\ge1\), \(a_i\) an arbitrary residue modulo \(m_i\), and \(T_i\) a finite activation threshold. The deleted set is
\[
  D=\{n\ge1:\ n\ge T_i,\ n\equiv a_i\bmod m_i\text{ for some }i\}.
\]
Fix \(\theta>0\) and a nonnegative integer \(k\). Assume \(T_i\ge\theta m_i\) and \(\Omega(m_i)\le k\) for all \(i\), where \(\Omega\) counts prime factors with multiplicity. In the profinite integers write \(U=\bigcup_i [a_i]_{m_i}\), the union of the same residue classes with no activation condition, and let \(\mu\) be Haar probability.

**Theorem.** The natural density of \(D\) exists and equals \(\mu(U)\). In particular, the survivor set has natural and logarithmic density \(1-\mu(U)\). Moduli need not be distinct, so any finite number of residue restrictions at each modulus is allowed. There is also a uniform finite-cutoff inequality
\[
        \#(D\cap[1,X])/X\ \le\ (1+\theta^{-1})C_k\,\mu(U),\qquad X\ge1,      \tag{1}
\]
with \(C_k\) depending only on \(k\).

For [Erdős Problem 25](https://www.erdosproblems.com/25) take a single residue at each distinct modulus and \(T_i=m_i\). For the multi-residue [Problem 486](https://www.erdosproblems.com/486), take one entry for each prohibited residue, and \(T_i=m_i+1\) in its strict convention. Neither the theorem nor (1) requires a bound on the number of residues per modulus.

**Prior work.** In the zero-residue case with \(T_i=m_i\), the unrestricted logarithmic-density theorem of Davenport and Erdős applies, and [Erdős, Hall and Tenenbaum (1994), Theorem 3](https://tenenb.perso.math.cnrs.fr/PPP/dens-som.pdf) gives natural density under the broader unshifted assumption of a fixed bound on \(\omega(\gcd(m_i,m_j))\) for distinct indices. We do not transfer that broader gcd assumption to arbitrary residues. In the arbitrary-residue case, [Chojecki, Theorems 3.1–3.2](https://www.ulam.ai/research/erdos25.pdf) gives natural density for summable reciprocal moduli and separately for pairwise coprime moduli. Those results and the bounded-\(\Omega\) assertion above have different hypotheses; for example, pairwise coprime moduli need not have bounded \(\Omega\). [Wang's construction for the multi-residue problem](https://github.com/ShouqiaoW/erdos/blob/main/486/paper.tex) with no rank bound constructs small completed periodic footprints but large activated local deletions; (1) forbids that scenario at bounded rank. The covering lemma below has an expectation-cover form, conceptually related to [Kahn–Kalai / Park–Pham](https://arxiv.org/abs/2203.17207); we use a direct second-moment proof for fixed rank, with finite-valued independent coordinates, incompatible assignments permitted, and an arbitrary measurable reference event. No threshold theorem is invoked.

## 1. A fixed-rank covering lemma in a product probability space

Let the coordinates be independent finite-valued random variables, with each allowed value of positive probability. A cylinder specifies the values of finitely many coordinates; its rank is the number specified. Say \(E\succeq C\) when the assignments of \(C\) are a subset of those of \(E\), so \(E\subseteq C\). The empty assignment is the whole space.

**Lemma.** For integer \(k\ge0\) and \(0<\eta\le1\), there is \(K_k(\eta)<\infty\) with the following property. Let \(A\) be measurable and \(\mathcal F\) a countable family of cylinders of rank at most \(k\), such that
\[
                         \mu(A\cap E)\ge\eta\mu(E)\quad (E\in\mathcal F).
\]
There is a countable covering list \(\mathcal G\) such that:
- each \(G\in\mathcal G\) is obtained by deleting assignments from some member of \(\mathcal F\);
- for **every** \(E\in\mathcal F\), there is a single \(G\in\mathcal G\) with \(E\succeq G\);
- \(\sum_{G\in\mathcal G}\mu(G)\le K_k(\eta)\mu(A)\).

We use \(C_k=K_k(1)\) in the arithmetic theorem. Importantly the cover need not be contained in \(A\), and bare containment of the union by an arbitrary cover would not be enough for the later arithmetic argument.

**Finite-family proof.** De-duplicate the cylinders. For any partial assignment \(C\) coming from the current family, let
\[
           d(C)=\sum_{E\succeq C}\mu(E\mid C).
\]
Consider a fixed \(C\) for which all its strict refinements \(B\succ C\) made from the current family have \(d(B)\le1\). Inside \(C\) let \(Z=\sum_{E\succeq C}1_E\), the number of these cylinders that hold, so \(\mathbb E(Z\mid C)=d(C)=w\). For two compatible cylinders \(E,F\succeq C\), their common assignment \(B\) consists of the coordinates specified in both. Its probability gives the exact ratio
\[
       \mu(E\cap F\mid C)=\frac{\mu(E\mid C)\mu(F\mid C)}{\mu(B\mid C)}.
\]
This is just independence on the coordinates. Incompatible cylinder pairs contribute zero. Summing by the common assignment (over ordered pairs, including the diagonal), the term \(B=C\) is at most \(w^2\). The other terms are at most
\[
 \sum_{B\succ C}\mu(B\mid C)d(B)^2
 \ \le\ \sum_{B\succ C}\mu(B\mid C)d(B)
 \ =\ \sum_{B\succ C}\sum_{E\succeq B}\mu(E\mid C)
 \ \le\ 2^k w.
\]
The last inequality counts at most \(2^k\) partial assignments per \(E\). Thus \(\mathbb E(Z^2\mid C)\le w^2+2^k w\). Because \(E\subseteq C\), the assumed proportion of \(A\) in \(E\) is unchanged in the conditional space; hence \(\mathbb E(1_A Z\mid C)\ge\eta w\). Cauchy–Schwarz gives, when \(w>0\),
\[
                   \mu(A\mid C)\ge\frac{\eta^2 w}{w+2^k}.                \tag{2}
\]

Prove the lemma by induction on \(k\), with \(K_0(\eta)=1/\eta\). In rank at most \(k\), while a nonempty assignment \(C\) has \(d(C)>1\), choose one with the maximum number of assigned coordinates among such assignments. The full rank \(k\) cannot be heavy: then at most one cylinder (itself) extends it. All strict refinements are light, so (2) proves \(\mu(A\mid C)\ge\eta'=\eta^2/(1+2^k)\). Record \(C\) and remove all its extensions from the current family. Degrees are recomputed on the current family, not on the recorded cores. This process terminates for finite input, and all the recorded cores have rank at most \(k-1\). They satisfy the hypothesis of the induction with the same reference event \(A\) and threshold \(\eta'\), so a cover of them costs at most \(K_{k-1}(\eta')\mu(A)\).

For the remaining family apply (2) to \(C\) equal to the empty assignment; all its strict refinements are light now. If the total weight \(w\le1\), retain these cylinders individually: \(w\le (1+2^k)\mu(A)/\eta^2\). If \(w>1\), use just the whole space for these cylinders, with cost \(1\le(1+2^k)\mu(A)/\eta^2\). The case \(w=0\) needs no cover. The final covering has the required containment direction by transitivity. For example, the finite constants can obey
\[
     K_k(\eta)=\frac{1+2^k}{\eta^2}
               +K_{k-1}\!\left(\frac{\eta^2}{1+2^k}\right).
\]

**Countable-family proof.** Apply the finite result to longer and longer initial segments of an enumeration of \(\mathcal F\). All covers use a countable set of candidate partial assignments, the union of the at most \(2^k\) ancestors of each input cylinder. Along a subsequence the membership of each candidate in the chosen cover converges, by a diagonal extraction of \(0/1\) values. The limiting cover has cost at most \(K_k(\eta)\mu(A)\) by considering finite subtotals. Each original cylinder has finitely many ancestors, at least one of which is in every sufficiently late cover along this subsequence. After those memberships have stabilized, some such ancestor remains in the limiting cover. This proves the lemma.

## 2. Arithmetic application and the role of activation

Identify \(\widehat{\mathbb Z}\) with \(\prod_p\mathbb Z_p\), assigning independent uniform base-\(p\) digits at every position of each \(p\)-adic coordinate. The Chinese remainder theorem gives these finite digit distributions. One residue class modulo \(m\) fixes the first \(v_p(m)\) digits at each \(p\mid m\); its rank is \(\sum_p v_p(m)=\Omega(m)\). Deleting individual digit constraints can produce holes in the retained digit lists. In a cover, fill all such holes through the highest retained position at each prime in every possible way. This expresses the resulting cylinder as a finite disjoint union of ordinary residue classes, without changing its total Haar weight. The ordinary moduli use only the largest retained digit positions, not any higher ones.

First apply the lemma to the whole family with \(A=U\), \(\eta=1\). If an integer \(n\) is deleted by a class of modulus \(m\), at least one covering partial assignment is an ancestor of that class. After filling holes, \(n\) lies in a resulting progression of modulus \(q\mid m\). In particular \(n\ge\theta q\) whenever it is counted this way. For a progression of modulus \(q\), the number of its points in \([1,X]\) is at most \(X/q+1\), and there is no eligible point if \(q>X/\theta\). Thus the eligible normalized count per progression is at most \((1+\theta^{-1})/q\). Sum over the covering progressions, whose total reciprocal weight is at most \(C_k\mu(U)\), to get (1).

For density, one must compress the new deletion mass relative to a finite prefix, rather than compressing the raw tail union, which may continue to duplicate the entire periodic footprint. Fix a finite initial family, with residue union \(U_0\subset U\), actual deletion set \(D_0\), and period \(M\) the least common multiple of its moduli (take \(M=1\) for the empty family). Above its largest threshold the two notions agree on integers. In particular \(D_0\) has natural density \(\mu(U_0)\).

Partition \(\widehat{\mathbb Z}\setminus U_0\) into its finitely many surviving classes \(R\bmod M\). Within \(R\), condition on the prescribed digits. A later class incompatible with \(R\) disappears; a compatible class projects to a cylinder in the remaining independent digits, of rank at most \(k\). Its union is \(U\cap R\) in that conditional space, so the lemma covers all these projected cylinders by a conditional cover of cost at most \(C_k\mu(U\mid R)\). Reinsert the digits already fixed by \(R\) and fill the holes. The resulting progression list in \(\widehat{\mathbb Z}\) has total cost at most \(C_k\mu(U\setminus U_0)\) after summing over \(R\), as each \(R\) has weight \(1/M\) and hole filling preserves measure.

If an actual newly deleted integer \(n\) belongs to a source of modulus \(m\) in \(R\), one of the projected ancestors is contained in its forced-digit list. Consequently the progression of the cover containing \(n\) has modulus
\[
       q=\prod_p p^{\max(v_p(M),\,j_p)}\mid \operatorname{lcm}(M,m),
\]
where \(j_p\) is the largest retained digit position beyond the fixed digits, or zero if absent. Thus \(q\le M m\) and \(n\ge \theta q/M\). The old thresholds cause only finitely many exceptions since the initial family is finite. We emphasize that the arithmetic comparison is with the modulus of this integer's **own witness**; it would not follow merely from cover of the union as an abstract set.

Enumerate the covering progressions, retaining repeated entries if necessary. For a fixed progression of modulus \(q\), the normalized number of integers in it below \(X\) and at least \(\theta q/M\) tends to \(1/q\). Uniformly in \(X\) it is bounded by \((1+M/\theta)/q\): if it is nonzero then \(q\le MX/\theta\), and use \(X/q+1\). For fixed \(M\) this bound is summable over the covering list. Dominated convergence for the sum, followed by the union bound on actual deletions, yields
\[
            \overline d(D\setminus D_0)\le C_k\mu(U\setminus U_0).      \tag{3}
\]
The factor depending on \(M\) is only a dominating sequence for the fixed-prefix limit, not a factor in (3). This distinction is necessary: \(M\) may grow arbitrarily as the prefix grows.

We therefore have \(\underline d(D)\ge\mu(U_0)\) for every initial family and \(\overline d(D)\le\mu(U_0)+C_k\mu(U\setminus U_0)\). Let the finite initial family increase to the full list. Haar continuity from below gives \(\mu(U\setminus U_0)\to0\), proving the theorem. Partial summation gives logarithmic density with the same value.

## 3. Scope and sharpness of the hypothesis for natural density

The proof works for both activation conventions, and more generally for arbitrary finite thresholds bounded below by a fixed positive proportion of the modulus. It does not work by replacing \(\Omega(m_i)\) with \(\omega(m_i)\): a single \(p\)-adic coordinate fixed to depth \(a\) uses \(a\) independent digits here. Likewise, the broader pairwise-gcd condition in the unshifted theorem is not a consequence of this argument.

A fixed upper bound on \(\Omega\) cannot simply be replaced by a slowly growing bound in a general natural-density statement. The negative part of Erdős–Hall–Tenenbaum, Theorem 3, already constructs, for every prescribed positive integer sequence \(k_i\to\infty\), a sequence with \(\Omega(m_i)\le k_i\) whose set of multiples has no natural density. Set the residue to zero and \(T_i=m_i\); this is exactly such a set of multiples. The obstruction concerns **natural density** only and does not refute logarithmic density in Problem 25.

The activation restriction is also material. With no delay at all, a simple gliding-hump example can fail even logarithmic density using distinct prime moduli. Fix \(\varepsilon=1/100\). After any finite set of stages the periodic deletion probability is at most \(\varepsilon\), by the reciprocal bounds below. Choose \(A_j\) so large that the finite past has survivor logarithmic average at least \(1-2\varepsilon\) there, and set \(B_j=A_j^2\). For each integer \(n\in(A_j,B_j]\) choose a fresh prime \(p_n>\max(B_j,2^n/\varepsilon)\) and delete the class \(n\bmod p_n\) without waiting for \(p_n\). The full reciprocal sum is at most \(\varepsilon\), and each new residue class has no positive member below its representative \(n\). All future stages thus leave each cutoff \(A_j\) unchanged, while at \(B_j\) the survivor logarithmic average is at most \((\log A_j+O(1))/\log B_j\to 1/2\). This example does not obey \(T_i\ge\theta m_i\), and is not a counterexample to either delayed question.

## Finite checks

We enumerated all \(2^{18}=262{,}144\) families of nontrivial cylinders of rank at most two on three binary coordinates. In each family we used its exact union as the reference event in the lemma and checked the selected heavy-core conditional inequality, the final per-source ancestor relation, and the total cover bound. There were \(701{,}728\) heavy-core selections across these tests. We also tested \(20{,}000\) sampled families on the \(2\times3\times5\) product, with arbitrary reference events and thresholds \(\eta\in\{1/4,1/2,3/4,1\}\). Separately, using source moduli and past periods dividing \(2^3 3^2 5\), we checked \(73{,}920\) choices of source/past moduli, example residues and retained-digit sets, including \(18{,}150\) cases with holes. The checks compared ordinary residue enumeration with the digit conditions, the exact Haar weight after hole filling, and the divisor-of-\(\operatorname{lcm}\) relation. The finite checks are not inputs to the proofs.
