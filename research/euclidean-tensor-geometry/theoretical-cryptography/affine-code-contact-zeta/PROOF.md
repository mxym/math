# Affine-code sections of contact zeta functions

## 1. Model and statements

Let \(O\) be a discrete valuation ring of a non-archimedean local field, with uniformizer \(\pi\) and residue field \(\mathbb F_q\). Give every product of copies of \(O\) normalized Haar measure. Let \(A=(a_{ij})\in\mathbb F_q^{m\times n}\) and \(b\in\mathbb F_q^m\). Take arbitrary integral lifts \(\widetilde A,\widetilde b\), and set
\[
             L_i(x,y)=\sum_j\widetilde a_{ij}x_j-\widetilde b_i+\pi y_i,
         \qquad x\in O^n,\quad y\in O^m .                    \tag{1}
\]
The \(y_i\) are distinct variables, one per observation. The linear rows in (1) are independent over the local field even when the reduced rows \(a_i\) are not. Define the joint contact series
\[
            G(\mathbf Z)=\mathbb E\!\left[\prod_i Z_i^{v(L_i(x,y))}\right],
\]
disregarding the zero-measure locus \(L_i=0\). The input is the finite field and the residue data; specifying the displayed lifts contains no additional information for this series. This is a pure affine linear integration model.

Put \(C=\operatorname{im} A\), \(r=\dim C\), and
\[
            R_q(Z)=\frac{(q-1)Z}{q-Z},\qquad
            E_{C-b}(\mathbf R)=\sum_{c\in C-b}\prod_{i:c_i=0}R_i .
\]
Then
\[
            G(\mathbf Z)=q^{-r}E_{C-b}(R_q(Z_1),\ldots,R_q(Z_m)).        \tag{2}
\]
In particular all reduced denominator factors are the individually testable \(1-Z_i/q\) for which some \(c\in C-b\) has \(c_i=0\); no other factors occur. The radial positive convergence endpoint common to all active variables is \(\mathbf Z=qt\mathbf1,\ t\uparrow1\). With \(s(c)=|\{i:c_i=0\}|\), its pole order is
\[
              k_*=\max_{c\in C-b}s(c)=m-d_{\rm H}(b,C).
\]
Order zero means there is no pole. The leading constant with respect to \(1-t\) is
\[
   \lim_{t\uparrow1}(1-t)^{k_*}G(qt\mathbf1)
       =(q-1)^{k_*}q^{-r}\,\#\{c\in C-b:s(c)=k_*\}.       \tag{3}
\]

There are three computational conclusions.

