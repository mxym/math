# At most two 337 fields with all four square stars fixed

Zhang, Yongxian

Assume the graph-wide terminal absences \(018,024,026,121,228,230\). Fix a positive pair \(P\) of a true337, its two common negative hats \(H\), and all signs on the closed stars of the four corners of this induced square. The shape of these closed stars includes their four exterior triangle caps. We prove that at most **two** actual 337 fields have precisely these data. In particular no rank, negative-triangle or residue-compatibility hypothesis is used.

Let \(D\) be the 51-site dark set missing the square, and \(e\) the number of negative caps in the fixed signs. The block census in [the opposite-square note](2026-12-21-opposite-square-337-overlap-matching.md#overlap-on-opposite-diagonals) gives \(k=9+e\) negatives in \(D\), so \(9\le k\le13\). Any difference of two fields is a signed-unit neutral field supported in \(D\). Its exchange \(r\) is at least seven and at most \(k\). The [same-positive-pair midpoint laws](2026-12-20-conway-337-common-pair-midpoint/README.md#exchange-seven) give genuine \(121\) and \(230\) at \(r=7,8\) respectively; the direct shell absences exclude \(r=9,12,13\). Therefore \(r=10\) or 11. If one oriented positive shore contained an edge \(E\), then \(D_E-f\) would have charge two and cost \(28\) or \(30\) respectively. A positive double shifted down would give charge one of cost at most \(15\) or \(17\), below its mass floor. A negative double shifted up would give charge three of cost at most \(31\) or \(33\); equality at 33 forces all coordinates nonpositive although the shifted site is \(+1\). A larger absolute coordinate only lowers the shifted cost further. Thus the field would be genuine \(228\) or \(230\), both absent. Reverse \(f\) for the other shore. In consequence both shores are independent and the crossing graph is 4-regular.

Suppose three fields exist, with dark negative sets \(N_1,N_2,N_3\). Write \(s_{ij}=|N_i\cap N_j|\in\{k-10,k-11\}\), \(t=|N_1\cap N_2\cap N_3|\). For a distinguished index \(i\), let \(A=N_i\setminus(N_j\cup N_l)\) have size \(a=k-s_{ij}-s_{il}+t\), and \(B=N_j\setminus N_i,\ C=N_l\setminus N_i\) have sizes \(r_{ij},r_{il}\). Each site in \(A\) has four neighbors in each of \(B,C\), by the two independent-shore difference fields. If \(F(n,s)\) denotes the least binomial sum of \(n\) nonnegative integer entries of total \(s\), namely \(n\binom q2+r q\) for \(s=nq+r\), the number of common-neighbor incidences of pairs in \(A\) contributed by \(B\cup C\) is at least
\[
 F(r_{ij},4a)+F(r_{il},4a)-6(s_{jl}-t).
\]
Indeed a site in \(B\cap C\) can touch at most four of \(A\), so its duplicate contribution is at most six.

There is a separate contribution from square-neighbor sites, outside \(D\). A corner \(c\) has \(2a\) common-neighbor incidences with the \(a\) dark sites of \(A\). Only its twelve neighbors off the square can contribute, since every corner misses \(A\). Thus these twelve sites use at least \(2a-12\) pairs of \(A\), by \(\binom{d_A}{2}\ge d_A-1\). Each off-square site sees at most two corners: seeing both opposite corners would exhaust their common-neighbor quota already exhausted inside the square. Summing over corners, at least \(4a-24\) pair incidences of \(A\) come from these square-neighbor sites. These witnesses are disjoint from \(B\cup C\), which are dark. The total available is \(a(a-1)\). Therefore for each distinguished \(i\),
\[
 F(r_{ij},4a)+F(r_{il},4a)-6(s_{jl}-t)+4a-24\le a(a-1).
\tag{1}
\]

The following short exact enumeration checks all coarse inputs, even before testing their feasibility as sets. It checks \(k=10,11,12,13\); \(k=9\) cannot contain a pair. Sort the three \(s\)-values up to relabeling indices if desired; the check below needs no symmetry reduction.

    from itertools import product
    def F(n, s):
        q, r = divmod(s, n)
        return n*q*(q-1)//2 + r*q
    left = []
    for k in range(10, 14):
        for x, y, z in product(range(max(0,k-11), k-9), repeat=3):
            for t in range(min(x,y,z)+1):
                S = ((0,x,y),(x,0,z),(y,z,0))
                gaps = []
                for i,j,l in ((0,1,2),(1,2,0),(2,0,1)):
                    a = k-S[i][j]-S[i][l]+t
                    gaps.append(F(k-S[i][j],4*a)+F(k-S[i][l],4*a)
                                -6*(S[j][l]-t)+4*a-24-a*(a-1))
                if max(gaps) <= 0:
                    left.append((k,x,y,z,t))
    assert left == [(13,3,3,3,0)]

For this last case there are three private sets \(A_1,A_2,A_3\) each of size seven and three double-intersection sets \(X_1,X_2,X_3\) each of size three, with \(X_i\) denoting the intersection of the two fields other than \(i\). There is no triple intersection. Every \(A_i\) misses the two shared blocks \(X_j,X_l\): those private/shared blocks are together on one of the independent difference shores. Every vertex of \(X_i\) has four neighbors in \(A_i\cup X_j\), and four in \(A_i\cup X_l\), by the two differences involving \(i\). To check this, for example \(X_1=N_2\cap N_3\), so \(X_1\) is in the second shore of both differences \(N_1-N_2\), \(N_1-N_3\); their respective first shores are \(A_1\cup X_2,\ A_1\cup X_3\). Therefore the three edge counts between pairs of distinct shared blocks all equal one integer \(j\), and \(E(A_i,X_i)=12-j\). A vertex of \(A_i\) has four neighbors in \(A_l\cup X_i\) for either \(l\ne i\), so \(E(A_i,A_l)=28-(12-j)=16+j\). The three disjoint blocks \(A_l\) (\(l\ne i\)) and \(X_i\) now contribute at least
\[
 2F(7,16+j)+F(3,12-j)
\]
pair incidences of \(A_i\). This is \(40,41,42\) for \(j=0,1,2\) and at least 43 for \(3\le j\le9\) (the trivial \(K_{3,3}\) cap). The square-neighbor contribution is independently at least four by the argument above, contradicting the total \(7\cdot6=42\). This disposes of the last case.

This cap concerns **the whole four-corner closed sign pattern**. It does not bound a negative cap seed where only one negative star is fixed, nor the entire positive-pair fiber.

## Three closed stars suffice when the fixed hat has zero caps

Keep the same terminal absences and fix \(P=\{p,q\}\) and the closed signs at \(p,q\) and **one** of their common negative hats \(v\). Let \(w\) be the other hat. Assume the two exterior caps of \(vp,vq\) have value zero in the fixed stars. The star of \(w\) is otherwise unspecified. Then again at most **two** 337s have these data.

Indeed variation can occur only on \(D\cup W\), where \(W\) is the ten-site set adjacent to \(w\) and no other corner. To count it explicitly, remove the two square neighbors of \(w\) and the two unique exterior caps of its edges. Any remaining outside neighbor that saw one more corner would either share the opposite-corner pair’s already exhausted slots or be one of those two caps. Let \(e_w\) count the fixed negative caps on \(wp,wq\). The number of negatives on \(D\cup W\) is \((9+e_w)+(4-e_w)=13\): the first count is the square block census, and \(w\) has four negative neighbors, of which precisely \(e_w\) are on the caps. Thus every pairwise exchange is still 10 or 11 and independent-shored. In a triple, use the same \(A,B,C,a,r_{ij}\) formed now from the variable negative sets, and put \(\ell=|A\cap W|\). All such private and shared blocks miss the three fixed corners \(p,q,v\).

Write \(z=2a-12\), nonnegative in this check. Within the exterior-of-square neighbors of \(v\), at least \(z\) pair incidences of \(A\) are required, by the same two-walk count as before: its square neighbors are \(p,q\), both missing \(A\). For either of \(p,q\), their square neighbor \(w\) sees \(\ell\) sites of \(A\); hence their twelve off-square neighbors must furnish at least \(\max(0,z-\ell)\) pair incidences. An off-square site can see at most two corners. Thus there are independently at least
\[
 \max\!\left(z,\left\lceil\frac{z+2\max(0,z-\ell)}2\right\rceil\right)+\binom{\ell}{2}
\tag{2}
\]
outside incidences from these off-square neighbors and from \(w\) itself, beyond the contributions from the variable blocks. This uses only the three fixed corner stars. Take the minimum \(E(a)\) of (2) for \(\ell=0,\ldots,4\), a valid range since \(w\) has at most four negative neighbors.

Replace \(4a-24\) in (1) by \(E(a)\), at \(k=13\). The coarse survivors, up to relabeling, are \((s_{12},s_{13},s_{23},t)=(3,3,3,0),(2,3,3,0)\). For either, split into private sets \(A_i\) and shared sets \(X_i\) exactly as above (now of possibly unequal size). The relation between the distinct shared blocks stays \(E(X_i,X_j)=j_0\) for a common integer \(j_0\); it follows from the same per-vertex equalities without using equal sizes. Put \(u=13-(s_{12}+s_{13}+s_{23})\). The edge counts are \(E(A_i,X_i)=4|X_i|-j_0\) and \(E(A_i,A_l)=4u+j_0\). Thus for each \(i\),
\[
 \sum_{l\ne i} F(|A_l|,4u+j_0)+F(|X_i|,4|X_i|-j_0)+E(|A_i|)
 \ \le\ |A_i|(|A_i|-1).
\tag{3}
\]
For each separate block \(F(n,s)\) is admissible here only for \(0\le s\le4n\), since a site in an opposite difference shore has just four neighbors in the entire shore containing \(A_i\). This elementary replay extends the earlier one, checking all labeled pair-overlap patterns, and ends with the single all-three case:
    
    def E(a):
        z = 2*a-12
        return min(l*(l-1)//2 + max(z,(z+2*max(0,z-l)+1)//2)
                   for l in range(5))
    coarse, refined = [], []
    for x,y,z in product((2,3), repeat=3):
        S = ((0,x,y),(x,0,z),(y,z,0))
        for t in range(min(x,y,z)+1):
            ok = True
            for i,j,l in ((0,1,2),(1,2,0),(2,0,1)):
                a = 13-S[i][j]-S[i][l]+t
                if (F(13-S[i][j],4*a)+F(13-S[i][l],4*a)
                    -6*(S[j][l]-t)+E(a) > a*(a-1)): ok = False
            if not ok: continue
            coarse.append((x,y,z,t))
            assert t == 0
            X, A, u = [z,y,x], [13-x-y,13-x-z,13-y-z], 13-x-y-z
            for j0 in range(min(x*y,x*z,y*z)+1):
                e = 4*u+j0
                parts = [[(A[l],e) for l in range(3) if l != i]+
                         [(X[i],4*X[i]-j0)] for i in range(3)]
                if any(not (0 <= s <= 4*n) for row in parts for n,s in row): continue
                if all(sum(F(n,s) for n,s in parts[i])+E(A[i]) <= A[i]*(A[i]-1)
                       for i in range(3)):
                    refined.append((x,y,z,t,j0))
    assert sorted(coarse) == [(2,3,3,0),(3,2,3,0),(3,3,2,0),(3,3,3,0)]
    assert refined == [(3,3,3,0,0)]

In the remaining case each \(A_i\) has size seven, each \(X_i\) size three, and the variable blocks use at least forty pair incidences of each \(A_i\). Only two further incidences are possible. In (2) equality at two for \(a=7\) requires \(\ell=1\) (at \(\ell=0\) or at \(\ell\ge2\) there are at least three). The two off-square incidences must both be supplied in \(N(v)\), one also at a neighbor of \(p\) and the other at a neighbor of \(q\): the required per-corner excesses are \(2,1,1\) and each witness is counted at most twice. They are therefore precisely the two distinct exterior caps \(m_p,m_q\) of \(vp,vq\), with each cap seeing exactly two members of each private block \(A_i\). Here “twice” means twice over the fixed corner neighborhoods; a pair incidence is a marked pair of \(A_i\) at one witness, and a site seeing three of \(A_i\) would already use three incidences.

At either cap \(m\), the station equation for each difference of two fields gives \(d_{X_1}(m)=d_{X_2}(m)=d_{X_3}(m)=\eta\), since the private degrees are equal. Thus each source has exactly \(2+2\eta\) negative variable neighbors at \(m\). Its stationary negative neighbors are at most two. To see this, suppose \(m=m_p\): on the square its only negative neighbor is \(v\). No variable site is negative in all three fields, since \(t=0\). A further stationary negative neighbor therefore cannot be dark or belong to the private \(w\)-wing. It cannot touch \(p\) or \(v\), whose edges with \(m\) already have their triangle caps, so it must touch \(q\); \(m,q\) already share \(v\) and have at most one other common neighbor. The other cap is symmetric. Because \(m\) is old zero and sees exactly one old positive, it needs seven negative neighbors. The bound \(7\le2+2\eta+2\) forces \(\eta\ge2\) at both caps. The two caps then have a common neighbor in each of the three disjoint three-site sets \(X_i\), which violates codegree two. This closes the case.

This strengthens the four-star statement only in the specified zero-cap case. It neither drops both positive stars nor applies when neither fixed negative hat has both caps zero.

