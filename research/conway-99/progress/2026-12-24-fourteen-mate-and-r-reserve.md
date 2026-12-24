# Joint mate outputs from five or six representatives, with a disjoint reserve in the cross-root R ledger

Zhang, Yongxian. Partial research. Use the very same selected repeat forests as in 70afe5d4 and 815b3f20; no change to the cut or a second count of an existing resource. All local statements are independent of rank. The 1,782 numerical cap below is specifically the rank-38 one.

**Actual representatives.** For a V5 slot (d_s+c_s=5) choose the five representatives from the previous theorem: two real repeated edges of radii a,b>=10 and one more original field. For a V6 slot the previous construction gives two endpoints in each of its three different short components; the three near radii m_1,m_2,m_3 are >=10. For V5 the indicated three groups need not all be whole components: only different groups being pairwise at distance >=20 is used. Fix these choices once per slot. In either case every distance *across* designated groups is between 20 and 23, since extending the pair to a transversal triple gives total distance <=63 by the odd-sum theorem. Use the common norm-31/2 residual vector z_i for each field. A plus sum of one from each of the three groups gives a rooted mate-slot field W3; a negated sum of five gives another rooted mate-slot field W5. The characteristic fixed W5 field is C5 in 815b3f20.

**All five receipts at V5 are different.** The four transversal sums are distinct: if one input changes it has nonzero difference; if both change then the two difference vectors each have squared length at least 20 and their inner product has absolute value at most 6, by expanding its four cross terms using r in [20,23]. Their sum cannot vanish. If a transversal sum equaled the single negative five-sum, five z's with multiplicities (2,1),(2,1),(2) would sum to zero, forcing weighted sum of pair distances 8^2(31/2)/2=496. Set E equal to the sum of the eight cross excesses above 20. Since S5<=187, E<=27-a-b. Their weighted sum is at most
\[
 2(a+b)+21\cdot20+4E\le528-2(a+b)\le488.
\]
Here 21=3·3+3·2+3·2, and a cross coefficient is at most four. This proves the five-way separation.

**All fourteen receipts at V6 are different.** Let S=sum of all six z's. The eight transversal sums are distinct: if three inputs change then the three nonzero differences each have norm squared at least 20, with all three mutual products at least -6. This gives squared norm of the sum >=60-36>0. Fewer changed inputs give the same conclusion. The six negative-five sums z_i-S are pairwise distinct. Write
\[
 e=\sum (m_j-10)+\sum_{\rm cross}(r-20).
\]
Then S^2=6^2(31/2)-2(3·10+12·20+e)=18-2e. Because S is in the 6 beta class at this slot, its far fractional coordinates have distances 1/2 at 12 QQ/MM positions and 1/4 at 48 QT/MT positions, giving S^2>=6. In particular 0<=e<=6.

A five-sum cannot equal a three-sum. If the transversal chose i itself from its group, equality would say S= -z_j-z_k, j,k from two different groups. Yet e>=r_jk-20, so S^2<=58-2r_jk<62-2r_jk=||z_j+z_k||^2. If the transversal chose the other endpoint i' from i's group, equality requires S+z_i'-z_i+z_j+z_k=0. Dot with z_i-z_i'. The i and i' terms already inside S cancel each other. The four outside terms of S and the two terms j,k each have product in [-3,3] with z_i-z_i', since both corresponding cross distances are in [20,23]. The separate i'-i term contributes -2m_j0<=-20 (m_j0 denotes the near radius in i's group). The total is at most 18-20<0.

**The exact common output ledger.** Let I_t be the number of actual rooted integral charge-three fields of cost t with the required boundary at their indicated root. For t=35,37,39 they are necessarily unit 335/337/339. For t=39, for example, a far negative double would require two other units of remote positive mass in addition to the positive root (which is not its neighbor), exhausting more than the available two units of anomaly budget away from the root. A far positive double itself costs three units. At t=41 do not assume every counted field is unit (the nonunit alternatives were transferred in 1dc6b5c8, with the 224 alternative independently known impossible). Across different original slots a rooted output determines the unique original Q as the mates of its four zero neighbors. Thus every inequality below genuinely uses a single inventory even for the three- versus five-sums. There is no claim that arbitrary five-subsets in the same original slot inject.

