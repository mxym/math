# A fixed long direction at a positive 337 root: no clique of four transverse 020s

Zhang, Yongxian

**Theorem.** Let the 99-graph have no genuine 026. Fix a vertex \(p\), an oriented physical neutral field \(\delta\) of norm squared 44, and all its receipts \(b_i,c_i=b_i-\delta\), both genuine 337s positive at \(p\). Join two receipts when their transverse distance \(\|b_i-b_j\|^2/2\) is 10 (a true 020). This graph has clique number at most **three**, at any rank. The theorem does not say that every graph of 020 axes has this bound. Six necessary profiles for a triple remain; none is asserted realizable.

The [long-axis rectangle theorem](../2026-12-29-337-long-axis-rectangle-stock/README.md) (commit d44dfd8234aa1abefebf37396ad9984bccdbeb13) bounds the whole-graph multiplicities over the same two axes by 19/6/2/2 for transverse half-norms 7/8/9/10. With \(\beta(s,n)=\min_{\sum s_i=s}\sum_{i=1}^n\binom{s_i}{2}\), Turan now gives the **all-root, single-long-axis** inequality
\[
 \sum_p\beta(m_{p,\delta},3)\ \le\ 19F_\perp(\delta)+6D_\perp(\delta)+2N_\perp(\delta).
\]
The three counts are physical Fano, 016 and 018 lines perpendicular to \(\delta\); only receipts with the named positive root count. At one fixed \(p\), distinct pairs yield distinct short axes and the multiplicities 19/6/2 can instead be replaced by 1/1/1 in that one-root inequality. Replacing the perpendicular populations by the unfiltered stocks is safe. If \(F\le10,D\le142,N\le128\), the least convex cost over the at most \(55+3k\) zero sites of \(\delta\) (where the receipt root must lie) gives respectively \(M_\delta\le737,759,782\) at \(k=0,1,2\) double sites; see the exact numbers printed by the verifier. This claim is neither a bound on the number of long directions nor a solution of the whole branch.

## All candidate mother colourings

A 337 field \(b\) has two positives, 35 negatives, \(Ab=-4b-6\mathbf1\). In no-026 the two positives are nonadjacent, both their common neighbours negative; at either positive, its four zero neighbours form an independent set. These are the existing no-026 337/Hoffman-switch restrictions, not assumed for general unrestricted fields. Use \(r(u,v)=37-u\cdot v\). In a transverse-020 clique, \(r(b_i,b_j)=r(c_i,c_j)=10\), \(r(b_i,c_i)=22\), \(r(b_i,c_j)=32\) for \(i\ne j\) since all transverse differences are perpendicular to \(\delta\). For the last equality, the shared positive \(p\) and at least six common negatives in its 14-neighbour star already give the common-positive-root bound \(32\). Equality forces disjoint four-zero sets in that star, exactly six shared negatives there, no shared negatives outside the star and the two secondary positives hitting opposite negatives. All pairs used below are actual fields, not residue classes.

Write \(m=3\) or \(4\). Classify the sites by \(p,N(p),\) and the 84 remaining sites, and by all \(2m\) signs. Let \(u_+,u_-\in\{0,1\}\) indicate a positive or negative double of \(\delta\), and \(k=u_++u_-\). A double uses the corresponding secondary positive in every receipt; otherwise that side has private secondaries, one per receipt at distinct sites of the corresponding sign of \(\delta\). Indeed the required cross oppositions prohibit another secondary sharing such a site without a double; a secondary cannot be a zero site of \(\delta\) either (already two positives shared there and at \(p\) within a receipt; at another receipt the cross opposition would give a difference of two in a signed-unit transverse 020). Conversely at a singleton of \(\delta\) not carrying that side's secondary, the signs are \(0,-1\) (or reverse). Nonzero sites of \(\delta\) outside this list are impossible. Norm and zero sum give \(22-3u_+-u_-\) positive singleton sites and \(22-u_+-3u_-\) negative ones. Reverse all receipts to take \(u_+\ge u_-\).

The \(p\)-star has \(j\) singleton sites of each sign of \(\delta\), \(0\le j\le4\), since it contains no positive field values and each field has four zeros. The other \(4-j\) zero sites \(S_i\) of a receipt in this star are disjoint across receipts by the radius-32 equality. The other \(14-2j-m(4-j)\) star sites are common negative. Outside the star, at inactive sites, the common negatives of a single receipt form \(T_i\), disjoint across receipts by the same equality. Counting its 35 negatives gives \(|T_i|=4+j+k\); all remaining inactive far sites are common zero. This completely fixes all colour populations, implemented by physical.mother. The fields' 99 individual entries, norms, sums and all cross products are checked. The arithmetically possible \(j\)'s for \(m=4\) are 1..4 at each double signature.

