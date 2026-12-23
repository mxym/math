# Five is the all-rank common-star cap for a pair of true 129 fields

Zhang, Yongxian

In the same setting as the multiple-root calculations, suppose two distinct genuine 129 fields f,g agree on the closed stars of k common isolated positive roots. Then k<=5 at **all ranks and without any missing field type**. With five roots the difference h=f−g is a true neutral field of norm 16, 18 or 20, not 14. Thus the remaining seven-type chart's 293572 rooted pairs include at least ceil(293572/5)=**58715 distinct unordered physical pairs**. No lower bound for a particular norm follows solely from this.

Use the elementary mass argument in the companion proof, reproduced in brief. Each field has 9 positives and 20 negatives. Write a,b for its number of private positives, negatives, c for total positions of opposite signs, D for the chosen k roots, L for their negative neighbors; d(x)=|N(x)∩D|. The roots are independent; sum_L d=6k and sum_{x} C(d(x),2)=k(k−1). For k=5 or 6 the balanced minimal pair costs of putting respectively 30 or 36 incidences on 13 sites are 21 or 33, exceeding 20 or 30. Therefore |L|>=14. For k>=5 taking five roots gives a<=4, b<=6, ||h||²=2(a+b+c)<=20+2c and c<=8. If c>=5 at least three doubles have the same sign; orient them positive. Subtract their three stations. The resulting charge −3 norm is ||h||²−3−14 e<=33; in the only possible equality the three sites are independent and each resulting entry is −1, contradicting charge−3 at norm33. If c=3 or 4, subtract two same-sign doubles: the resulting charge−2 norm is ||h||²−6−14e<=22, with the same contrary sign at both sites in the only possible equality. If c=1 or 2, subtract one double to get absolute charge one of norm<=19, again impossible. The companion note gives the short proofs of the absolute charge-one floor 21 and neutral floor 14. Hence c=0 and h is signed unit; write ||h||²=2m so a+b=m. At k=6, a<=3,b<=6, so only m=7,8,9 can occur. Larger root sets contain a six-subset.

**A blind-set identity.** Let S be the signed support of h, with two m-site shores. They have equal internal edge counts e since the signed row gives four more opposite neighbors than same-sign ones at any signed site. At an h-zero x let u(x) count its positive neighbors, also its negative neighbors. Let B be the set of all blind h-zeros (u=0), and Q the integer vector with value max(u−1,0) on zeros and zero elsewhere. In particular D⊆B. With K the sum of binomial(same-shore degree,2) over the signed sites, positive pair and incidence counts give
\[
 \sum_{h(x)=0}\binom{u(x)}2=m(m-7)-9e-K,\qquad
 \sum_{h(x)=0}u(x)=10m-4e.
\]
Indeed the first starts at m(m−1)−e common neighbors of unordered positive pairs and subtracts the witnesses on both signed shores: the negatives alone have degrees 4+d and contribute 6m+8e plus their own degree-pair sum. In the second, 2e positive-positive and 4m+2e positive-negative incidences are subtracted from 14m. Thus
\[
 |B|=99-2m-(10m-4e)+\sum Q \ \le\ 99-19m+m^2-5e-K.
\]
When e=0 the signed support vertices see four other signed vertices. At a zero they see 2u(x). It follows entry by entry that
\[
 1_B-Q=1+1_S-\tfrac12A1_S .
\]
Taking the inner product with f, using (A+4I)f=−2·1 and ∑f=−11, gives
\[
 \sum_B f-\langle Q,f\rangle=-11+2m+3(a-b)=6a-11-m.\tag{*}
\]
Here compatibility without opposite collisions is essential: the values of f on S have a positives and b negatives. All nonzero f-values outside S are common to f and g.

**m=7** (already forbidden for k=5). The pair-count formula forces e=K=0, all u<=1 and Q=0. The 15 blind sites form an independent set: each neighbor of a blind vertex is an h-zero and the sum of its neighbor heights is 2m by the SRG common-neighbor identity, so all fourteen neighbors have height one. Put C for the number of common positives in B. Equation (*) and C<=9−a give 6a−18<=9−a, hence a<=3. There are C−6a+18 common negatives in B. There are 20−b=13+a common negatives in all. Since every root in D is blind, its six negative neighbors lie outside B. Therefore
\[
 14\le |L|\le (13+a)-(C-6a+18)=7a-5-C\le21-5-5=11,
\]
a contradiction.

**m=8, k=6.** The pair-count formula forces e=0, |B|<=11, and each Q weight <=3 (even a height five would cost ten pairs against a budget eight). At least six blind f sites are positive and all others are >=−1; hence ∑_B f>=12−11=1. The only f-positives on h-zeros outside D are among at most 3−a further common positives. Thus <Q,f><=3(3−a). Equation (*) implies 6a−19 >=1−3(3−a), requiring 3a>=11, impossible for a<=3.

**m=9, k=6.** The blind bound gives |B|<=9−5e, so six blind roots imply e=0. Each Q weight <=5 (height seven alone costs 21 against the budget 18). Now ∑_B f>=12−9=3 and <Q,f><=5(3−a). By (*) one would have 6a−20>=3−5(3−a), so a>=8, impossible. This closes every six-root case.

Hence at k=5 the only candidate ordinary differences are 016,018,020. In the terminal seven-type branch 018 is absent, giving 016 or 020. In particular every pair not carried by these two genuine unit difference stocks contributes at most four to the rooted lower bound.