**Fixed residue field.** For every fixed \(\mathbb F_q\), testing \(k_*\ge k\) is NP-complete even on scalar rows with at most two initial variables in addition to their private \(y_i\), all nonzero initial coefficients \(1\), and constants \(0,-1\). The exact normalized count in (3) is \(\#\mathrm P\)-hard even when the exact value of \(k_*\) is supplied by a proof valid on all constructed instances. The reduction from counting independent sets preserves counts exactly. On the valid-order promise the normalized count is computed by a \(\#\mathrm P\) witness count. Exact interior evaluation at the single rational point
\[
                  Z_0=\frac{q}{q^2-q+1}                  \tag{4}
\]
for every variable is \(\#\mathrm P\)-hard under a one-query metric reduction. This remains true for homogeneous systems \(b=0\), where the radial pole order is always \(m\) and its leading constant follows from a single rank.

**Small syndrome cuts.** With a given binary tree whose leaves are the \(m\) observation coordinates, let \(H\) be any parity-check matrix of \(C\), i.e. \(\ker H=C\). Write \(h_i\) for its columns, \(U_S=\operatorname{span}\{h_i:i\in S\}\), and
\[
                         w=\max_S\dim(U_S\cap U_{\bar S}),              \tag{5}
\]
where \(S\) runs over leaf sets below tree edges. We take a rooted binary tree; its root at \(S=[m]\) adds dimension zero. Given this decomposition, one can construct an arithmetic circuit for the full independent-variable series, or compute the whole radial zero-count histogram, the order, and the leading constant, in \(q^{O(w)}\) times polynomial bit complexity. At \(w=0\) it is polynomial in the written input size, including \(\log q\).

**Unbounded field size.** If the field is given explicitly by a polynomial basis over its prime field, the \(w=0\) conclusion cannot in general be extended to \(w=1\): with characteristic fixed to \(5\), width at most one and an explicit tree, the pole-order decision is NP-complete. On the same width restriction, computing the word count at a specified upper bound for the order is \(\#\mathrm P\)-complete under a parsimonious reduction. Even when an exact nonzero pole order is supplied, its normalized leading count is \(\#\mathrm P\)-hard under a one-query metric reduction. Thus dependence on \(q\), not just its written bit size, is indispensable in the width-only algorithm unless the usual complexity classes collapse.

In the counting statements a word in the code coset is a witness, not merely its zero set. \(\#\mathrm P\)-hardness uses the usual exact reductions; we specify where the map itself is parsimonious. None of these statements concerns private keys or a deployed system.

## 2. Exact transfer and pointed rank data

Condition first on \(x\), and then on its residue \(\xi\). If \((A\xi-b)_i\ne0\), the value \(L_i\) is a unit for every \(y_i\), giving factor \(1\). Otherwise, for fixed integral \(x\), \(L_i/\pi\) is an integral constant plus a uniform \(y_i\). Its valuation is \(j\ge0\) with probability \((1-q^{-1})q^{-j}\). This gives \(R_q(Z_i)=Z_i(1-q^{-1})/(1-q^{-1}Z_i)\). Conditional on \(x\), these variables are independent due to distinct \(y_i\). The conditional factors depend only on \(\xi\), uniform in \(\mathbb F_q^n\). The map \(\xi\mapsto A\xi-b\) has equal fibres of size \(q^{n-r}\), proving (2) and independence of the lifts. A subset of rows has an integral common zero if and only if its residue equations \(A_S\xi=b_S\) have a solution: lift \(\xi\) arbitrarily, then solve the selected \(y_i\) by division by \(\pi\). This is why coincident poles can be hard even though the fraction-field row dependencies are absent.

The denominator claim also has a direct positive proof. Each active coordinate has at least one term in (2) with its factor \(R_q(Z_i)\). Set the other variables equal to \(1\), or to any positive interior values. The coefficient of \(R_q(Z_i)\) is positive, and the remaining terms are finite. Hence its singularity at \(Z_i=q\) cannot be removed. All factors are simple in the unreduced expression already. Along the radial line \(R_q(qt)=(q-1)t/(1-t)\). Exactly the maximal powers contribute to the limit in (3); all corresponding weights are the same and positive. If no coordinate is active, \(G=1\) and (3) still reads correctly. The largest pole order thus counts simultaneous satisfiability, not the number of separately available simple factors.

For completeness, the full law has a finite-field rank description. Set \(V_i=R_i-1\). Expanding the product one obtains
\[
     G=\sum_{S\subseteq[m]}\Pr(A_S\xi=b_S)\prod_{i\in S}V_i,\qquad
     \Pr(A_S\xi=b_S)=
       \begin{cases}
          q^{-\operatorname{rank} A_S},& A_S\xi=b_S\text{ consistent},\\
          0,&\text{otherwise}.
       \end{cases}                                             \tag{6}
\]
Thus at fixed \(q\) equality of two joint labelled zetas is exactly equality of their feasible subsets and their ranks there. Substitution by \(R_q\) is invertible in the rational-function field, so one can recover each of these probabilities uniquely from the full law. The finite-field statement is the usual weighted incidence expansion; the \(p\)-adic content is its realization as (2) with independent local rows.

More explicitly, let \(\star\) be the anchor vector \(e_{n+1}\) in the pointed matroid \(M\) represented by augmented rows \((a_i,b_i)\) together with \(\star\). Write
\[
       Z_N(q,\mathbf V)=\sum_{S\subseteq[m]}q^{-r_N(S)}\prod_{i\in S}V_i
\]
for either of the matroids \(N=M\setminus\star,\ M/\star\), on the ordinary labels. The equations for \(S\) are consistent iff the augmented row span does not contain \(\star\). If it does not, its rank is \(\operatorname{rank} A_S\) and appending \(\star\) increases that rank by one. If it does, appending it does not change the rank. The anchor is a nonloop, so \(r_M(S\cup\{\star\})=1+r_{M/\star}(S)\). Accordingly (6) is the pointed difference
\[
               G=\frac{Z_{M\setminus\star}(q,\mathbf V)
                           -q^{-1}Z_{M/\star}(q,\mathbf V)}
                         {1-q^{-1}} .                                 \tag{7}
\]
The distinction between central subsets and anchor-containing spans is the standard affine semimatroid construction. Formulas (6)–(7) also cover zero reduced rows, repeated labels, and empty or tautological residue equations. For homogeneous \(b=0\) every subset is feasible, so the anchor is independent and (7) simplifies to the usual unpointed rank expression.

## 3. Hardness at a fixed field size

For the order decision, a residue vector \(\xi\) is a polynomial-size witness. At \(q=2\) use a simple graph with one \(x_v\) per vertex and equation \(x_u+x_v=1\) per edge. It holds exactly on edges crossing the cut. By Simple Max Cut the order decision is NP-hard. In fact the same holds at every fixed \(q\). Give each vertex \(B=|E|+1\) copies of each equation \(x_v=0\), \(x_v=1\). A binary coordinate earns exactly \(B\) satisfied equations, every nonbinary coordinate earns zero, and all edge equations together can earn at most \(|E|\). Thus every maximizing assignment is binary. On binary coordinates the edge equation is exactly the cut test in any characteristic, so the order is \(B|V|+\operatorname{MaxCut}(G)\). Repetition means separate observation labels and separate private \(y_i\); no two original linear rows become dependent. All individual equations have residue solutions.

For the leading count take the following different gadget, without repeated batches. Use the two equations \(x_v=0,\ x_v=1\) for each vertex, and the three equations
\[
                  x_u=0,\quad x_v=0,\quad x_u+x_v=1                     \tag{8}
\]
for each edge. A vertex gadget scores at most one and scores one exactly at \(0,1\), and an edge gadget scores at most two: if both unary equations hold the sum equation fails. On binary values the edge scores are \(2,2,2,0\) for \((0,0),(0,1),(1,0),(1,1)\), respectively. The zero vector attains the upper bound \(K=|V|+2|E|\). Thus the maximizers are precisely the incidence vectors of independent sets, one for each. Distinct residue assignments give distinct coset words, since the map includes each \(x_v\) as a coordinate. This reduction preserves the \(\#\mathrm{IS}\) count exactly, with known order \(K\). The witness count for any given required zero number is in \(\#\mathrm P\): take a basis of \(C\), guess its \(r\) field coordinates once with a fixed binary encoding per field element (reject unused binary patterns), and test the resulting word. Under the promised correct order this gives the normalized leading count in (3). No claim that finding the maximizing order and count together is a single \(\#\mathrm P\) witness problem is needed.

At (4), \(R_q(Z_0)=1/q\). For any displayed residue system write \(s(\xi)=|\{i:(A\xi-b)_i=0\}|\), counting rows with their labels, and \(m\) for the number of rows. Then
\[
                q^{n+m}G(Z_0\mathbf1)=
                    \sum_{\xi\in\mathbb F_q^n}q^{m-s(\xi)}=:P.         \tag{9}
\]
The scaled integer is itself a \(\#\mathrm P\) count: a field-residue witness \(\xi\) and a freely chosen field symbol for each unsatisfied row, with a unique symbol for satisfied rows, give exactly its summands. To extract \(\#\mathrm{IS}\) with one evaluation, start with (8) and copy each row \(k=n+1\) times. For the original system denote its number of rows by \(m\) and its known order by \(K\). In (9) applied to the copied system the integer \(P\) has a factor \(q^{k(m-K)}\). After division by this known factor it is
\[
                       \sum_\xi(q^k)^{K-s(\xi)} .
\]
Its constant coefficient in base \(q^k\) is the number of maximizing assignments, less than \(q^k\). Reading it by reduction modulo \(q^k\) uses one exact evaluation and polynomial bit computations. All inputs and outputs after scaling have polynomial bit length; the number of written rows is \(km\).

The homogeneous fixed-evaluation claim can also use one query. For a possibly affine copied instance with \(m'\) rows, let
\[
        P_b=\sum_\xi q^{m'-s_b(\xi)},\qquad
        P_0=\sum_\xi q^{m'-s_0(\xi)} .
\]
Replace each target \(b_i\) by \(b_i z\) for one extra residue variable \(z\), and add \(J=n+m'+1\) rows preferring \(z=0\), again with distinct private variables. All resulting observations are homogeneous. For \(z=0\), the extra rows are satisfied; for each fixed \(z\ne0\), scaling the original variables by \(z^{-1}\) identifies the remaining zero patterns with the affine system. Thus the new scaled integer is exactly \(P_0+(q-1)q^J P_b\). Since \(P_0\le q^{n+m'}<q^J\), integer division by \(q^J\) and then \(q-1\) recovers \(P_b\) with no interference. The previous extraction applies. In the homogeneous system the zero word gives order \(m'+J\), the only coset word with that order is zero, and the leading coefficient is \((q-1)^{m'+J}q^{-r}\). This separates an easy order and leading term from hard exact interior evaluation.

## 4. Syndrome interfaces

Take \(H\) with full row rank and \(\ker H=C\), computed by finite-field Gaussian elimination. The coset \(C-b\) is exactly the set of coordinate words satisfying
\[
                              \sum_i h_i c_i=s,\qquad s=-Hb .
\]
For a tree node with leaf set \(S\), a possible partial syndrome of any complete word belongs to
\[
                      \mathcal S_S=U_S\cap(s-U_{\bar S}).               \tag{10}
\]
Conversely every element of (10) is realizable by independent choices on the two sides. This is a nonempty affine coset of \(U_S\cap U_{\bar S}\) because \(s\) belongs to \(U_S+U_{\bar S}\). Compute a point and basis by Gaussian elimination in the explicit field representation. At the root the unique syndrome is \(s\).

For each state in (10) count the words of the subtree with precisely that partial syndrome, giving each leaf the weight \(R_i\) at zero and \(1\) otherwise. At a leaf with \(h_i\ne0\) the state determines the unique coordinate symbol; with \(h_i=0\), the only state is zero and the leaf contribution is \(R_i+q-1\). At a binary node use all child state pairs whose sum is the parent state and sum the products of their two weights. This preserves every word exactly once: its partial syndromes are uniquely determined, and any pair whose sum lies in (10) is compatible with a full extension. Since each interface has at most \(q^w\) states, one can process a node by at most \(q^{2w}\) child pairs, using a dictionary for parent states. Empty coordinate sets and the root need only the constant convention. The same proof works with arbitrarily unbalanced binary trees.

This gives an arithmetic circuit of polynomial size times \(q^{2w}\) for the full zero-pattern polynomial. The independent variables need not be expanded. For the full radial histogram use a univariate variable \(R\) at every leaf and ordinary coefficient convolution of degree at most \(m\); coefficients are nonnegative integers at most \(q^m\). Rank and (2)–(3) then give the rational integrals and limits. If evaluating at rational interior points, the denominator of every expanded weight product divides the product of the written denominators for each leaf, so reduced fractions also have polynomial bit heights (each word contributes one such product and there are at most \(q^m\) words). To recover only the order and count one can use the largest degree and its coefficient at each nonzero entry, maximizing degrees and adding tied counts. At width zero the states are singleton and the leaf formula does not loop over all \(q\) elements, so the procedure is polynomial in \(\log q\). This is a syndrome version of cycle-free code realization, not a new tree-realization theorem.

## 5. Width one over a varying field

We give a direct parsimonious reduction from counting satisfying assignments of a Boolean 3-CNF. Clauses may have exactly three literals, by repeating a literal when padding a shorter nonempty clause. Empty-clause cases can instead be sent to an explicitly unsatisfiable instance. Let \(c\) be the number of clauses. Choose \(d=2^a\ge\max(1,c)\) with \(d<2\max(1,c)\) unless \(d=1\), and use
\[
                     F=\mathbb F_5[\theta]/(\theta^d-2).
\]
This specified polynomial is irreducible. Indeed if \(\alpha^d=2\), then \(\alpha\) has multiplicative order exactly \(2^{a+2}\), since \(2\in\mathbb F_5^\times\) has order four and \(d\) is a power of two. The degree of any such root over \(\mathbb F_5\) is \(\operatorname{ord}_{2^{a+2}}(5)=2^a\). To verify the last equality, the base valuation is \(v_2(5-1)=2\); squaring adds one to \(v_2(5^{2^j}-1)\) because \(5^{2^j}+1\) has valuation one. An odd power leaves that valuation unchanged by the geometric-sum factor. Thus the smallest power of \(5\) congruent to \(1\bmod 2^{a+2}\) has exponent \(2^a\). Since the defining polynomial has degree \(d\), every root has full degree. This supplies the field in deterministic polynomial written size without searching for a large prime or an irreducible polynomial. For example, the local realization can use the unramified valuation ring \(\mathbb Z_5[\theta]/(\theta^d-2)\) with uniformizer \(5\), or \(F[[\pi]]\). Only the residue field is used by the reduction.

For each clause with literal values \(\ell_1,\ell_2,\ell_3\in\{0,1\}\) introduce two fresh bits \(u,v\) and the equality
\[
                    \ell_1+\ell_2+\ell_3=1+u+2v.                        \tag{11}
\]
It permits precisely satisfied clauses, and the two slack bits are then unique because the left side minus one is \(0,1,\) or \(2\). For binary inputs both sides differ by an integer in \([-4,2]\), so equality modulo \(5\) is genuinely the same condition. Expand negated literals as \(1-x_i\). Use the \(j\)-th basis position \(\theta^{j-1}\) to store the coefficients of clause \(j\). This makes the simultaneous equations (11) a single affine equality
\[
                             \sum_{i=1}^{N} w_i x_i=T                 \tag{12}
\]
over \(F\), where \(N\) counts all original and fresh Boolean variables. Since each position is independent, binary solutions of (12) are in bijection with satisfying assignments of the original formula. The written field and coefficients have polynomial bit size in the formula.

Build the \(2N+1\) residue coordinates
\[
            c_{i0}=x_i,\qquad c_{i1}=x_i-1,\qquad
                           c_*=\sum_i w_i x_i-T .                     \tag{13}
\]
These are of the form \(A x-b\) and the mapping into the coset is injective by the \(c_{i0}\). The pair \(c_{i0},c_{i1}\) contains at most one zero; it contains one iff \(x_i\in\{0,1\}\). Consequently the number of zeros is at most \(K=N+1\); it attains \(K\) precisely on binary solutions of (12). Via (2)–(3) this proves the claimed NP decision lower bound and the parsimonious lower bound for the coefficient at the supplied upper order \(K\). The coefficient is to be multiplied by the known \(q^N/(q-1)^K\) if expressed via the radial limit \(\lim_{t\uparrow1}(1-t)^K G(qt\mathbf1)\). If the formula is unsatisfiable, this limit is zero, not the leading coefficient at some lower actual order. The word count with a specified zero number is in \(\#\mathrm P\) also for these explicit varying fields, since a canonical field element has a polynomial-length coefficient string and arithmetic is polynomial.

Here is the width check, which uses the actual parity-check space, not the arity of (12). Equations
\[
             c_{i0}-c_{i1}=1\quad(1\le i\le N),\qquad
                        \sum_i w_i c_{i0}-c_*=T                       \tag{14}
\]
give a parity-check matrix of the underlying linear code. Its rows are independent (use the \(c_{i1}\) columns and the \(c_*\) column), and its solution coset is exactly (13). Its two columns at pair \(i\) are \(e_i+w_i e_*\) and \(-e_i\), while the last column is \(-e_*\). Build a leaf tree with each pair a cherry and treat each whole pair as one leaf at the contracted level, along with the last coordinate. Each cut is either a cut isolating a singleton, whose column space has dimension at most one, or a cut separating full pairs, optionally together with the last coordinate. In the latter case the support of the two column spans in the coordinate \(e_i\) is disjoint for every \(i\); their intersection is contained in \(\mathbb F_q e_*\). The displayed tree therefore has \(w\le1\). If some \(w_i\ne0\), the cut at the last coordinate has intersection dimension one. No bounded-arity assumption on (12) is needed for this width statement.

For an exact-order rather than upper-order promise, modify the Boolean formula before the reduction. Introduce one Boolean selector \(z\). With \(z=0\) permit only the all-zero assignment on the original inputs; with \(z=1\) permit exactly the original satisfying assignments. A Boolean circuit for that predicate extended by one variable per gate has a unique internal assignment for every input. The usual local defining clauses for binary AND/OR and unary NOT have size at most three and preserve that uniqueness; force the output bit to one. Thus the resulting 3-CNF has exactly \(1+\#\mathrm{SAT}\) assignments and is always satisfiable. Apply (11)–(14) to it. Now \(K=N+1\) is the actual nonzero order on all instances regardless of the original formula, and the same normalized leading count minus one recovers the original count. This is a metric, not a parsimonious, reduction to the promised-leading task. The degree bound \(d\) is still polynomial in the original formula size.

The positive width bound in Section 4 and the varying-field width-one obstruction are therefore compatible. An interface of dimension one has \(q\) states, and the field construction encodes a whole tuple of Boolean equalities in one such field coordinate. The results do not rule out algorithms polynomial in the numerical \(q\), nor do they prove hardness at bounded width and fixed \(q\).
