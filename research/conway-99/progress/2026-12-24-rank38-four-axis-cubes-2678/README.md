# Real four-axis cubes share the same 016/020/024 reversal budgets

Zhang, Yongxian

Write \(L_s=G_{0s}/2\) for unoriented raw neutral vectors of squared length \(s\), \(D=L_{16},\,R=L_{20},\,F=L_{26}\), and \(B=G_{337}\) for positive-charge 337 fields. The common incidence theorem below applies on every rank-38 candidate. Its exact numerical consequences include
\[
 D,F\le2\ \Longrightarrow\ B\ge2678;\qquad
 D\le2,\ B=0\ \Longrightarrow\ F\ge73\quad(G_{026}\ge146).
\]
They improve [the previous singular-016 price](https://github.com/mxym/math/commit/267b84764bb5a00050477d50e726a2c512c28a8e). Neither is the exclusion of the entire graph.

### Actual repeated completions, not abstract four-tuples

An unoriented triple of true mutually perpendicular axes \(r,s,u\) is an actual box if all four corner lines \((\pm r\pm s\pm u)/2\), up to overall sign, are genuine unit 018 fields. Fix an unordered pair of distinct physical axes and let \(m(r,s)\) be the number of unoriented third axes completing it. This is equivalent to the existing [thirteen physical axis types](https://github.com/mxym/math/commit/67846254ab010b53a1be8be5b7b7d2cfa396fde0).

If \(u,v\) are *distinct* third-axis completions of \((r,s)\) they have equal squared norms \(72-r^2-s^2\); choose either sign for each. Set \(g=(u+v)/2,\ h=(u-v)/2\). These are actual integral neutral lattice fields: each is the difference of two existing 018 corners with equal signed \(r,s\) coordinates (use \(-v\) for the sum). They are nonzero, mutually perpendicular, and perpendicular to \(r,s\); changing orientations or swapping the two completions changes only the signs/order of \(g,h\). All sixteen signed combinations
\[
              (\pm r\pm s\pm g\pm h)/2
\]
are true 018 fields: the last two signs give exactly \(\pm u\) or \(\pm v\). Their eight unoriented lines are pairwise distinct by linear independence. Conversely, *from an actual such four-axis cube*, every choice of two base axes gives the unordered completion pair (sum and difference of the remaining two). These sums/differences are themselves genuine neutral lattice vectors, from differences between opposite-in-those-coordinates corners. This proves a one-to-one correspondence, for each choice of unordered physical base pair, between its unordered completion pairs and cubes containing that pair. It never asserts a formal completion exists.

Every one of the four cube axes is the difference of two distinct nonantipodal true 018s. Thus its squared length is even and at least 16 (absolute product at most 10), and cannot be 18 by [absolute 9 exclusion](https://github.com/mxym/math/commit/bae7f7c414e2ed78ac92581b54b116fcf463504d). Their squared lengths sum to 72. The only possibilities are \(16,16,16,24\) and \(16,16,20,20\). Write \(A,C\) respectively for the numbers of these *actual unoriented* four-axis cubes. Fixed three unoriented axes have at most one fourth axis. Indeed their squared-length sum \(S\ge48\); two different fourth axes \(z,z'\) would give distinct corner lines whose maximum absolute product is at least \(S/4\ge12\) (take identical signs on the three shared coordinates and choose the favorable fourth signs). This is impossible. Consequently \(A\le\binom D3\).

For each unordered cost pair sum over distinct unordered actual axes of that pair of costs, using \(m=m(r,s)\). The four exact second-moment counts are
\[
 \sum_{16,16}\binom m2=3A+C,\qquad
 \sum_{16,20}\binom m2=4C,\qquad
 \sum_{16,24}\binom m2=3A,\qquad
 \sum_{20,20}\binom m2=C .
\]
The coefficients are exactly the numbers of unordered pairs of each cost type inside the two possible four-axis multisets. By the [previous four-dimensional reverse code](https://github.com/mxym/math/commit/d7fefd71d2f7cf9ff2c5c9532c226ddfc16ef8a6), each \(16,16\) pair has \(m\le12\). Hence \(3A+C\le11W_{16,16,40}/2\le66\binom D2\). Summing \(m\le1+\binom m2\) over base pairs gives simultaneously
\[
 W_{16,24,32}\le D L_{24}+3A,\quad
 W_{16,20,36}\le DR+4C,\quad
 W_{20,20,32}\le\binom R2+C.
\]
This is not three independent supplies: the same \(A,C\) occur throughout. The bounds remain valid if some physical base pairs are nonperpendicular since those have no completions. In particular if \(D=0\), \(W_{20,20,32}\le\binom R2\) exactly as a necessary bound, even in the presence of any other marker.

For \(D\le2\), \(A=0\) and any \(16,16\) base has \(m\le4\). To see this, for two distinct cost-40 completions \(u,v\), their half-vectors have squared norm 10. If their product is nonzero the resulting cube must be type \(A\) (the remaining cost-16/24 axes have different norms). Otherwise the two new axes have the same norm 20. Thus all the completion half-vectors are pairwise orthogonal. They have nonzero norm \(10\bmod7\) in the nondegenerate four-dimensional perpendicular complement of the two base axes in the rank-38 residue space; hence they are independent there. Consequently
\[
 W_{16,16,40}\le4\binom D2\le2D,\qquad C\le3W_{16,16,40}/2.
\]

### What the actual cube occupies

All its axes are unit at nonzero coordinates. For completeness, a charge-one field \(b\) of squared norm at most 19 cannot exist. Orient it to have \(\sum b=-11,\ Ab=-4b-2\mathbf1\). Its positive mass \(p\le4\); a negative entry \(\le-2\) would require at least 6 neighboring positive mass. Hence all negatives are \(-1\), in number \(11+p\), and \(p+\sum_{b_i>0}b_i^2\le8\). If all positives are ones, all negatives see at least two positives, impossible since \(2\binom p2<11+p\) and two stations have at most two common neighbors. With a positive two, the positive list is either \(2\) or \(2,1\). Every negative sees the two, but its eigen-equation gives at most \(10\) or \(11\) negative neighbors, fewer than \(13\) or \(14\). Thus a neutral \(x\) of cost at most 24 cannot have \(|x_i|\ge2\): subtract \(\operatorname{sgn}(x_i)d_i\), where \(d_i=3e_i-Ae_i\), to produce a charge-one field of norm at most \(24+23-28=19\). Here \(d_i^2=23,\ d_i\cdot x=7x_i\). At every cube station the number of active axes is even and at most two, since *all* signs of their half-sum are true integral unit 018s. Their total support mass is 72, so exactly 36 stations carry two axes and the other 63 carry none.

### Exact common-population price

Use the exact 169-coordinate source model and actual singular kernels from the previous certificate. Write \(X=W_{16,24,32},\,K=W_{16,16,40}\). Under \(D\le2\) the supplemented rows used in the two duals are
\[
 X\le2 L_{24},\quad W_{16,20,36}\le2R+22K,\quad K\le2D .
\]
Here 22 is conservative: \(4C\le6K\) already. In the chamber \(R\le800\), combine \(X\le2L_{24}\) with \(W_{20,20,32}\le\binom R2+3K/2\) and \(\binom R2\le799R/2\). In the other chamber include \(R-800\ge0\). The previous rows degree26 and inc26, if used, are valid also for \(D=2\): a single 026 axis has at most \(D\) incident \((16,26,30)\) boxes; the per-axis quadratic inequality \(n^2\le77n/2+7D\) excludes \(n\ge39\). Its pair count then gives \(4W_{20,26,26}+2W_{22,24,26}+2W_{16,26,30}\le37a_5\). Both chambers allow actual 016, 026 and 337.

The two rational prices give constants \(c_1\in(2677,2678), c_2\in(2751,2752)\), respectively; the first uses 97 positive rows/53 equalities and the second 95/52. The verifier reconstructs all 169 affine coordinates, not just the objective. To remove \(F\le2\) while retaining \(D\le2\), let \(p\) in each chamber denote its own exact multiplier list. Replace the budget \(2-F\) by zero, and each \(F/2\) in the \(P\) and \(W_{20,26,26}\) bounds by \(\binom F2\). All other rows used remain true, including \(W_{16,26,30}\le2F\). Thus
\[
 B\ge c_i-(F-2)p_{\rm budget26}
      -F(F-2)(p_{\rm Pmax}+p_{\rm q26q26})/2.
\]
These functions decrease at every integer through \(F=72\), where both are strictly positive (first \(>45\), second \(>75\)). This proves \(F\ge73\) if \(B=0\), without assuming a maximum 026 population. These are lower bounds on true counts, not evidence that any candidate exists.

Run **python -I verify.py INPUT_DIR** next to price.json with the same two immutable atlas inputs as the preceding proof. Only the Python standard library is needed. The numeric optimizer is not part of verification.

Independent cold replay of both chambers passed all 169 rational coordinates (97/53 and 95/52 price counts), the strict constants, and the two integer consequences. Exit 0.
