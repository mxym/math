# A 121 at a shared 016 square: the main-edge carrier and a disjoint empty-gate account

Zhang, Yongxian

On the fourth rank-38 face with no true 230 (with or without true 228), let a real 121 receipt Y use a physical square Q with positive diagonal p,x and negative diagonal m,n. Choose p as the endpoint of the only positive edge and y as its other endpoint; x is an isolated positive. Orient every 016 field f on Q to agree with Y, and set t(f)=Y·f. Absolute mixed angles are at most seven. Distinct sources meet only at the four Q sites, have ordinary product four and have disjoint private wings. The arguments below use this real geometry, not a choice of orientation in a mod-seven relaxation.

**High mixed angles.** At most one source contains y (the carrier). On the no-228 exact-eight face, apart from this possible carrier, at most one source can have t=2 and **all others have t≥5**. On the other no-230 face, among the noncarriers at most one has t=2 and at most one t=3; no t=4 is possible, and if 2 and 3 occur together a real 228 is spent. On either face all t≥0, sums on arbitrary subsets of 2,3,4,5 sources are at least 2,7,14,22; for five sources the sum is also at most 34. These are necessary mixed-stock conditions. Neither face, let alone rank 38, is eliminated here.

**A global bank.** Count all actual (Y,Q,chosen source set) receipts, over both possible orientations of Q and all true 121s at Q. Let a0,a1 count singletons with t respectively 0,1, and b2,b3 count unordered pairs whose angle sum is 2,3. For charge-one signed-unit fields of norm k=23,25 let H0(k),H2(k) count marked unordered nonadjacent positive pairs with respectively zero or two negative common neighbors. Then

    a0+b2 ≤ H0(23),       a1+b3 ≤ H0(25),
    H2(25) ≥ 9 U125+4 E125+h125+a1+b3.

U125 is the true 125 population, E125 the sum of its positive-edge counts, and h125 the sum of centered negative two-edge paths. The two input sizes have **disjoint** marked outputs; no factor of five, ten or two is charged. The original 125 square demand gains one for each distinct receipt counted by a1+b3, not merely one for each distinct unmarked 125 it generates.

## The carrier and short shifts

Put K=3I−A, d_z=Ke_z and R=e_p+e_x−e_m−e_n. The physical 121 facts used here are: positive edge and three isolates, independent negative shore, exactly two positive neighbors at every negative, and a nonadjacent positive pair has at least one negative common neighbor. See [real square and mixed angle](../2026-12-26-016-121-two-squares/). In particular all neighbors of m and n other than p,x have Y value zero. The partner y neighbors only p among the four roots (x is a positive isolate, and each of m,n is saturated by p,x). In each 016 deck the two private negative neighbors of p are singly attached seats; squares on the same Q have disjoint individual seat sets by [the no-230 square pencil](../2026-12-26-rank38-230-five-pencil/). The value at y of a selected-source sum is therefore −1 if its selection contains the carrier and zero otherwise.

For k distinct selected sources F=sum f_i, T=sum t_i, let V=d_p+d_x−Y−F. Its charge is one and its squared norm is

    35+4k²−16k+2T.

At p,x its value is 2−k, at m,n it is k−1. At y it is −2 plus one if the carrier is selected. For k=1 or 2 it has two nonadjacent positive singles with BOTH common neighbors zero; at k=1 the positive diagonal is p,x and at k=2 it is m,n. This excludes norm 21, and lower norms do not occur. Thus t≥0 and every paired T≥2. If the norm is 23 or 25, V must be genuine: aside from d_z at norm 23, the nongenuine possibilities are d_z+J or d_z+f with z negative in the signed Fano J or 016 f, respectively. Its positive singles all lie on the old positive shore and miss z. Every pair on that shore has at least one old negative common neighbor; if the latter equals z the new value there is +2, otherwise it remains negative. Its common neighbors cannot therefore both be zero. The same classifications show that genuine or nongenuine fields at these two norms do not admit a negative double. Hence all four kinds of bank receipt must include the carrier.

If the selected source(s) do not contain y, put V'=V+d_y, of charge two; since V_y=−2, its norm squared is V²−1. For k=1 this is 22+2t and V' has positive singles x,y. Noncarriers have t≥2 from the previous step. At t=3 and 4 the field is necessarily a genuine 228 or 230, respectively. For k=2 the squared norm is 18+2T and V' is +1 at all three of m,n,y. Since its coordinate sum is −22, its norm is at least 28 (three positive singles consume six excess units). Thus T≥5; T=5 and T=6 give genuine 228 and 230 respectively. For the fact that all charge-two fields of norms 28 and 30 are genuine, subtract a station at a positive double to go below the charge-one minimum, or add one at a negative double to go below the charge-three minimum, except at norm 30 equality would leave a forbidden +1. The missing shells give the asserted exact-eight and nine-type high-angle restrictions.