## Exact physical flag prices

Use nonnegative variables for the counts of ordered, distinct-site pairs and triples, grouped by their vertex colours and the induced edge pattern. Vertex-count products give the pair marginals. For a pair \(x,y\) of adjacency \(e\), the sum of its triple counts over a third colour \(z\) is its pair count times \(n_z-[z=x]-[z=y]\) (brackets denote colour equality). Summing the third-site neighbours of \(x\), its common neighbours with \(y\), and its neighbours weighted by field \(b\), gives respectively \(14-e,\ 2-e,\ -4b(x)-6-e b(y)\) times the pair count. Ban only wrong \(p\)-star edges, two near zeros adjacent for a field, and a near zero adjacent to a secondary positive for that same field. Counts may be averaged over permutations of the \(m\) receipts and, for equal double flags, simultaneous reversal. These are symmetries of the necessary equations, not assumed graph automorphisms. Swapping the two or permuting the three positions tracks the same ordered count with its permuted labels.

The verifier **regenerates** every coefficient from these rules and multiplies by the included signed integer prices. Every combined column is nonnegative and the constant strictly negative. For four, all eleven colourings except \((u_+,u_-,j)=(0,0,2)\) die. For three, nine of fifteen die; the six remaining triples are \((0,0,1/2/3),(1,0,1/2),(1,1,1)\). No conclusion about realization is drawn from absence of a separator.

## The remaining four-receipt board and its common shadow

There are four mutually disjoint blocks. In block \(i\), the positive part \(U_i\) of \(X_i\) contains two near sites \(S_i\) and the two far secondaries \(u_i,v_i\) of \(b_i,c_i\); its negative part is \(T_i\) of size six. Thus \(X_i=\mathbf1_{U_i}-\mathbf1_{T_i}\) and \(X_i-X_j=b_i-b_j=c_i-c_j\). None of this makes the \(X_i\) eigenvectors. Their common shadow \(H=(A+4I)X_i\) and the integer \(a=X_i\cdot H\) do not depend on \(i\), by symmetry of \(A\) and \(A(X_i-X_j)=-4(X_i-X_j)\). With \(A^2=12I-A+2J\),
\[
 H(p)=2,\qquad AH=3H-4\mathbf1,\qquad \sum H=-36,\qquad \|H\|^2=7a+8,\qquad H\cdot b_i=H\cdot c_i=12 .
\]
Let \(Z=\sum_iX_i\), \(W_i=H-2Z+X_i\), and \(d_x=(3I-A)e_x\). Since \(W_i=2\sum_j(X_i-X_j)-(3I-A)X_i\) is a neutral-field sum minus a station combination with coefficient sum \(-2\), it is an integral charge-two field. Its squared norm is \(138-7a\): the cross term of \(H\) with \(-2Z+X_i\) is \(-14a\), and this latter vector has squared norm 130 from disjoint blocks. At \(p\), \(W_i(p)=2\), hence \(W_i-d_p\) has charge one and squared norm \(125-7a\) (for charge \(q\), \(w\cdot d_p=7w(p)+2q\) and \(\|d_p\|^2=23\)). Its shell floor 21 gives \(a\le14\).

The \(S_i\) pair is independent; neither of its sites is adjacent to either secondary, since the two positive-pair caps must be negative. The only possible positive-positive edge within a block is \(u_iv_i\). Let \(E\) denote the number of \(U_i\)-to-\(T_i\) edges, and \(e_U,e_T\) the same-shore edge counts. The six pairs of \(U_i\) have total room at most eleven for common neighbours in \(T_i\): the near pair already has \(p\). If \(E\ge15\), six integer degrees summing to at least 15 cost at least twelve pairs. Thus \(E\le14\) and \(a=40+2(e_U+e_T-E)\) gives \(a\in\{12,14\}\).

### When a=12

