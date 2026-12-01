# Extremal noncoprime families with prescribed prime supports

**Research note, 1 December 2026.** Proof checked internally, not externally refereed.

Fix a finite set \(S\) of **odd** primes and a nonempty family \(\mathcal L\) of nonempty subsets of \(S\). An integer \(n\) of type \(A\) has \(\{p\in S:p\mid n\}=A\), an exact support condition. We allow arbitrary \(\mathcal L\), not necessarily closed under supersets. Let \(M_{\mathcal L}(X)\) be the largest size of a subset of \(\{1,\ldots,\lfloor X\rfloor\}\) of allowed types in which any two distinct integers share a prime.

For each \(A\in\mathcal L\) let \(w_A=\prod_{p\in A}p^{-1}\prod_{p\in S\setminus A}(1-p^{-1})\), the density of its type. On the graph with vertices \(\mathcal L\) and an edge between disjoint types, put
$$
\mathcal P=\{(v_A):0\le v_A\le1,\ v_A+v_B\le1\text{ on every edge}\},
\qquad
D=\max_{v\in\mathcal P}\sum_A w_A v_A.
$$

**Theorem.** We have
$$
M_{\mathcal L}(X)=DX+O_S(\sqrt X).
\tag{1}
$$
The value \(D\) is attained by a half-integral vector \(v_A\in\{0,1/2,1\}\). Such a vector is realized by a periodic template \(T_v\): within each type take no integers, only even integers, or all integers, respectively.

There is also quantitative stability. For any admissible \(F\subseteq[1,X]\), define its deficit by \(\eta=(D-|F|/X)_+\). There is a half-integral **optimal** vector \(v\) such that, for large \(X\),
$$
\big|F\mathbin{\triangle}(T_v\cap[1,X])\big|
\ll_{S,\mathcal L}\eta X+\frac{X}{\log X\log\log X}.
\tag{2}
$$
In particular all asymptotically extremal families are close, in symmetric difference \(o(X)\), to these periodic templates.

This applies to fixed odd anchors \(n_1,\ldots,n_k>1\) that already share a prime pairwise: take \(S\) to be their combined prime support, and allow the types meeting every anchor's support. Requiring the anchors themselves makes no difference for \(X\ge\max_i n_i\), since any family of allowed types can be augmented by all the anchors.