## Three, four or five

Instead take Y'=Y+F−KR. With S=F·F=4k²+12k, KR·F=28k, KR²=140 and KR·Y=28, its norm is 105+4k²−44k+2T. For k=3 this is 9+2T, giving T≥6 initially. At equality Y' is another genuine 121 with **opposite** signed Q: its p,x entries are −1 and its m,n entries +1. But at any neighbor of m not p,x, the original Y is zero. A triangle cap has F−KR=0, and at a singly attached wing of m the value of F−KR is 0 for a chosen source and −1 otherwise. Thus m has no positive neighbor in Y'; the same holds at n. Its two positive square roots would both be positive isolates, impossible: the only positive pairs with two negative common neighbors on a genuine 121 are main/isolated pairs (distinct isolates have exactly one). Hence T≥7. For k=4 the norm is −7+2T, giving T≥14. If the subset misses the carrier and T=14, Y'_y=2 contradicts norm 21, so T≥15 in this case.

For k=5, W=F−KR is a genuine 020, supported on the twenty private dark sites, anticomplete to Q. The accompanying [blind-square theorem](README.md) shows that W has independent shores even if 228 is present, and that every exterior height is at most three. The angle sum is 28+Y·W.

The sites of Y outside Q and its neighborhood are completely known. There are two remaining positive isolates z1,z2. Of the sixteen negative sites, two are the square gates and nine are singly attached to p or x (p has seven negative neighbors, x has six, and the two gates count at both). All four edge caps are Y-zero. The five dark negatives are the two common negative neighbors of y,z1, the two of y,z2, and the single common negative of z1,z2. They are distinct, as every negative has exactly two positive neighbors. The other positive off Q is y itself, a wing attached to p. Thus |Y·W|≤7. Equality in either sign would put all five dark negatives on the same W shore, hence y would neighbor all four of the dark negatives paired with y. This would give an exterior height of at least four, impossible by the blind-square theorem.

Consequently **22≤T≤34**. Either endpoint requires six agreements of a fixed sign and one missing station among seven, with no contacts of the other sign. The missing one must be one of the four y-leaves, and y must have height three. In particular the weaker bounds that allowed T=19,20 did not give realized 123/125 receipts; these values are impossible even before using any field stocks.

## Inverse and marked stock

Fix an output V and its marked positive pair. Its two common neighbors determine the entire square. For a fixed input size k=1 or k=2 we know which diagonal was negative in Y. At every singly attached wing of either negative root the original Y vanishes, and d_p+d_x vanishes. The positive-source wing is consequently −1 in V precisely when that source was selected. Each 016 on Q has two such wings per negative root, disjoint across all sources. This recovers the whole selected set, and then the defining equation gives Y uniquely.

The k=1 and k=2 inverse pools are disjoint even when their marked positive pair is equal. Otherwise let Y1 be the singleton input with the output's positive diagonal as its own positive pair, let Y2 be the paired input on the opposite signed square, and normalize three counted 016s to Y1. Subtracting their defining equations gives

    Y2−Y1 = f_1+f_2+f_3−KR.

The two sources of the paired input are distinct. If the singleton repeats one of them, the right hand side has squared norm 68, using the common ordinary product four and KR products as above. Two true 121s have at most ten opposite-sign contacts (five positives each), so their squared distance is at most 62. If all three are different, the same negative-root neighborhood argument as in the three-source proof makes both positive square endpoints in Y2 isolated, a contradiction. This proves the first two marked inequalities.

For an individual genuine 125 with a positive edges and h centered negative paths, those positive edges form a matching with negative caps, and the negative graph has 3+a edges; see [the exact nonunit debit](../2026-12-27-125-exact-nonunit-triple/). Each negative has 2+d_minus positive neighbors. Among nonadjacent positive pairs let l_j count j negative common neighbors; no such pair has a positive common neighbor. Counting gives l0+l1+l2=21−a and l1+2l2=30+3a+h. Thus l2−l0=9+4a+h and 2l0+l1=12−5a−h. Sum and use the empty-gate injection. These are actual oriented positive-charge field counts; summing opposite signed keys does not count a marked output twice.