For a transversal let u=sum of its three cross excesses above 20. Its cost is 41-2u. For a selected five (one choice at V5, six at V6), let v=a+b+sum of its eight cross excesses, where a,b are its two intact near radii. Its cost is 35+2(27-v). Simultaneously for h=0,1,2,3 we have
\[
 \#\{\text{transversals}:u\ge3-h\}+
 \#\{\text{selected fives}:v\ge27-h\}
 \ \le\sum_{j=0}^h I_{35+2j}.
\]
In particular if J24 counts selected fives with intact radii summing to at least 24, the actual counts satisfy
\[
4V_5+8V_6+J24\le I_{35}+I_{37}+I_{39}+I_{41},\qquad
5V_5+14V_6\le\sum_{j=0}^7 I_{35+2j}.
\]
No unrooted I_t or second copy of the same 335 is being used. Each of the first three true inventory numbers is at most 1,2,3 times the respective physical field count.

**A new real reserve from every V6.** Define H=C5-sum_{i=1}^6 b_i, an integral neutral field (W5_i=H+b_i for deletion of i). At q it equals zero, and on Q,M,T it equals -1,+1,0. The squared norm of the orthogonal lift of these near values is 14: all are odd mate directions and their near squared norm is 8. The remote residual of H is -S, since all six residuals have been subtracted. Therefore H^2=32-2e, and q is a paying height-four root, not a field entry +4. If a deletion of i produces a 337, then necessarily e=6, its near edge has m=10, and every cross distance from i is 20: expanding the five-cost gives
\[
 W5_i^2=49-2e+2(m_{j0}-10)+2\sum_{k\ {\rm cross\ to}\ i}(r_{ik}-20)
\]
with e<=6. No such deletion can produce cost 35.

Crucially, H **cannot** be any actual two-337 complementary key at this same original slot, even from pairs not among the six. If it equaled b+c-S_s where S_s=D_Q+2d_q from the standard pair construction, residual equality would read S+z_b+z_c=0 (the two-rooted-line lift is uniquely determined by its boundary). Among the three distinct whole short components there is one containing neither b nor c. Its original selected pair d,d' has near radius m>=10. Take the scalar product with z_d+z_d'. The two group terms in S contribute 62-2m. Each of the four outside fields in S and the two b,c terms has distance at least 20 from both d,d', hence contributes at most 31-40=-9. The result is at most 8-2m<0. Since (q,H) determines Q from its four negative neighbors, different original slots cannot reuse the same (q,H). This is disjointness from **all** same-slot pair keys, not a new allowance merely for the selected six fields.

Let V6^(e) count V6 slots in each excess class e for these fixed choices. At e=6,5,4 the H fields have respective costs 20,22,24 and are true signed units: any neutral field with a double or worse can be shifted by the appropriately signed station column to charge one with cost at most 24+23-28=19 below its known floor 21. The bounds of 5e02d055, 0e54d2c4 and 68ad0f2f price any real four-opposite-pair root of the corresponding unit line, even in the absence of its realization as a two-field sum. Hence in the full cross-root basis ledger 0a22abc2, write L_r for the distinct genuine complementary keys in the distance-r part of J_>25. This gives simultaneously
\[
\begin{aligned}
 L_{28}+V_6^{(6)}&\le\min(1782,N_{020}[0]-2D_{10}),\\
 L_{27}+V_6^{(5)}&\le N_{022}[0]-2H_{11},\\
 L_{26}+V_6^{(4)}&\le 3G_{024}-E_{24}-6H_{12}.
\end{aligned}
\]
Here directed physical field counts are used, H11,H12 count actual Hoffman exchanges, and D10 consists of physical selected double pairs (the high-four 020s cannot support such a pair). The rank-38 numerical 1782 term may simply be dropped at a different rank. If e<=3 and A,B are the number of the three near edges of radii 10 and 11, respectively, then 3>=sum(m-10)>=6-2A-B. Since a selected physical repeat edge is used at no more than two original slots,
\[
 3\sum_{e=0}^3 V_6^{(e)}\le4D_{10}+2D_{11}.
\]
These constraints give the promised direct whole-graph interface. With Cap25 the sum of the three right hand sides above, retain the actual high-excess count when possible:
\[
\begin{aligned}
 J_{>25}+\sum_{e=4}^6V_6^{(e)}&\le{\rm Cap25},\\
 J_{>25}+V_6&\le{\rm Cap25}+(4D_{10}+2D_{11})/3,\\
 2(R-B-R_N+T_{\rm tree}+b_0)+\sum_{e=4}^6V_6^{(e)}
   &\le E_{25}+M_{\rm mix}+{\rm Cap25}.
\end{aligned}
\]
Use the full four-family ledger with precisely its retained anchors, and count the same actual global stocks once (also the earlier axis-specific refinements on D11 can be retained). These are replacements for the old capacity estimate, not additional independent capacities or a full rank-38 contradiction.