Then \(E=14,e_U=e_T=0\) in every block. At a site of \(U_i\), \(H(u)=4-d_{T_i}(u)\); at a site of \(T_i\), \(H(t)=d_{U_i}(t)-4\le0\). The sums on \(U_i,T_i\) are 2 and \(-10\). The total common-neighbour budget for fifteen nonedges of \(T_i\) is 30. Its own four \(U_i\) use
\[
 \sum_{U_i}\binom{4-H(u)}2=17+\tfrac12\sum H(u)^2\ \ge18.
\]
For each other \(T_j\) the identity \(d_{T_i}(t)=d_{U_i}(t)-H(t)\) costs at least \(\sum_{T_j}\binom{-H(t)}2\ge4\) by balancing. Exactly \(18+3\cdot4=30\) are available, so equality throughout: on \(U_i\) the values are \(1,1,0,0\), on \(T_j\) they are four \(-2\) and two \(-1\). Since all the latter are negative, no edge joins \(U_i\) to \(T_j\) for \(i\ne j\). Consequently the \(H=1\) sites in each pair \(U_i,U_j\) are perfectly matched, and no other edge joins these two sets. At least one of the two near sites of each \(U_i\) has \(H=1\): if both had \(H=0\) their two 4-subsets of the six \(T_i\) would have two common sites besides \(p\).

Among these eight \(H=1\) sites let \(s\) be near. They have degree 3 on this subgraph, the near sites at most one near neighbour each, and each far site at most two near neighbours. Thus \(2s\le2(8-s)\) and \(s\ge4\), forcing exactly one near per block, with the four near sites perfectly matched among themselves. In the degree-three graph this means that two blocks paired by the near perfect matching connect same roles (near-near and far-far), while the other block pairs connect opposite roles. Each triangle of block labels contains exactly one near matching edge and two opposite substitutions. Its two-lift therefore splits globally into two \(K_4\)'s (or check the three possible matchings). A \(K_4\) violates \(\lambda=1\).

### When a=14

Now \(E-e_U-e_T=13\), hence at most one internal edge. The finite block check enumerates every multiset of six 4-bit columns (negative sites are interchangeable), possible \(u_iv_i\), and the possible one internal negative edge. It checks \(\lambda,\mu\) upper bounds on the actual 11-site induced graph including \(p\). On all ten sites \(H\) is computed directly because \(X_i\) vanishes outside. For a block retain the tuple
\[
 (H(S_i),H(u_i),H(v_i),H(U_i\cup T_i),\sum_{U_i\cup T_i}H(x)^2)
\]
where the set arguments are sums. There are 642 boards, 52 tuples, minimum energy 24. The six exterior classes besides \(p\) have sizes \(2,2,2,16,16,20\): near singleton \(+,-\), near all-negative \(B\), far singleton \(+,-\), far zero. If \(s,u,v,d,e\) are the component sums over all four block tuples, and \(a_+,a_-,b\) their three near exterior \(H\)-sums, then
\[
 a_++a_-+b=2-s,\quad a_++a_+^{far}+b=a-10-s-u,\quad
 a_-+a_-^{far}+b=a-10-s-v.
\]
These follow from \(AH(p)=2,\ H\cdot c_i=H\cdot b_i=12,\ X_i\cdot H=a\). The six exterior sums total \(-38-d\) and their square budget is \(7a+4-e\). For a class with a fixed sum use the balanced integer lower bound on squares. The three near classes have only two points, and at most six squares remain outside, so searching their sums between \(-8\) and 8 is conservative. Of 454 four-tuple totals allowed by the basic energy, exactly one survives, with exactly one *ordered* tuple combination: four copies of \((1,1,1,-8,24)\).

In each block \(e_U=e_T\) from its \(H\)-sum \(-8+2(e_U-e_T)=-8\), hence both vanish. Integer energy 24 forces its two near \(H\)'s to be 1 and 0; the two far positives have value 1, while the six \(T_i\) comprise five \(-2\)'s and one \(-1\). The six exterior classes have total \(-6\) and square sum 6, hence all are 0 or \(-1\). If \(b'\) is the number of minus ones among the two near all-negative sites, the two sign classes (each combining near and far) have sums \(-4+b'\) each; far zeros then have sum \(2-b'\). Therefore \(b'=2\); all near singleton sites are zero by the star equation. On each far sign exactly two are \(-1\), fourteen zero.

The final exact star check refines the colour table by this \(H\); enforces no same-shore internal edge in any single block; and adds the four station equations \(AX_i=H-4X_i\) and \(AH=3H-4\mathbf1\) to each pair's third-site flag row. On its 3,168 columns and 4,778 equalities, the 2,465 given nonzero signed integers have combined RHS \(-82\); the **least** combined column is \(80\). This eliminates the sole final \(a=14\) distribution. No higher clique need be enumerated since it contains four vertices.

## Replay

Run python3 -B verify.py in this directory (Python 3.10+; no solver, packages or network). The base64/zlib JSON contains only signed integer multipliers, not solver statuses. The population, all flags, all column coefficients, square budgets and remainders are rederived before checking their signs. Endpoint bounds concern true 337 receipts; no existence, rank exclusion, or general 020-graph theorem is inferred.