**Prior work and scope.** For the special case asking that each integer have a prime from one prescribed finite set, [Ahlswede and Khachatrian (1996), Theorem 1 and its Corollary](https://www.math.uni-bielefeld.de/ahlswede/homepage/public/109.pdf) give the stronger exact finite answer for \(X\) at least the product of those primes, resolving the refined Erdős–Graham question [#534](https://www.erdosproblems.com/534). [Ahlswede and Blinovsky (2006), Theorem 3](https://www.math.uni-bielefeld.de/ahlswede/homepage/public/210.pdf) restrict the witness prime set for the related problem forbidding \(k+1\) pairwise coprime members while requiring a prime from one specified set. Our setting is arbitrary exact support types and pairwise intersection, with a stability statement about all near-maximizers. The half-integrality itself is the classical fractional vertex-packing fact ([Nemhauser–Trotter](https://doi.org/10.1007/BF01580444)); we reprove what is needed. The product-spectrum calculation is related to the weighted disjointness operator in [Friedgut's intersection stability paper](https://kam.mff.cuni.cz/~dsemweb/0910/intersect_fam.pdf), but here it is applied across two prescribed integer classes, with a finite CRT error and a separate arithmetic translation for (1). A focused search did not find this general exact-type statement and quantitative rigidity in those sources. The theorem is not uniform in a growing \(S\) or a moving set of anchors.

## 1. The extremal value

Write \(M=\prod_{p\in S}p\). Each type consists of \(Mw_A\) residue classes modulo \(M\). Let \(r,s\) be two classes belonging to disjoint types. Put \(d=\gcd(s-r,M)\), so \((s-r)/d\) is coprime to \(M/d\). By the prime number theorem in a fixed arithmetic progression, for all sufficiently large \(X\) there is a prime \(q\in[\sqrt X,2\sqrt X]\) with \(q\equiv(s-r)/d\bmod M/d\). If \(M/d=1\) there is no residue condition. Take \(q\) above the primes of \(S\), as holds eventually. The translation \(n\mapsto n+dq\) sends class \(r\) into class \(s\). Its paired members have gcd dividing \(dq\). No prime dividing \(d\) can divide both, by disjointness of types. Thus pairs are coprime unless \(q\mid n\). There are \(O_S(\sqrt X)\) omitted members at the ends of the two classes and at most \(X/q=O(\sqrt X)\) exceptional pairs, each count uniform in \(r,s\). Since at most one member of each coprime pair can be in \(F\),
$$
|F\cap(r\bmod M)|+|F\cap(s\bmod M)|
\ \le\ X/M+O_S(\sqrt X).
\tag{3}
$$

Put \(u_A=|F\cap\{n:\mathrm{type}(n)=A\}|/(w_AX)\). Averaging (3) over the residues of each type yields \(u_A+u_B\le1+O_S(X^{-1/2})\) for every edge. Each \(u_A\) is in \([0,1+O_S(X^{-1})]\) by residue counting. Divide all coordinates by \(1+C_S X^{-1/2}\) for a sufficiently large fixed constant; the result is in \(\mathcal P\). The objective before division is exactly \(|F|/X\), proving the upper bound in (1).

For half-integrality, if an extreme point has a coordinate strictly between 0 and 1 and different from \(1/2\), follow the graph of tight edges from this coordinate. Along each edge the values alternate between \(a\) and \(1-a\), with \(a\notin\{0,1/2,1\}\), so the tight component is bipartite. On this component a sufficiently small perturbation adding a constant on one side and subtracting it on the other is feasible in both directions: all other inequalities have positive slack. This contradicts extremality. Existence of an optimizing vertex follows from boundedness of the finite polytope. For every feasible half-integral vector the corresponding template is admissible: two members of overlapping types share a prime of \(S\); disjoint types with both coordinates positive necessarily both have coordinate \(1/2\) and hence both members are even. The template has period \(2M\) and its count is \(X\sum_Aw_Av_A+O_S(1)\). Taking an optimal vertex gives the lower bound in (1).

## 2. A disjoint coupling and its stability inequality

For a type \(A\) and a parity \(e\), let \(x_{A,e}\) be the proportion of \(F\) in the entire integer class with that type and parity, truncated at \(X\). Use \(e=0\) for even and \(e=1\) for odd. Each such class has size \(w_AX/2+O_S(1)\). We prove the following uniform bound for disjoint \(A,B\in\mathcal L\) and parities \(e,f\) that are **not both even**. If \(x=x_{A,e}\) and \(y=x_{B,f}\), then
$$
x+y\le1+O_S(\epsilon_X),\qquad
x(1-x)+y(1-y)\le2(1-x-y)+O_S(\epsilon_X),
\quad \epsilon_X=\frac1{\log X\log\log X}.
\tag{4}
$$

To construct the coupling, take \(Y=c\log X\) for a sufficiently small absolute \(c>0\), and set
$$
\mathcal Q=\{p:3\le p\le Y,\ p\notin S\},\qquad
Q=2M\prod_{p\in\mathcal Q}p.
$$
The Chebyshev bound \(\sum_{p\le Y}\log p\ll Y\) gives \(Q\le X^{1/4}\) for large \(X\) with \(S\) fixed. For each \(p\in\mathcal Q\) choose two bits \((Z_p,W_p)\) with probabilities \(1/p,1/p,1-2/p\) on \((1,0),(0,1),(0,0)\), independently over the primes. A bit 1 prescribes residue 0 modulo \(p\); conditional on a bit 0 choose a uniform nonzero residue. In the two sampled integers, choose all residues independently conditional on the paired bit vectors, subject to their fixed parity and prescribed types on \(S\). CRT then specifies one residue class modulo \(Q\) for each integer. Finally choose the two integers independently and uniformly in those respective classes up to \(X\). All the classes met here are nonempty for large \(X\).

Let \(U,V\) indicate membership of the two sampled integers in \(F\). Marginally each residue modulo \(Q\) within the specified parity and type is equally likely: the chosen bits have means \(1/p\), and the choices of other residues are uniform. Each residue class has \(X/Q+O(1)\) occupants. Thus each sampling marginal differs from uniform on the full parity/type class by \(O_S(Q/X)\) in total variation, and \(\mathbb E U=x+O_S(Q/X)\), \(\mathbb E V=y+O_S(Q/X)\).

There is no common prime at 2, in \(S\), or in \(\mathcal Q\). Conditional on full chosen residues, for any other prime \(p\le X\), CRT gives the bound \(1/p+O(Q/X)\) for divisibility of either integer. Conditional independence therefore gives
$$
\Pr(\text{some common prime})
\ll \sum_{p>Y}p^{-2}+\frac{Q}{X}\sum_{p\le X}p^{-1}+\frac{Q^2}{X}
\ll_S\epsilon_X .
\tag{5}
$$
Here the first term is \(O(1/(Y\log Y))\) by the prime-counting upper bound, and using all positive integers for the number of terms gives the stated last term. Distinct allowed disjoint types ensure the paired integers are distinct. Thus admissibility and (5) give \(\mathbb E UV=O_S(\epsilon_X)\), which already implies the first inequality of (4).

For the second inequality, condition on the bit vectors. Conditional on them the samples are independent, so their covariance is the covariance of the respective conditional expectations \(a(Z)\) and \(b(W)\). For each \(p\in\mathcal Q\), let \(h_p\) be the centered bit normalized to have variance one. Then
$$
\mathbb E[h_p(Z_p)h_p(W_p)]=-1/(p-1).
$$
Use the orthonormal bases of products \(\prod_{p\in I}h_p\) for the two bit vectors. Terms with different index sets have zero joint expectation; terms with the same nonempty index set have absolute joint expectation at most \(1/2\). Expanding both conditional expectation functions and using Cauchy–Schwarz and the variance bound under conditioning,
$$
|\operatorname{Cov}(U,V)|\le
\tfrac12\sqrt{\operatorname{Var}(U)\operatorname{Var}(V)}.
$$
It follows that
$$
\tfrac12\big(\operatorname{Var}(U)+\operatorname{Var}(V)\big)
\le \operatorname{Var}(U+V)
\le \mathbb E(U+V-1)^2
=1-\mathbb E U-\mathbb EV+2\mathbb E UV .
$$
Insert the marginal estimates and (5) to prove (4). In particular, saturating a cross constraint between such parity classes forces each of the two densities near zero or one, not merely their sum near one.

## 3. Rounding all near-maximizers

Keep the vector \(u\) of §1, let \(\beta=C_S X^{-1/2}\) as there, and put \(\widetilde u=u/(1+\beta)\in\mathcal P\). Its objective is at least \(D-\eta-O_S(X^{-1/2})\), and
$$
u_A=(x_{A,0}+x_{A,1})/2+O_S(X^{-1}).
$$
Each weight \(w_A\) is strictly positive and fixed. Starting from \(\widetilde u\), increasing a single coordinate \(A\) is feasible up to the smaller of its upper-box slack and its incident edge slacks (ignore the latter if there are no edges). Optimality of \(D\) bounds this possible increase by \(O_{S,\mathcal L}(\eta+X^{-1/2})\).

Write \(\Delta=\eta+\epsilon_X\). For each type \(A\) we therefore have one of two possibilities. If the box slack is \(O_{S,\mathcal L}(\Delta)\), both of its parity proportions are \(1+O_{S,\mathcal L}(\Delta)\). Otherwise some disjoint type \(B\) satisfies \(u_A+u_B=1+O_{S,\mathcal L}(\Delta)\). On this edge apply (4) to both opposite-parity pairs. Each pair has sum at most \(1+O_S(\epsilon_X)\); the two sums together are \(2+O_{S,\mathcal L}(\Delta)\). Hence each is \(1+O_{S,\mathcal L}(\Delta)\), and (4) implies
$$
x_{A,e}(1-x_{A,e})=O_{S,\mathcal L}(\Delta)
$$
for both parities, and likewise for \(B\). Each parity density is thus within \(O_{S,\mathcal L}(\Delta)\) of 0 or 1. This proves such an alternative for every type.

For sufficiently small \(\Delta\), there is no type whose densities round to odd-only. Such a type is not in the box case, so an incident tight edge as above exists. Saturation of both opposite-parity bounds forces the partner type to round to odd-only as well. But their odd/odd densities would then sum to \(2-O_{S,\mathcal L}(\Delta)\), contrary to (4) for two odd classes. Therefore rounding gives only the types none, even-only, and full. Their half-integral vector \(v\) is feasible: any violation on an edge would have sum at least \(3/2\) after rounding, contradicting (3) after averaging because each \(u_A\) changed by \(O_{S,\mathcal L}(\Delta)\).

The template \(T_v\) and \(F\) differ by \(O_{S,\mathcal L}(X\Delta)\) integers, as is seen by summing the per-parity discrepancies. Moreover the value of \(v\) is within \(O_{S,\mathcal L}(\Delta)\) of \(D\). There are only finitely many feasible rounded vectors, whose objective values are fixed, so for sufficiently small \(\Delta\) the rounded vector necessarily is **optimal**. When \(\Delta\) is bounded below by the fixed threshold used in this argument, (2) follows by comparing with any optimal template and enlarging the implicit constant. This completes the proof of stability.

## 4. Checks and the parity assumption

For \(S=\{11,13,17\}\) and the three singleton types, the graph is a triangle. Up to a common factor the weights are \(1/10,1/12,1/16\), so one half of their sum exceeds the largest single weight. Thus the only optimizing vertex is the all-half vector, and all near-maximal families approach the corresponding even-only template. This also shows why restricting the optimization to integral vectors gives the wrong density. A second example is the five cyclic neighboring pairs of primes from \(\{101,103,107,109,113\}\) in the listed order; their disjointness graph is a five-cycle and the all-half vector is again the unique optimizer. The ratios of their largest and smallest weights are below \(5/4\), so any integral stable set (at most two vertices) gives strictly less. The perturbation in §1 also applies to a half-integral component if its tight graph is bipartite, so any fractional vertex must contain a tight odd cycle. For the five-cycle this forces the entire all-half vector.

The use of 2 outside \(S\) is essential to the stated theorem. For example add 2 to the triangle's specified set but keep the same three exact singleton types, thereby forcing all members to be odd. The same arithmetic translation gives the LP upper bound with each weight halved. If a sequence attained that upper bound asymptotically, its profiles would tend to the unique all-half optimizer by compactness. However the odd/odd inequality (4) still holds for the three odd classes by the same coupling with 2 fixed (use the squarefree modulus with 2 occurring just once), and at the limiting densities \(x=y=1/2\) it fails (\(1/2\le0\)). In this all-odd example the limiting upper density is strictly less than the LP number, not merely beyond the scope of the template construction.

For separate finite checks, all half-integral profiles were exhaustively evaluated in the triangle and five-cycle examples (11 and 57 feasible profiles, respectively), with exact rational weights. At the cutoff \(X=64\), maximum compatible families counted directly over integers and template sizes were separately checked for all 127 nonempty type lists on each of five three-prime sets. These calculations check small-instance consistency only and are not used for any asymptotic claim.
