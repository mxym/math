# A third negative pin rules out the single-seven eleven-source pencil

Zhang, Yongxian

Use the rank-38 first-entry native-coclique configuration of the [previous cap census](https://github.com/mxym/math/commit/1548be7517734d944401268e6087f947ef2c5dea): the genuine 018s balance on the native Hoffman 22-coclique C, the signed spectrum is 0,±1,±2,±3,±4,±7, and there are no genuine 016,020,024,026 or 226. Fix distinct p,q in C and I={p,q}. Orient the participating sources positive on I, so their pair products are 2,3,4,7. Call the two common neighbors of p,q a and b. Each source is negative at one or both. Write d_x=(3I−A)e_x, D=d_p+d_q, and C also for its indicator.

**Result.** Every eleven distinct mixed participants at I have **at least two** unordered pairs at product 7. These give two distinct actual unoriented 022 difference axes at this key, though the two pairs may share a source. This closes the entire one-seven population, including the former (4,4,3) survivors, not the whole J=1 face. The proof below needs no large search.

**Three negative contacts.** Let three participants use a as negative. Suppose all three also have a common negative site r which either belongs to C outside I or is exterior and sees exactly one of p,q. Since the negative shores are independent, r is nonadjacent to a and cannot equal it. Put
~~~
E=D−d_r−C,             Y=E−(f1+f2+f3).
~~~
D²=50, C²=22, d_r²=23, D·C=6. For the C case (D·d_r,d_r·C)=(4,3), for the exclusive wing (−3,−4); therefore E²=81 in both. E·f_i=14+7=21 by the pin signs and C balance. D and C have charges two and minus two; Y has charge three. Its value at a is −2+3=+1. Thus Y²≥35 (signed mass −33, a positive adds at least two). If the three products are all at most 4, Y²≤81+3·18+6·4−6·21=33, contradiction. In fact their sum is at least 13. This statement uses neither their t labels nor an assumption that Y is unit.

**Saturating the omitted cap.** Consider four no-seven sources using a alone. Their negatives in the neighborhood of b must lie among the two edge mates of b at p,q and the two additional C neighbors of b; their exterior negatives all see I. Each source uses at least two of these four sites because b is zero and p,q are both positive there. A slot is C outside I or on an exclusive wing. The preceding triple bound says no slot is used more than twice. Therefore each of the four slots is used exactly twice. This also shows b has no further positive neighbor of any of the four sources. The same argument interchanges the caps.

Now assume precisely one seven on eleven. The complete cap census quoted above gives four a-only, four b-only and three double-cap sources, with the seven internal to the double-cap triple. Thus both single-cap quartets are seven-free. At each of the two extra C neighbors of b the a-only quartet contributes sum −2. All seven remaining sources vanish there: they cannot have a negative adjacent to their negative b, their only possible extra C-positive (type 3) cannot see an occupied cap through p,q. Equivalently, a type-three source has exactly two positive C neighbors at each exterior negative station, already p,q here. Hence S, the eleven-source sum, equals −2 on all four extra C neighbors of the two caps. The two pairs are disjoint by μ=2.

Finally use the [eleven-source translate](https://github.com/mxym/math/commit/52f17574883d306c7e174c577669c8db7e68d6a6),
~~~
T=S−4D+3C−2·1,    q(T)=4,    T(C)=−2,
T²=40+6e7−2e3−4e2 ≤46.
~~~
At all four named C sites D is zero and T=−1. Since T(C)=−2, T has total positive mass at least two in C. But an integer field of signed mass −44 has squared norm at least 44 plus twice its total positive mass. This requires T²≥48, impossible. Zero sevens had previously been excluded; the two-or-more theorem follows. Different pair marks on the same key give different 022 axes by the matching inverse of the eleven-source paper.

**Global corollary, counting marks, not disjoint sources.** Let m be the number of participants at one key and e the number of its product-seven marks. Independence number is at most ten. If an independent ten exists, each source outside it has at least two neighbors among the ten, whence e≥2(m−10). Otherwise the complement is 10-clique-free, so Turán gives e≥β(m,9), the sum of binomial coefficients after balancing m in nine bins. Uniformly
~~~
8e ≥ 9(m−10).
~~~
Indeed the bin bound is immediate for m≤10, the finitely many m=11..17 satisfy it, equality occurs at 18, and from 18 on each added object increases β by at least two. On summing the established total m≥2364+2n0+2n3 over the 231 keys, the number E7 of true marked pairs counted with their key satisfies
~~~
8 E7 ≥ 486+18n0+18n3.
~~~
Thus there are at least 61 marks and at least seven different genuine 022 axes carrying them (at most ten marks per axis). This is a different count from the earlier lower bound of seven line-disjoint pairs; the two lower bounds are not added.

Run `python3 -IB verify.py` for the signed norm calculations, slot saturation and integer estimates. The cap census and matching inverse are cited upstream rather than re-enumerated here.
