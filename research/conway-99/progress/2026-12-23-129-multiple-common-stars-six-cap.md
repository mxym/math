# Multiple isolated signed-star roots of an actual unordered pair of 129s

Zhang, Yongxian

Let f,g be two distinct, oriented, signed-unit charge-one norm-29 fields of an SRG(99,14,1,2). Each has nine positive and twenty negative sites and obeys (A+4I)f=−2·1. A common star root is a common isolated positive vertex at which their values on all fourteen neighbors agree. The roots in any subset D of the common roots are independent. Then **there are at most six such roots**, in all ranks. If there are five, the difference is a genuine neutral line of norm at most 20. If there are six, its norm is at most 18, hence in the last seven-type branch it is a 014 or 016. Consequently the [rooted demand] of at least 293572 on that branch implies at least 48929 *distinct unordered pairs of physical fields*. This does not claim that any specified neutral norm has positive count.

### Single-field mass and small differences

Write k=|D|, L for the set of negative neighbors of D, Y for its zero neighbors, B for the rest outside D,L,Y. Thus f=g=−1 on L, f=g=0 on Y, and all private sites lie in B. Write t=|L|. For d(x)=|N(x)∩D|, sum_L d=6k, sum_Y d=8k. Counting pairs in the independent D gives sum_{L∪Y} C(d,2)=k(k−1). For t occupied sites with sum s the smallest possible pair cost is attained by balanced integer degrees. At k=5, t<=13 would cost at least 4·C(3,2)+9·C(2,2)=21>20; at k=6, t<=13 costs at least 10·C(3,2)+3·C(2,2)=33>30; at k=7, t<=13 costs at least 3·C(4,2)+10·C(3,2)=48>42. Thus t>=14 for k=5,6,7.

Let a,b denote the number of private positives and private negatives **per field** (these counts agree between the fields). Let c count the sites bearing opposite nonzero signs in the two fields (both directions counted). Then a<=9−k, b<=20−t and c<=2a. For h=f−g we have T=||h||²=2(a+b+c). There are exactly c doubles, the rest being small unit entries and zeros.

We record elementary norm floors. An integral charge-q field has signed sum −11q, hence norm at least 11|q|. Any nonzero neutral integral field has norm at least 14: if it has a double, shifting its station to reduce that entry gives a charge-one field of norm at most T+23−28=T−5, so T>=16. Otherwise its two equal shores have at least four opposite neighbors at each signed site; if each shore had m<=6, the total positive-pair codegree is at most m(m−1), while the m negative sites alone consume at least 6m. This is impossible for m<=6.

In fact charge one has norm >=21. If T<=19 a negative double would require at least six positive neighbor units by the eigenrow, but the defect T−11<=8 allows total positive mass at most four; a value at most −3 is even worse. A positive double would shift to neutral cost at most 19+23−32=10, impossible (and the original would not be the norm-23 literal station). Thus the field is unit, with m<=4 positives and 11+m negatives. Its positive graph contains neither a triangle nor an induced three-point path: reflecting on those three positives would give charge minus two, norm at most 19+81−14·2−54=18<22. Hence e_P<=m/2. Signed row counts give 6m+2e_P=2(11+m)+2e_N, requiring 4m+2e_P>=22, whereas m<=4 gives <=20. The negative charge case follows by sign.

For k>=5 choose a five-subset; T<=20+2c and c<=8. If c>=5 at least three doubles have one sign. After orienting them positive, subtraction of their three stations gives charge minus three and square T−3−14e<=33, where e is their internal edge count. If e>0 its square is below 33; if e=0 it has a −1 at each of the three sites, impossible for a negative-charge field of minimum norm 33 (all entries there are 0,+1). For c=3,4, subtracting two same-sign double stations has square T−6−14e<=22: again adjacency is impossible by the charge floor, and in the nonadjacent equality the two −1 sites contradict the minimum-charge sign. For c=1,2 a single subtraction gives charge-one absolute norm <=24−5=19, impossible. Consequently h is signed-unit and for k=5,6,7 its square is at most 20,18,16 respectively. It suffices now to prohibit seven common roots.

### Excluding the saturated 7-root pattern

