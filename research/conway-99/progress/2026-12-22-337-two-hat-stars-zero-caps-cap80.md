# A second three-star cap in the all-zero square-cap case

Zhang, Yongxian

Assume graph-wide absences \(018,024,026,121,228,230\) in an SRG(99,14,1,2). Fix the actual 337 positive pair \(P=\{p,q\}\), its negative hats \(H=\{v,w\}\), and all closed-star signs at **both negative hats and just one positive root** \(p\). Assume that **all four exterior square caps are zero**. There are at most two actual 337 fields in this subfiber. The signs on the private ten-site wing of the other positive root \(q\) need not be fixed. This is a different subfiber from fixing both positive stars and one negative star.

Let \(\mathcal D\) denote the 51 sites missing the square. Let \(W\) be the ten neighbors of \(q\) meeting no other corner. Indeed remove its two square neighbors and the two caps on its square edges; no remaining neighbor can see an opposite corner, whose common-neighbor slots are already exhausted. Variation lies in \(\mathcal D\cup W\). By the [opposite-square count](2026-12-21-opposite-square-337-overlap-matching.md#overlap-on-opposite-diagonals), each field has nine negatives in \(\mathcal D\). There are eight negatives and two zeros in \(W\): \(q\) sees ten negatives (two are its hats), and its two square-edge caps are zero. Encode field \(i\) by \(T_i=N_i\sqcup L_i\), where \(N_i\) is its dark negative nine-set and \(L_i\) its two **zeros** in \(W\). The choice of zeros reverses the direction of the encoding on the private wing; it preserves each exchange radius. Thus a distinct pair exchanges \(r=|T_i\setminus T_j|\le11\). The [same-positive midpoint](2026-12-20-conway-337-common-pair-midpoint/README.md#exchange-seven) rules out \(r=7,8\) by \(121,230\); \(r=9\) is the absent \(018\), and \(r\le6\) violates the neutral norm floor. At \(r=10,11\) both shores are independent: a same-shore edge gives genuine charge2 cost28 or 30 by the station shift in the [four-star proof](2026-12-22-337-fixed-corner-stars-cap-two.md), impossible here. Thus both difference shores have four opposite neighbors at every site.

Suppose three fields exist. Put \(s_{ij}=|T_i\cap T_j|\in\{0,1\}\), \(l_{ij}=|L_i\cap L_j|\in[0,s_{ij}]\), and \(t_D=|N_1\cap N_2\cap N_3|\), \(t_W=|L_1\cap L_2\cap L_3|\). For distinguished \(i\) let
\[
 A=N_i\setminus(N_j\cup N_h),\quad a=|A|,\quad
 B=(N_j\setminus N_i)\cup(L_i\setminus L_j),\quad
 C=(N_h\setminus N_i)\cup(L_i\setminus L_h).
\]
On a dark site of \(A\) the old fields have signs \(-1,0,0\); on the light wing it is the zero membership that is marked, hence the reversed light terms of \(B,C\). Precisely \(B\) and \(C\) are the two opposite difference shores that every vertex of \(A\) meets four times each. Their sizes and overlap are
\[
\begin{split}
 a&=9-(s_{ij}-l_{ij})-(s_{ih}-l_{ih})+t_D,\\
 |B|&=11-s_{ij},\qquad |C|=11-s_{ih},\\
 c=|B\cap C|&=s_{jh}-l_{jh}-t_D+2-l_{ij}-l_{ih}+t_W .
\end{split}
\]
If the neighbors of \(A\) in \(B\cap C\) have total incidence \(n\), then the other two disjoint blocks \(B\setminus C,\ C\setminus B\) each supply \(4a-n\) incidences. Every degree here is at most four by the difference law. Let \(F(m,x)\) be the balanced binomial minimum on \(m\) entries of sum \(x\); out-of-range sums \(x<0\) or \(x>4m\) are inadmissible. Counting common-neighbor incidences of pairs of \(A\) first inside those three disjoint blocks gives the lower bound
\[
 \min_{0\le n\le4c}
 \{F(c,n)+F(|B|-c,4a-n)+F(|C|-c,4a-n)\}.
\]
Every vertex in these blocks misses the three fixed corners. In contrast the twelve off-square neighbors of each of \(p,v,w\) supply \(2a\) contacts with \(A\) by codegree two: the square corners themselves miss \(A\). Each of the three neighborhoods thus supplies at least \(2a-12\) pair incidences; a witness sees at most two square corners, giving **another \(3a-18\)** incidences, disjoint from \(B\cup C\). Here \(a\ge7\). The total cannot exceed \(a(a-1)\). The finite integer test below checks that some distinguished index violates the inequality for every possible coarse intersection profile, even before requiring such profiles to occur:
    
    from itertools import combinations_with_replacement, product
    inf = float('inf')
    def F(m, x):
        if not 0 <= x <= 4*m: return inf
        if m == 0: return 0
        q, r = divmod(x,m)
        return m*q*(q-1)//2+r*q
    count, min_gap = 0, inf
    for x,y,z in combinations_with_replacement((0,1),3):
        S=((0,x,y),(x,0,z),(y,z,0))
        for e,f,g in product(range(x+1),range(y+1),range(z+1)):
            L=((0,e,f),(e,0,g),(f,g,0))
            for tD in range(1+min(x-e,y-f,z-g)):
                for tW in range(1+min(e,f,g)):
                    gaps=[]
                    for i,j,h in ((0,1,2),(1,2,0),(2,0,1)):
                        a=9-S[i][j]+L[i][j]-S[i][h]+L[i][h]+tD
                        b,k=11-S[i][j],11-S[i][h]
                        c=S[j][h]-L[j][h]-tD+2-L[i][j]-L[i][h]+tW
                        local=min(F(c,n)+F(b-c,4*a-n)+F(k-c,4*a-n)
                                  for n in range(4*c+1))
                        gaps.append(local+3*a-18-a*(a-1))
                    count+=1
                    min_gap=min(min_gap,max(gaps))
                    assert max(gaps)>0
    assert (count,min_gap)==(17,1)

As a two-hat consequence, keep the closed signs of \(v,w\) only, with all four exterior caps zero. For each root there are at most \(\binom52 2^2=40\) remaining positive-star zero patterns: the two hats and their zero cap mates already use two axes of the root's link, and no two zeros can be in the same remaining axis. Regard each actual field as an edge between its two positive-star patterns; distinct fields with both patterns equal give parallel edges. The theorem (and its symmetric version fixing \(q\)) gives degree at most two at every pattern. Hence this two-hat, all-caps-zero fiber has at most 80 actual fields. No assertion is made about the occupancy of a one-hat seed, the case of a nonzero cap, or the complete common-positive fiber.

