# A positive eight-set has at most two unit 127 markings

Zhang, Yongxian

In every hypothetical SRG(99,14,1,2), a fixed positive eight-set supports at most two genuine signed-unit charge-one norm-27 fields. If it supports two, the positive set is independent, and their negative exchange is exactly **8 or 12**. This has no rank or missing-shell assumption. In particular if 016 is absent, all collisions between fields on the same full positive set are in the exchange-12 geometry.

Write $P$ for the common eight positives and $N,N'$ for the two nineteen-site negative shores. Put $C=N\cap N'$, $X=N\setminus N'$, $Y=N'\setminus N$, and $r=|X|=|Y|$. The previous [same-positive distance theorem](../unpublished-neighbor-sieve/shared-norm-18/u127-same-positive-matching.md) forbids $r\le7$ and $r=9,10,11$, and proves that the union of the distance-8 and distance-12 graphs is a matching. It also gives independence of $P$ at $r=12$ and describes the lift from the norm-16 difference at $r=8$; its [eight exterior height-two sites](2026-12-20-independent-height-two/README.md) are independent. We exclude all remaining exchanges $r\ge13$.

## Union cost

Let $e_P$ be the internal edge count of $P$. Each negative shore has $k=e_P+5$ edges by the charge-one row. For $v$ in the union of the negatives write $\gamma_v=|N(v)\cap P|$. Its internal negative degree in either field in which it is negative is $\delta_v=\gamma_v-2\ge0$. The positive-pair quota and $\binom{2+\delta}{2}\ge1+2\delta$ give
$$56-e_P\ge\sum_{v\in N\cup N'}\binom{\gamma_v}{2}\ge19+r+4k.$$
For the last step each site belongs to at most two negative shores, whose total degree sums are $4k$. Thus $r\le17-5e_P$. If $e_P\ge2$ there is no collision, and if $e_P=1$ then only $r=8,12$ would be possible, both requiring $P$ independent. Hence it remains to handle independent $P$.

Here $k=5$, so the previously proved negative girth at least six makes both negative shores forests. Set $c=e(C)$, $t=e(X)=e(Y)$, and $E=e(C,X)=e(C,Y)=5-c-t$ (the two moving shores have equal internal edge counts by neutrality of their difference). The negative degree counted once over the union has sum $20-(2c+E)=15-c+t$. Keeping the second-order term of the quota yields
$$56\ge49+r-2c+2t+\sum_{v\in N\cup N'}\binom{\delta_v}{2}.$$
If $C$ is empty this already fails. Otherwise $c\le18-r$, so it forces $r\le14$. At $r=14$ it forces $c=4,t=0,E=1$, leaving only one slot over the baseline $49+14-8=55$. But the five sites of $C$ have total $2c+E=9$ negative degrees, incurring at least four extra slots from $\binom\delta2\ge\delta-1$. Contradiction.

## The exchange-thirteen endpoint

Now $C$ has six sites and the quota gives $c\ge3+t$. If $c=3$, it forces $t=0,E=2$; the baseline is 56 and the $C$ sites require at least two additional slots from their total negative degree eight. If $c=4$, the baseline is $54+2t$ and the total degree on $C$ is $9-t$, adding at least $3-t$ slots, again impossible. Hence $c=5,t=0,E=0$. The baseline is 52 and the total degree of $C$ is ten. Equality in $\binom\delta2\ge\delta-1$ forces degrees one or two on $C$, so its forest on six sites and five edges is a single path $P_6$. The moving negative sites are isolated in their respective negative shores.

The positive-pair quota is now fully spent: the 26 moving sites each see two positives, and the $P_6$ sites have positive degrees $3,3,4,4,4,4$, giving another 30 pair witnesses, or 56 in total. Fix $p\in P$ and let $\eta$ be the common number of its neighbors in $X$ and $Y$. Its negative degree in either field is six, so it has $6-\eta$ neighbors in $C$. If $L$ of those are path endpoints, equality of all positive-pair slots through $p$ gives
$$14=2\eta+3(6-\eta)-L,$$
since each moving witness contributes one other positive, each internal path witness contributes three, and each endpoint two. It follows that $p$ sees exactly $(6-\eta)-L=2$ of the four internal sites of the $P_6$. Across those four internal sites (a $P_4$), there are only seven common-neighbor slots available in $P$: three from adjacent pairs, two from distance-two pairs after their already used internal common neighbor, and two from the distance-three pair. The eight vertices of $P$ require eight slots. Contradiction.

This leaves precisely the two types allowed by the previous matching theorem, without claiming either type is realized. It follows that if $L_{24}$ is the oriented population of norm-24 fields satisfying that theorem's exact height-and-lift criterion, then
$$N_{127}-\#\{P:\text{$P$ occurs positively in some 127}\}=(N_{016}+L_{24})/2.$$
Here both ordered-difference bijections are the ones in the previous theorem; each repeated positive eight-set contributes one excess marking and two ordered differences.
