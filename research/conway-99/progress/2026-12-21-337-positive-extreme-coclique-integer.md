# Integer moment sharpening of the positive-angle coclique price

Zhang, Yongxian

Use the hypotheses and notation of the [three-vector bound](2026-12-21-337-positive-extreme-coclique-cap.md): both common neighbors of the 337 roots are negative, all counted 22-cocliques are eligible in one H, and l=e(E) on the eight exclusive near zeros. There is no assumption on negative triangles. The upper bounds on m for l=0,1,2,3,4,5 and l≥6 improve to **5,5,4,3,2,2,0**, respectively. In particular the exact eligible 444–337 incidence of the preceding note is at most 5B337(H), or the sum of these bounds over the actual 337s.

If m≥s take just s of these cocliques. They contain the two roots and otherwise twenty of the 54 far zeros F; their pairwise intersections on F have size six by the preceding eight-intersection proof. For x∈F let t_x count its occurrences. Throughout put d_x=|N(x)∩E|. We have
\[
  \sum_F t=20s,\quad \sum_Ft^2=6s^2+14s,\quad \sum_Fdt=24s,\quad \sum_Fd=48-2l,\quad \sum_{\rm all}d^2=224-2l .
\]
Indeed each E-site has one root, seven negative and six zero neighbors; at every E-site each chosen coclique has four neighbors, exactly one of which is the root. The last equation is 1_E^TA²1_E.

**Unconditional cap five.** Take s=6. The two roots have d=4, accounting for 32 squared contacts. The negatives have Σd=56 and contribute at least 3·56−2·35=98 by (d−1)(d−2)≥0. At F use (d−t+1)(d−t+2)≥0: their contribution is at least −2·54−3(48−2l)+3·120−300+2·144=96+6l. So the total is at least 226+6l, greater than 224−2l.

**Dependence on l.** Write C, X, N for the two common negatives, sixteen exclusive near negatives and seventeen far negatives. If Σ_C d=a then Σ_X d=24−2l−2a and Σ_N d=32+2l+a. Indeed with η=A1_P the all-site sum Σηd=1_P^TA²1_E=24, and Σ over negatives of d equals 56. On C, X, E, N respectively use the bounds
\[
           d^2\ge d,\quad 3d-2,\quad d,\quad 5d-6 .
\]
These are integer-rounding inequalities. Together with the roots, the non-F contribution is at least 130+6l, independently of a. Three further elementary choices suffice.

* For s=5, on F use (d−t+1)(d−2t+4)≥0. This follows by t=0,1,2,3,4,5, using 0≤d≤4 (a far vertex sees at most two E neighbors per root). The all-site sum of squares is at least 194+16l, so l≤1.
* For s=4 or 3, on F use (d−t)(d−t+1)≥0. The all-site sum of squares is at least 82+8l+54s−6s²; hence l≤2 when s=4 and l≤3 when s=3.
* For s=1 use d²≥−3d,d,3d−2,5d−6 on C,X,E,N respectively. With the roots this contributes ≥98+14l. On F use d²≥d−2t+2dt, which for t=0,1 is just d²≥d or d²≥3d−2. Thus the total is at least 154+12l, forcing l≤5.

These are necessary bounds. In particular none of them forces any 337 to have such a coclique or requires a five-type support to occur.

**Removing the common-negative assumption for the uniform cap.** The [raw 135 double-profile theorem](2026-12-20-conway-135-double-profile/README.md) shows the two root common neighbors include at most one b-zero. The preceding positive-angle flag bijection and eight-intersection proof do not require any assumption on them. Consider the remaining case, one common zero and one common negative c. The zero neighbors of the roots now form a set E of size seven (each root still sees four). There are 55 far zeros F. If six compatible cocliques exist, choose six. As before Σ_F t=120 and Σ_F t²=300. The seven E-sites have eight incidences with the roots and therefore 6·7+8=50 with negatives. They send 14·7−8−50−2l=40−2l to F, where l=e(E). Each E-site has four neighbors in each coclique; the roots account for eight of the 28 such incidences. Thus Σ_F dt=6(28−8)=120. The total Σd²=12·7+2·7²−2l=182−2l. The roots contribute 32. The negatives contribute at least 3·50−2·35=80. On F, (d−t+1)(d−t+2)≥0 gives at least −110−3(40−2l)+360−300+240=70+6l. Hence l=0 and all inequalities are equalities. In particular every negative has d=1 or 2 and exactly twenty have d=1.

At either positive root p one has (Ad)(p)=(A²1_E)(p)=14−d(p)=10. All four zero neighbors belong to the independent E and have d=0. Its ten negative neighbors must therefore all have d=1. The union of the two such tens has size nineteen, so at most one far negative has d=1. In particular d(c)=1, giving (Ad)(c)=14−1=13. The two roots already contribute 8 of this, leaving a budget of 5. The four negative neighbors of c include at least three far negatives: the sole E-neighbor of c is not the common zero (the two common points cannot be adjacent, since they already share both roots). It is consequently the unique cap on one of the edges from c to the roots. Only the other cap can be a near negative neighbor of c. Of the at least three far negatives at least two have d=2. The four negatives thus already contribute at least 6, impossible. This contradiction proves the uniform bound of five **unconditionally** in every common extension for every true 337. The sharper l-dependent table above remains asserted only when both common neighbors are negative. In particular the total angular price Σ_I K_(444,I)(2)≤5 B337(H) is unconditional.
