# The 7+7 complement of the mixed 028 boxes is jointly paid by real 022 pairs

Zhang, Yongxian. In the rank-38 face \(G_{016}=G_{026}=0\), let \(U_0,U_1\) count the 7+7 pairs of different splits at native and nonnative 028 axes, respectively. Use the [same sign and unordered conventions as the physical 6+8 boxes](https://github.com/mxym/math/commit/8f7b2863ca716b0e7acec7b99475dd96496e2a73). If \(n\) is the number of true splits at one axis and \(t,u\) are its two counts, then \(t+u=\binom n2\). Unlike \(T_0,T_1\), these \(U\)'s charge two different **actual norm-22** axes rather than 020 and 024.

Indeed, for half-differences \(g_i,g_j\) of a 7+7 pair, \(g_i\cdot g_j=0\), so \(q=g_i+g_j\) and \(r=g_i-g_j\) are integral signed-unit norm-22 fields, real-orthogonal to each other and to \(h\). They are distinct up to sign. Conversely the four corners are \((h\pm q\pm r)/2\). Fixed unoriented \(q,r\) can support at most one unoriented \(h\): if another \(h'\ne\pm h\) worked, every corner in its family would be distinct and nonantipodal to every corner in the first by projection onto \(\langle q,r\rangle^\perp\). Their mutual products include \((h\cdot h')/4\pm11\), impossible by the complete distinct-018 product bound ten. Fixing the sign choices gives back the two \(h\)-splits uniquely. This argument respects the interchange of the two new axes. Thus
\[
 U_0+U_1\ \le\ \#\{\text{unoriented, unordered, real-orthogonal 022 pairs}\}
 \ \le\ \binom{G_{022}/2}{2}.
\]
One may strengthen the last bound to the complete balanced six-partite graph on \(G_{022}/2\) vertices: a clique of pairwise real-orthogonal 022s has at most six vertices, since their original residues of norm \(22=1\bmod7\) are linearly independent in dimension six. The ordinary Turán bound applies also when different real fields have the same projective residue. This is a *single shared stock*; the same pair cannot support both types.

**Sector-demand consequence.** In the [mean-angle-four rows](https://github.com/mxym/math/commit/8f7b2863ca716b0e7acec7b99475dd96496e2a73) put \(K=(3G_{028}+297C_{028})/4300\). From [seven splits on every 028](https://github.com/mxym/math/commit/eba42de4cd9d88a7ff16f090424641a4cbaa5ecd) we have \((n-6)_+\le\binom n2/21\) and \((n-3)_+\le\binom n2/5\). The first is applied only to native axes seen by 400 eligible \(H\) per split, the second only to nonnative axes seen by eight; the common divisor is 17200. Consequently the mean is bounded above by
\[
 K+\min\{C_{028}/86,\ T_0/86,\ (T_0+U_0)/903\}
   +\min\{T_1/4300,\ (T_1+U_1)/10750,\ (G_{028}-C_{028})/1075\}.
\]
The constants independent of \(U\) are the published deletion bound or the direct capacity bounds \(n-6\le1,\ n-3\le4\). The use of a positive part gives a valid relaxed upper bound even when \(n\) is below its baseline. For example on \(G_{022}=0\), any nonnative 028 has at most five splits and at most ten boxes: six or seven would have to use all 15 or 21 pairs as mixed, but their angular maxima are 12 or 15. The bounds with \(U_i=0\) hold without requiring either mixed stock to vanish. For an arbitrary 022 shelf the nonnative angular table also gives \(t\le10+5u/6\) on each axis (and at most twelve mixed boxes on the Fano double-double class). This is separate from the previous 15 cap, not a replacement when weaker.

**A second physical charge on native complements.** Let \(E_7\) be the actual unordered pairs of 018 lines of absolute ordinary inner product seven; such a pair gives exactly one split of an unoriented unit 022. At a fixed sign of a true 022 \(q\), write its summands \(q/2\pm w_i\), so \(w_i^2=25/2\). Group splittings by the unoriented original residue of \(w_i\), orienting each inside a group to a common vector (norm \(25/2\ne0\bmod7\)). Any two such vectors have real product \(-3/2\): the two cross products are \(11/2\pm w_i\cdot w_j\), ordinary integers at most nine, never five or ten. This leaves \(\pm3/2,\pm5/2,\pm7/2\), only \(-3/2\) congruent to \(25/2\bmod7\). A cluster pair therefore supplies the native 028 \(w_i-w_j\) and the signed-unit 022 \(w_i+w_j\). Conversely in any native complement the two splits at either one of its two 022 axes belong to one such common-residue cluster. Hence summing cluster pairs over all \(q\) counts **exactly \(2U_0\)**.

Outside \(q\)'s 22 singletons each \(w_i\) has seven private units. At most two cluster vectors can use a private station and, when two use it, they have opposite signs, since every \(w_i+w_j\) is unit. Put \(d\) for the number of doubled visits to the native 028 axes across pairs of this cluster. Then \(d\) is exactly the number of shared private stations just described. On the singleton sites the cluster sum has squared norm at least \(22/4\) if its size \(k\) is odd. The Gram sum has squared norm \(k(14-3k/2)\); thus
\[
 4d\ge6\binom k2-11k+11[\,k\ \mathrm{odd}\,].
\]
Sum globally. With \(D_0^U=\sum h_{\mathrm{double}}u\) counting native complementary double visits, one obtains
\[
 12U_0+11\,\#\{\text{odd clusters}\}\le 11E_7+8D_0^U,\qquad
 D_0^U+D_0\le126(C_{123}-99).
\]
The last step counts *all* unordered split pairs, mixed or not, at at most 21 per native axis, and uses the exact native one-/two-double normalization \(H_1+2H_2=6(C_{123}-99)\). These rows give shared, not independently reusable, doubled-station supply. They do not settle the whole face.


## Exact arithmetic replay

```python
from fractions import Fraction as F
from math import comb
assert F(400,17200*21)==F(1,903) and F(8,17200*5)==F(1,10750)
assert F(8*4,2*17200)==F(1,1075)
lo=[0,0,0,0,2,4,8,15];hi=[0,0,1,3,6,10,12,15]
for n in range(8):
 assert 21*max(n-6,0)<=comb(n,2) and 5*max(n-3,0)<=comb(n,2)
 for t in range(lo[n],hi[n]+1):
  u=comb(n,2)-t
  assert 6*t<=60+5*u and (u or n<=5)
def mod7(q):return q.numerator*pow(q.denominator,-1,7)%7
assert [i for i in range(-7,8,2) if abs(i) in(3,5,7) and mod7(F(i,2))==mod7(F(25,2))]==[-3]
for k in range(20):assert 3*k*k-14*k==6*comb(k,2)-11*k
print('PASS complement charge, both extension incidence rates, seven-split spectrum and cluster normalizations')

```
