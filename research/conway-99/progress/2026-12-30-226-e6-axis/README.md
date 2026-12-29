# At 30/6 the independent-edge bank cannot use a second pair at the same axis

Zhang, Yongxian

Use precisely the retained, marked Q0 comparisons of [the original edged-axis bank](https://github.com/mxym/math/commit/b00e526e6bd37de74c0d9fd0652c13de824f8b6b). Let f=b-c be a genuine neutral unit with s points on either shore A,B and e edges on each; the four positive roots of the two 226 mothers form an independent set. Let R be the 26-s common negatives; zw is the shared marked edge and R'=R minus {z,w}. The pole heights are one; their common negative degree is one. Write j=e(R')=e(R)-1. From the Q0 identities, the sum of k over R' is 13-e-j, k being the number of neighbors on either f-shore. At the four positive marks the sum of their own degrees is e-1-j.

We use an un-oriented axis but choose its sign once for the proof, so a new decomposition means a different unordered mother pair, not a sign choice. The short 28/5 height transfer works without change at general s: put
~~~
Z = b + 2*1 + D_B + 3f,       charge(Z)=s-16,
||Z||²=2s²-47s+362-14e,     b·Z=c·Z=-4.
~~~
Here d_v=(3I-Adj)1_v, D_B is the sum of the d_v in B, D_f=7f, 1·D_B=-11s, D_B²=2s²+21s-14e; hence the formula follows directly. At a marked point Z=2-d (own degree d), at any other support point Z=1-d, and outside f we have Z=2-k-1_R. All occurrences of the same axis have the same exterior heights and intrinsic shore graphs. Let W be the sum of C(d,2) over **both** internal shore graphs.

## The complete s=15,e=6 layer on L+226

At s=15 the integer minimum for a charge-one field is 21, so e<=6; at e=6, X=-Z has charge one and norm 23. X need not be unit. Nevertheless it has no entry at most -2: X+d_v would have charge two and norm <=23+23+2(-14+2)=22. Equality at -2 gives value +1 at v although a charge-two field of norm 22 is entirely nonpositive, and a more negative value makes its norm strictly less than 22. Thus all blind sites D lie in every R, and all four marks have own degree at least one. This argument includes raw 123 station vectors and Fano corrections. It does not set true 123 to zero. Since the degree total at the marks is 5-j, we have j=0 or 1. If j=0 then W>=1. Put d=|D|, and let n_k count all exterior sites of height k. Because R' has nine sites and total height 7-j,
~~~
d = 2+j + sum_{x in R', k(x)>=2} (k(x)-1).
~~~
The blind sites have no neighbors in R: they see neither positive in either mother yet are negative in both.

For fixed oriented f, a pair of different mother pairs has transverse signed-unit half-distance
~~~
r = 15 - d - (# further common R sites)
         - |P_i intersect P_j| - |Q_i intersect Q_j|.
~~~
The Q0-bank argument gives r>=9 on L+226 (no 016; a disjoint positive pair has the compulsory exterior zero cap which cannot be transverse Fano-negative, and a common-positive Fano would force 230). Already d>=2 gives r<=13. A realized r in that range can only be 9,10,11 and has independent shores on L (no 024/026/228/230). Hence every R_j hits the marked edge E_i: otherwise both adjacent ends belong to the same transverse shore. At a hit x, P_j,Q_j must contain at least one of its two signed neighbors since the common-negative degree there is |N(x) intersect P_j|+|N(x) intersect Q_j|-1. The reciprocal hits and shared roots contribute at least three overlap units *apart from D*: if there are two hit sites, count them and one root; with just one site it must be the common endpoint of both marked edges and both its signed neighbors are shared. In particular r<=12-d and the root overlap is at least one. At d>=4 this already contradicts r>=9.

It remains to account for all height-one sites when d=2 or 3. The 69 exterior heights have sum 126; the sum of C(k,2) is 15(15-7)-9*6-W=66-W by double-counting common neighbors of pairs within a shore (the two on-support totals contribute 6s+8e+W). Thus
~~~
sum_{k>=3} C(k-1,2)n_k = 9-W-d,
n_1 = 2(69-d)-126 + sum_{k>=3}(k-2)n_k
    <= 21-3d-W.
~~~
No maximum such as k<=3 has been assumed. If d=2 then j=0, W>=1 and all nine nonblind R sites of each pair have height one. Two such sets in n1<=14 sites overlap in at least four; r>=9 and the shared root allow at most 15-2-9-1=3. If d=3 and j=1, R has eight height-one sites; if d=3 and j=0, it has seven height-one sites and a remaining site of height two. If either decomposition has j=0, then W>=1 so n1<=11, giving intersection at least 7+7-11=3. If both have j=1, n1<=12 gives at least 8+8-12=4. But d=3, r>=9 and one shared root permit at most 15-3-9-1=2. This finishes all cases.

**Exactly the scope:** for any real unoriented 30/6 axis of the indicated kind there is **at most one unmarked Q0 mother pair** on the entire graph. This gives at most two marked sources (at most one if j=0 for the actual pair). Distinct radii, other edge counts, and different physical axes have not been identified.

## Two adjacent all-rank top rows, and one L-only row

These restrictions are again for actual Q0 sources, not arbitrary neutral axes. For s=18,e=10 the same Z has charge 2 and norm 24, so its total positive coordinate mass is at most (24-22)/2=1. But R' has six sites with total height 3-j, hence at least three are blind. Z=1 on each, contradiction. For s=19,e=11, Z has charge 3 and norm 37, permitting at most two positive mass; the five R' sites have total height 2-j, again giving at least three. Larger e at either s violates even the absolute-mass bound. Thus e<=9 at s18 and e<=10 at s19 at every rank and palette. At s16,e7, Z has charge zero, norm 24, and any double corrected by the corresponding signed d_v produces an absolute-charge-one field of norm <=19, below 21. Hence this Z would be a true 024, absent on L. At e8 it would have norm 10 (impossible for a nonzero real -4 eigenvector since both shores need at least seven points), and e>=9 gives negative norm. Thus e<=6 at s16 on L, not necessarily on all supports.

Run python3 -IB verify.py for the arithmetic; the cap and all multiplicity statements are proved above using actual fields.
