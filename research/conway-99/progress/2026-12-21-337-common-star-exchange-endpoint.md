# Exchange size in a fixed 337 positive pair and the common-star endpoint

Zhang, Yongxian

Let \(b,b'\) be genuine 337 fields with the same nonadjacent positive pair \(P=\{p,q\}\). Suppose their two common neighbors have the same signs in the two fields, and let \(c\) count the negative ones. In particular, when unit026 is absent the two common neighbors are negative in both, and \(c=2\). No rank or negative-triangle hypothesis is used.

On each side, the private wing consists of the twelve neighbors of that positive corner which are neither opposite positive nor common neighbors. Let \(O_p,O_q\) and \(O'_p,O'_q\) be the private zero sets of the two fields, and \(F,F'\) their negative sites missing both positives. Put
\[
t_p=|O_p\cap O'_p|,\quad t_q=|O_q\cap O'_q|,\quad u=|F\cap F'|.
\]
A positive corner sees ten negatives by \(A_G b=-4b-6\mathbf1\), so each private wing has \(10-c\) negatives and \(2+c\) zeros. The common neighbors contribute \(c\) negative sites and there are \(15+c\) far negatives. Since the fixed common neighbors do not move, the one-sided exchange is exactly
\[
 r=(2+c-t_p)+(2+c-t_q)+(15+c-u)=19+3c-t_p-t_q-u.
\]
In a common closed star at \(p\) one has \(t_p=2+c\), and consequently \(r=17+2c-t_q-u\le21\). If both closed stars agree, \(r\le17\). In particular every exchange \(r\ge22\) between fields on fixed \(P\) changes the private zero set at **both** positive corners. These are direct support counts, not conclusions from iterating a norm threshold.

**Endpoint transport.** In the no026 case suppose \(b,b'\) have the same closed star at \(p\) and exchange exactly 21. Then their private zero fours at \(q\) are disjoint, as are their two far negative seventeens. The charge-four field
\[
 g=b+b'-D_P,\qquad D_P=(3I-A_G)(e_p+e_q)
\]
is a genuine unit452. Its positive sites are exactly the common private zero four-set at \(p\). Its negative sites are \(P\), the eight common private negatives at \(p\), the four common private negatives at \(q\), and all 34 moving far negatives. Both common hats are zero. All other entries are zero. These assertions come directly from \(D_P=3\) on \(P\), \(-2\) on the common hats, \(-1\) on the private wings and zero on the far layer. The positive set is independent by the no026 positive-link condition (a positive-zero-zero triangle would give 026), so this produces a specific positive-independent 452 with a negative point \(p\) seeing all four positives and another negative point \(q\) missing all four. This endpoint transport is not asserted injective and does not bound complete same-positive fibers.

## Ten-to-one endpoint price

Assume here the graph has no true 018, 024, 026, 121 or 230. The preceding endpoint map to a genuine 452 has at most ten unordered preimages per physical field \(g\). The only inputs counted are the two 337s with common positive pair, a common closed positive star, and exchange 21. No rank or negative-triangle condition is used.

Indeed the positive four-set of \(g\) identifies \(p\): it is adjacent to all four, while distinct vertices share at most two neighbors. Its two zero neighbors are the common hats \(H\). The unique common neighbor of \(H\) other than \(p\) identifies \(q\). Thus \(P\) and \(b+b'=g+D_P\) are recovered. The positions on which a candidate pair differs are the same set \(D\) of 42 sites: the eight zero private positions at \(q\) in \(g\) and its 34 far negative positions. On each position one input is negative, the other zero. Every unordered decomposition gives a vector \(\pm\delta\), where \(\delta=b-b'\) has entries \(\pm1\) on \(D\) and is zero elsewhere.

For two distinct unordered decompositions, choose representatives \(b_i,b_j\) and let \(s\) be their one-sided exchange. Both \(s\) and \(21-s\) are exchanges of distinct same-positive 337s. Both are at least seven by the neutral unit floor. Exchanges seven and eight give true 121 and 230, respectively, by the [common-pair midpoint theorem](2026-12-20-conway-337-common-pair-midpoint/README.md); nine, twelve and thirteen directly give true 018, 024 and 026. Thus \(s\in\{10,11\}\) and the corresponding vectors have inner product \(42-4s=\pm2\).

Let \(M=A_G[D]\). Each vector \(\delta\) lies in \(\ker(M+4I_D)\). For either signed side, let \(B\) be the eight old private negatives at \(q\), \(F\) the 17 old far negatives, and \(B_0\) the four fixed sites of \(B\). The edge ledger in the [companion-forest proof](2026-12-20-conway-337-colored-paths/README.md) gives \(e(B)+e(B,F)+e(F)=(1+r_B)+(14-r_B-g_K)+(g_K+1)=16\), where \(r_B\) counts cap-to-private-zero edges on that wing and \(g_K\) is the number of edges in the corresponding near graph. Each \(B_0\) site has full negative degree three, of which at most two can be outside \(B\cup F\): all the other possible negative neighbors are private negatives of \(p\) or common hats, and each is a common neighbor with \(p\). Deleting the four sites of \(B_0\) therefore deletes at least two edges. The two signed induced edge counts are the same number \(e\le14\) by the row equation, with \(84+2e\) cross edges. Consequently \(\operatorname{tr}M^2=2(84+4e)\le280\).

The Perron eigenvalue of the nonnegative matrix \(M\) is at most \(17/2\). Give weight \(6/5\) to the eight private near sites and \(1\) to the 34 far sites. A near site has at most one near neighbor, by the matching on the link of \(q\), and has total degree at most ten in \(D\) (same-side degree at most three; cross degree is four more). Its weighted row ratio is at most \((9+6/5)/(6/5)=17/2\). A far site has at most two near neighbors, by codegree with \(q\), and has total degree at most eight in \(D\) (its same-side degree is at most two by the companion-forest theorem). Its ratio is at most \(8+2/5<17/2\). The positive vector bound on the Perron eigenvalue now applies.

Write \(k=\dim\ker(M+4I_D)\), \(m=42-k\), and let \(\mu_1,\ldots,\mu_m\) be the remaining eigenvalues. Then \(\sum_i\mu_i=4k\), so Cauchy gives \(672k/(42-k)\le\operatorname{tr}M^2\le280\) and \(k\le12\). Put \(a=4k/m\) and \(x_i=\mu_i-a\). We have \(\sum_i x_i=0\), \(\sum_i x_i^2\le280-16k-ma^2\), and \(x_i^3\le(17/2-a)x_i^2\). Hence
\[
 \sum_i\mu_i^3\le ma^3+(17/2+2a)(280-16k-ma^2).
\]
For \(k=11\) and \(12\) this last expression is respectively \(537916/961\) and \(6348/25\), strictly less than \(64k\) in each case. This would make \(\operatorname{tr}M^3<0\), impossible for an adjacency matrix. Therefore \(k\le10\).

If eleven distinct unordered decompositions existed, their signed vectors would have Gram matrix with diagonal 42 and off-diagonal entries of absolute value 2, hence strictly diagonally dominant and nonsingular. That would give eleven independent vectors in a space of dimension at most ten, a contradiction.