Take exactly k=7. Since the neutral floor is 14, a+b>=7. Here a<=2 and b<=20−t; thus t<=15 and only t=14 or 15 is possible.

Put r(x)=d(x)−3 on L, r(x)=d(x)−1 on Y and zero elsewhere. Then
\[
 A1_D=1-1_D+2\,1_L-1_B+r,
 \qquad A(1_B-2\,1_L)=-12\,1_D+Ar
\]
by A²=12I−A+2J, A1=14·1 and |D|=7. In particular d_B(x)−2d_L(x)=(Ar)(x) off D. Every private negative belongs to the signed support of h, hence has at least four opposite h-neighbors in B.

*If t=14:* the 42 incidences on 14 negative sites need exactly 14·C(3,2)=42 pairs. Hence all L have d=3 and all Y have d=1; r=0. Every private negative therefore sees at least two L. Each x∈L has three D-neighbors, is negative in both fields and obeys
\[
 \sum_{v\in B\cap N(x)}(f(v)+g(v))=4-2\cdot3+2d_L(x)=d_B(x)-2 .
\]
There is at most one common positive outside D, since b<=6, a+b>=7 requires a>=1. Every private negative neighbor contributes two deficit units in d_B minus that sum, each common positive neighbor saves one, and no other neighbor saves any. Thus each L sees at most floor((2+1)/2)=1 private negative. But a<=2 gives b>=5, so at least 2·(2b)>=20 incidences are needed and at most fourteen supplied.

*If t=15:* equality a=2,b=5 is forced. Every nonzero site outside D,L is private, h is a true 014, and all L and Y are h-zero. For completeness the height hgt of an h-zero, its number of neighbors in either signed shore, is <=1: the seven opposite signed sites alone consume at least 7·C(4,2)=42 common-neighbor pairs of one shore; the entire seven-point shore budget is <=42. Let Z be the ten private negative sites. At x∈L with d=d(x), field-row addition gives sum_{B∩N(x)}(f+g)=4−2d+2d_L(x). Hence
\[
 2d_Z(x)\le (Ar)(x)+2d-4.
\]
Summing over L gives 2e(L,Z)<=sum_L Ar+24. Each x∈Z has at least four neighbors in B, so 2d_L(x)>=(4−(Ar)(x)). Combining,
\[
 \sum_{x\in L\cup Z}(Ar)(x)\ge40-24=16.
\]

Compute the same expression by symmetry. For x∈L or Y its private positive-plus-negative neighbor count is 2 hgt(x), since h is unit there, no private sites collide and all off-D positives outside are private. The two field rows give exactly d_{L∪Z}(x)=d−2+hgt(x) on L and d+2+hgt(x) on Y. Set Q=sum_Y(d−1)=56−|Y| and P=sum_L(d−3)_+. To verify Q+P<=3, put b_x=d(x)−3 on L. Then sum_L b_x=−3, sum_L b_x²>=sum_L|b_x|=3+2P. Consequently sum_L C(d,2)=(75+sum_L b_x²)/2 >=39+P, whereas sum_Y C(d,2)>=Q. Their sum is exactly 42. Since hgt is 0 or 1, we get sum r·hgt<=P+Q<=3. Expanding the remaining terms, using sum_{L∪Y}d(d−1)=84, sum_L d=42, sum_Y d=56,
\[
 \begin{aligned}
 \sum_{x\in L\cup Z}(Ar)(x)
 &=\sum_L(d-3)(d-2)+\sum_Y(d-1)(d+2)+\sum r\,\mathrm{hgt}\\
 &=6+2Q+\sum r\,\mathrm{hgt}\le15.
 \end{aligned}
\]
This contradicts the lower bound 16. Both cases at seven roots are impossible. Any larger set would contain a forbidden seven-subset, so six is a global maximum bound, not an existence assertion.

For the last seven-type face let W be the number of unordered pairs weighted by the number of their common roots, and A_4,A_5,A_6 unrooted counts having 1–4, 5, or 6 common roots. Thus W<=4A_4+5A_5+6A_6. Here the latter two lie respectively on actual unit differences of norms <=20 and <=18, not just an ordinary root-angle assumption. Final-seven absence removes neutral 018. Substituting W>=293572 gives both the stated unrooted lower and a way to use genuine short-difference prices, should they become available.