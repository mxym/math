# A repeated one-cap 226 at distance eleven forces a marked true 230

Zhang, Yongxian

Let two distinct genuine 226 fields share their entire positive pair P={p,q} and the **same** zero common neighbor z; their other common neighbor h is negative in both. Call an unordered pair of this kind short if half its squared distance is eleven. At all ranks and on every palette a short pair has **exactly one**, not zero, common isolated negative in the five-site portions outside all four square stars. Its correction is a genuine 230, and the total number of such unordered short pairs in the graph is at most **15 times the total number of isolated positive vertices of genuine 230 fields**, thus at most 60 G230. In particular no such short pair exists when genuine 230 is absent. On L+226, a fixed oriented diagonal (P,z) now carries at most **two** one-cap fields, and every double occupancy gives a true 123 or 125 receipt, not a 131. The other choice of zero cap is a different orientation; this is not a per-square field cap of two.

### Complete physical labels for a source

Use the [common-zero-cap transfer and signed field description](https://github.com/mxym/math/commit/b157f7f8a6e054651eb0e27f3fa3a31840676f86) and the [square reservoir](https://github.com/mxym/math/commit/b9af7fa5126b4bbcf41abf30900354aba349494a). Root the graph at z. The local labels 0,...,13 for N(z) come in seven mate pairs i with i xor 1. Take p,q to be local 0,2; their triangle leaves at z are 1,3. Every far station is named by a pair of nonmate neighbors of z, since each far station sees exactly two N(z) sites and each nonmate pair already shares z. These 84 labels together with z and N(z) cover all 99 stations. In the verifier the physical index of z is 0 and of neighbor i is 1+i. All edges incident with these 15 physical vertices are thus known **completely**, not just on a projected graph.

Of the last ten local labels (V_z), a one-cap field b has a negative four-set X, one end in each of four different mate pairs; these isolated negatives cannot be adjacent. Its other two near negatives are the two z-leaves. Write U=V_z minus X (six sites), consisting of the four mates of X plus a pair O. Among the far labels the mandatory negatives are h=(0,2), (0,3),(1,2) and pairs (p,j) for j in U other than a_p, and (q,j) for j in U other than a_q. Each a can be any element of U, including a_p=a_q. Indeed each z-leaf needs one negative neighbor, and the only option is its opposite positive root's exclusive wing as proved in the common-zero-cap theorem. Each positive sees eight negative neighbors; deleting its own z-leaf, the cross label and h leaves exactly five slots. An X cannot be incident to a far negative label as X is isolated. The other five far negative labels are the square-blind isolated set T_b; every such label is a two-subset of U other than a mate pair. At v in U, the zero field equation demands four negative neighbors. Subtract its negative mate if it has one, plus its incidences to (p,v) and (q,v). The exact required degree in the five-edge T_b label graph is
~~~
 1+[v in O]+[v=a_p]+[v=a_q].
~~~
These conditions are exhaustive necessities, not sufficient conditions for a graph. Generate every choice and every such five-edge graph; one obtains 20160 distinct 99-site negative masks. The two positives are fixed and all other sites are zero. The set of all far labels with both endpoints in V_z meets the negative set exactly in T_b.

### Common-neighbor deficit on the complete root link

Suppose the two T sets are disjoint. Write S,S' for the full negative sets, A=S minus S', B=S' minus S, R=S intersection S'. At half-distance eleven, both private sets have size eleven and are independent; this holds on all palettes by the [fixed-positive deficit](https://github.com/mxym/math/commit/1be08ee0974dc69427f60c066426701fde5429c6). Put k_v=|N(v) intersection A| and let Z be the complement of A,B,R,P in the whole graph. On A, k_v=0; on B, k_v=4 by the signed eigenvector equation for their difference. At other sites the counts to A and B are equal. For the polynomial C(x,2)=x(x-1)/2, the exact requirements are
~~~
 sum_P C(k_v-2,2) + sum_R C(k_v,2) + sum_Z C(k_v-1,2) = 2,
 sum_R k_v = sum_P k_v.
~~~
The first is the cited identity (s-9)^2-2 at s=11 with independent shores; the second counts A to R using negative degree equal to positive degree on A in its mother. In particular at R one has 0<=k<=2 and at Z, 0<=k<=3. At the 15 known sites, k is exactly given by its known row; call their total contribution to the first equation d.

At a far site v, its two parents are known. In R or Z let u_A,u_B,u_R,u_P count the respective parent roles, and let r=[v in R]. The possible integers k are restricted to
~~~
 max(u_A,u_B) <= k <= min(3-r, 4-4r+u_P-u_R).
~~~
Indeed d_P(v)=u_P because both positives are in N(z), and the actual negative-degree equation in the first mother is d_R(v)+k=4-4r+u_P. Its R-degree includes the known u_R. At far sites of A,B use singleton domains {0},{4}. The far cost function is zero on these singleton domains and otherwise C(k-1+r,2).

Use 17 additional *linear* equalities. For each of the fifteen known sites w the sum of k_v over its far neighbors equals
~~~
    22 + 12[w in A] - k_w - sum_{near neighbors of w} k.
~~~
This is exactly the w-row of Adj^2 1_A=(12I-Adj+2J)1_A; “near” here means the known 15 sites. The next equality sums all far k to 154 minus the sum of the fifteen known k (14|A|=154). The last sums the far R-sites to the second equation above after subtracting the known R contributions. Denote these 17 right sides by H; the coefficient vector c_v has two ones for the far site's parents, a one in the all-sites row, and its R indicator in the last row. (The first, z row has zero far coefficients.) For any supplied integer price vector w a necessary bound is
~~~
    2 >= d + w dot H + sum_far min_k (cost_v(k) - k * w dot c_v).
~~~
An empty local domain rejects immediately. Every quantity and the minimum over each small integer interval is checked with Python integers.

### Exact coverage and its consequence

The labels allow arbitrary permutations and mate flips of the five V_z pairs and simultaneous interchange p,q with their leaves, giving a group of order 7680. Its six single-source orbits have sizes 3840,1920,1920,3840,7680,960. At each representative enumerate every second one-cap row with disjoint T, half-distance eleven, and no known edge internal to either private shore; these are necessary conditions. Quotient by the stabilizer of the first row (computed by trying all 7680 permutations). The candidate and representative counts in order are
~~~
 1526 -> 771; 1414 -> 362; 974 -> 288; 1396 -> 702; 1313 -> 1313; 1220 -> 159.
~~~
There are 3595 ordered-label orbits and no permissive orbit: 23 integer prices suffice, with minimum strict excess one. The labeled one-cap rows and orbits are independently regenerated by the verifier; the external data contain only candidate prices and their alphabetic indices. Requiring both orientations of a field pair to appear is not needed for upper bounding unordered pairs.

The common-zero-cap theorem bounds |T_b intersection T_c| by one at all ranks; at a common site t the charge-one transfer R0=b+c-D, with D=d_p+d_q+d_z, has a unique negative double. At s=11, W=R0+d_t has charge two, norm 30, hence is a genuine 230, positive at t. Because t lies in T, it has two neighbors in each of the four exclusive ten-zones and six outside all square stars. It sees no square corner or leaf, and, as an isolated negative in each mother, all fourteen neighbors have zero b,c entries. Thus R0 is +1 at the six neighbors in V_p,V_q,V_z and zero at the remaining eight. Adding d_t makes exactly those six zero neighbors, the other eight negative. In particular t is an isolated positive of W.

For fixed actual (W,t) there are at most 15 partitions of its six zero neighbors into three pairs. In a valid partition each pair shares t and its square corner; these two distinct common neighbors force a nonedge, so the second common neighbor is determined. The three recovered corners induce the path p-z-q, whose center identifies z and whose endpoints identify the unordered P. The other common neighbor of P is h. Now b+c=W-d_t+D is determined. Its common positives, common negatives, and 22 private sites are fixed. In a second unordered decomposition, one new mother has half-distances to the two original mothers summing to eleven on the private sites, so one distance is at most five; distinct mothers sharing P have distance at least eleven. Hence the pair is unique. The common t is also unique, so this proves the stated global marked 230 price.

On L+226 the common-zero-cap theorem permits only distances 11,14,15 for these repeated fields and proves that any triple at fixed (P,z) must include a distance-eleven pair. There are no genuine 230s here, so there is no triple. The surviving double at distance 14 or 15 gives the previously proved marked genuine 125 or 123 receipt, respectively, uniquely invertible at fixed (receipt,h). The fixed-orientation cap two does not forbid a single field at another orientation or determine the entire number of fields on one physical square.

Replay `python3 -IB verify.py`. No third-party packages, solver or network needed.
