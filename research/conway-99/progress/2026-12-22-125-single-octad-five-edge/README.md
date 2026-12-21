# One real octad per used 028 line, and a sharp five-edge inverse price

Zhang, Yongxian

Use the notation and physical inverse theorem of `cbfb30e6303220fccc1e8b468678c3e1727b0c7c`, building on `80c9039ea4a30c4e97a983388df768eec88efdfe`. For a two-positive-edge genuine 125 source write P=X⊔S, where X induces two disjoint edges and S is the three positive isolates. The four-charge image is w=−1−D_P+2a, nonnative on the terminal rank-38 face. A collision is an unordered pair of genuine sources giving the same w; orient its true native 028 difference f arbitrarily. Different choices of its orientation do not constitute different collisions.

For an actual collision we have the physical octad X⊔Y, with both four-sets induced 2K2 and anticomplete. The remaining sites are H (32 one-one contacts), E_X (10 two-X contacts), E_Y (10 two-Y contacts) and O (39 no contact). With f=(D_X−D_Y)/2 its positive shore is X⊔E_Y and its negative shore Y⊔E_X, both anticomplete unions. Its inverse fields are
```
a_X=1_X+1_S−1_EX−1_K,   a_Y=1_Y+1_S−1_EY−1_K
```
for S⊂O and K⊂H, |S|=3, |K|=8. The preceding papers establish these descriptions, the fact that any two distinct signed octads giving a fixed f cannot reuse a marked positive edge, and the station equations
```
d_S(z)=d_EY(z)+d_K(z)  (z∈E_Y),  and symmetrically on E_X.
```

**Single-octad rule, all edge counts.** If this f also had another signed physical octad X′⊔Y′ (even one not arising from a 125 collision), its two marked positive edges would be different from the two in X. Their four endpoints are therefore in E_Y and each has d_EY≥1. The last equation gives e(S,X′)≥4. But S is f-zero. An exterior point of this second octad has zero or two total contacts, and has f=0 exactly when its contacts with X′ and Y′ are equal. Every s∈S is exterior (the second octad's roots are f-nonzero), so e(S,X′)≤3. Contradiction. Thus no previously known *literal* double-grid 028 may supply any of these collisions, whether e=4 or 5.

**The five-edge case.** Each shore of f has five internal edges. By the previous inverse price both shores must in fact induce 5K2 plus four isolates; both residual ten-sets induce 3K2 plus four isolates. Each s∈S sees h=|N(s)∩H|≥4 and d_K(s)=2+h/2, via the two walk and station equations. Consequently e(S,E_X)≤6. The six internal E_X incidences already account for all six, so K misses E_X and E_Y, all s see four K sites, and every nonisolated vertex of each residual ten-set sees exactly one S site.

For a zero site of f put j=d_(f+)=d_(f−). The 14 positive vertices use ten positive neighbors among themselves, and their positive-to-negative incidences are 4·14+10; therefore ∑j=196−10−66=120. Among all positive pairs the total common-neighbor count is 2·binom(14,2)−5=177. The positive shore pays no wedges and the negative shore pays 10·binom(5,2)+4·binom(4,2)=124, hence ∑binom(j,2)=53. On the 71 zero sites the nonnegative integer budget ∑ (j−1)(j−2)/2 is 53−120+71=4, including cost 1 for j=0.

On H put r=d_EY=d_EX; equality follows from f=0. Then j=1+r. At x∈E_X, the two-walk equation to X gives 6=2+2d_EX(x)+d_H(x): its two X neighbors each see one X; every H sees one X and every E_X sees two. Thus ∑_H r=40−4e(E_X)=28. At least eight H sites have r=0 since K misses E_X. Using binom(r,2)≥r−1+1_{r=0}, H alone spends ≥28−32+8=4. Equality everywhere gives exactly eight H sites of r=0, no r≥3, and j=1 or 2 on O. The complete zero-site table, in columns j=0,1,2,3,≥4, is
```
H32    0   8  20  4  0
O39    0  18  21  0  0
all71  0  26  41  4  0.
```
Thus K is read from the ordered octad and f as precisely H∩{j=1}. If two pairs used that octad, their X-side fields could now differ only on the two three-sets S, with neutral norm at most six. Every nonzero neutral unit field has norm ≥14 (the two-walk shore bound in the previous paper). The two X-side fields and consequently their partners coincide. With the single-octad rule, an unoriented e=5 line gives at most **one** collision. An e=5 line having a zero site of height zero or ≥4, or a nonmatching shore, gives none.

**Actual stock accounting.** If N_e is the number of unoriented true native 028 lines of shore edge count e, one may replace N_e by those that have a unique signed physical octad, and at e=5 further restrict to the matching and height-table shape above. In particular
```
C=∑_w binom(k_w,2) ≤13N₂+6N₃+4N₄+N₅ ≤ (21I−4R_u)/2,
```
using the published per-octad 13/6/4 with no modification and 2∑N_e=I, 2∑eN_e=R_u. The last inequality follows termwise from weights≤21−4e. Thus the number W of distinct actual outputs satisfies W≥m−C for the number m of e=2 sources. This deduction does not assert an e=5 census, actual use of any one line, or a new bound on G337.

**Optional lower-shell readout.** The same outputs have a canonical companion v=−1−w−D_S=D_X−2a_X, of charge 2 norm 44. The field b=D_X−a_X has charge 3 and norm 88+25−2·36=41. Its four positive singles on X exhaust its defect 41−33=8, so all other coordinates are 0 or −1. Hence source zeros outside X see ≤1 point of X and negative sites see one or two. All ten double-X sites are old negatives. Exactly 32 single-X sites follow by the same walk count, with the other eight old negatives K among them. This argument needs no collision. So v has eight positive singles K, three negative doubles S, 24 negative singles and 64 zeros. At k∈K the negative-site equation for a_X gives d_S(k)=1+d_K(k)+d_EX(k). Both endpoints of any K-edge therefore touch ≥2 of the three S sites. If any endpoint had K-degree ≥2, the pair would share ≥2 S neighbors, contrary to λ=1. Thus K is a matching, each edge's endpoints see exactly two distinct two-subsets of S, and its unique cap belongs to S. In the e=5 collision case e(S,K)=12 and K misses E_X, giving e(K)=2. Four K endpoints see two S each and the remaining four see one each. The six common-neighbor flags of S-pairs then leave exactly two v-zero sites that see two S: outside S the relation w=−1−v+d_S(x) forces sites of v value −1 to see at most one S, v-zero sites at most two. These two are exactly the two w-positive sites. This is a classification of the narrow actual images, not an upper bound on their ambient shell.

