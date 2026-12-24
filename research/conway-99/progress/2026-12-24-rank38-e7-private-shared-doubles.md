# Private stations of a real 022: at most ten 018 splits per station

Zhang, Yongxian. In rank 38 with \(G_{016}=G_{026}=0\), let \(L=G_{022}/2\) be the number of true unoriented 022 lines. In the conventions of the [native complement price](https://github.com/mxym/math/commit/3745e5ba330f97948b0b09b3794baec0845578c1) one has
\[
 7E_7+6D_0^U\le770L,\qquad
 84U_0+77\,\#\{\textrm{odd 022 clusters}\}+10D_0^U\le8470L .
\]
In particular \(E_7\le110L\), so the [real rank-44 inequality](https://github.com/mxym/math/commit/7dea2dfa736d5746be014ab75288f67fe167da57) is usable with an arbitrary rather than identically zero 022 stock. Also \(U_0\le605L/6\). Both rows charge the same real private occurrences.

Fix an actual unoriented 022, choose its sign \(q\), and write every 018 split as \(q/2\pm w\). The 22 singleton entries of \(q\) use half-unit entries of \(w\); the remaining squared norm \(25/2-22/4=7\) consists of seven signed units on its 77 zero sites. For every fixed zero site \(z\) choose the sign of each participating \(w_i\) to make its private unit \(w_i(z)=+1\). For distinct splits the products \(11/2\pm w_i\cdot w_j\) of true 018s show \(w_i\cdot w_j\in\{\pm3/2,\pm5/2,\pm7/2\}\) (absolute bound nine, five excluded). The sum \(w_i+w_j\) is an integer field with a double \(+2\) at \(z\); it cannot have norm 18, 20 or 22, which are unit-only. Therefore \emph{only the positive choices} \(3/2,5/2,7/2\) occur. In \(q^\perp\) of the original F7 six-space the oriented \(w_i\)'s have norm 2, and their mutually distinct residues have off-diagonal products \(5,6,0\) respectively (an equal oriented residue would have product 2). A triangle of zero products would give three true \(q/2+w_i\) with all real products nine, impossible by the [all-rank no-A3 theorem](https://github.com/mxym/math/commit/425a2f87682fcbc846af7e9514f94cea7c994593).

**Finite verification.** The six-space has square determinant; \(q\) has norm \(22=1\bmod7\), so its complement is the standard five-dimensional dot-product space. Enumerate its 2450 oriented vectors of norm two. Fix the first vector by the orthogonal group. There are four possible ordered pair classes: inner products zero, five with independent residues, six, or genuinely opposite vectors (product five). In the independent case equality of the two-by-two Grams defines an isometry of ordered two-point spans, which Witt extension permits even for the product-five degenerate plane. The opposite pair has its own separate case. Generate every point compatible with the fixed pair; their numbers are 420,434,469,336. The integer bitset search imposes all product restrictions and deletes any candidate completing a triangle of zero products, including triangles with the fixed pair. The greedy coloring at each node partitions that candidate graph into independent sets, hence bounds possible clique extensions without discarding a fit. Every signed choice is covered, not just its projective line. The three independent-pair roots have no 11-point completion (131703,135736,161963 nodes), and the antipodal root has no eight (22162 nodes). Thus at most ten actual sources occur at \(z\), at most seven if an antipodal pair occurs.

If there are two antipodal pairs, the four members of the pairs are distinct. Every third vector must be orthogonal to both members of an antipodal pair, because \(\{0,5,6\}\cap-\{0,5,6\}=\{0\}\). In particular vectors from the two different pairs are orthogonal; a fifth would form a forbidden zero triangle. Thus with two antipodal pairs exactly four vectors occur, and three pairs are impossible. Write \(m_z,d_z\) for local sources and unoriented antipodal pairs. In all cases \(m_z+3d_z\le10\).

Sum over all \(q,z\). The first term counts every true angle-seven pair seven times. An antipodal pair in the chosen positive-at-\(z\) convention has native norm-28 sum \(h=w_i+w_j\) with double at \(z\); its product must be \(3/2\) by its original residue. The other axis \(w_i-w_j\) is a true 022. Conversely each doubled station of a **native complementary** box yields this pair on each of its two distinct 022 axes, and once on each: orient the two private half-differences at that site, which makes both signs positive. Therefore \(\sum d_z=2D_0^U\) with neither an extra orientation factor nor a contribution from native mixed boxes. The 77 zero stations per axis yield the first claim. Substituting into \(12U_0+11\,\#\mathrm{odd}\le11E_7+8D_0^U\) gives the second one; the coefficient on the remaining doubled use is \(11\cdot6-7\cdot8=10\). This is a genuine shelf constraint, not full nonexistence.


## Exact standard-library verifier

```python

from itertools import product,combinations
from collections import Counter
def dp(x,y):return sum(a*b for a,b in zip(x,y))%7
P=[x for x in product(range(7),repeat=5)if dp(x,x)==2];x=P[0]
def generate(frame):
 V=[v for v in P if all(dp(v,x)in(0,5,6)for x in frame) and not any(dp(u,v)==dp(w,v)==dp(u,w)==0 for u,w in combinations(frame,2))]
 nb=[0]*len(V);zero=[0]*len(V);zf=[sum(1<<k for k,x in enumerate(frame)if dp(x,v)==0)for v in V]
 for j,v in enumerate(V):
  for k in range(j):
   h=dp(v,V[k]); 
   if h in(5,6) or h==0 and not zf[j]&zf[k]:
    nb[j]|=1<<k;nb[k]|=1<<j
    if not h:zero[j]|=1<<k;zero[k]|=1<<j
 return V,nb,zero
def test(frame,cap):
 V,A,Z=generate(frame);n=len(V);ns=0
 perm=sorted(range(n),key=lambda i:A[i].bit_count()) # color from low vertex labels
 def permut(a):return [sum(1<<j for j,b in enumerate(perm)if x>>b&1)for x in [a[i]for i in perm]]
 A,Z=permut(A),permut(Z)
 def loop(l,S,C):
  nonlocal ns
  ns+=1
  if l>=cap:return True
  if l+C.bit_count()<cap:return False
  rem=C;order=[];bounds=[];c=0
  while rem:
   c+=1;sl=rem
   while sl:
    j=sl&-sl;v=j.bit_length()-1;sl^=j;rem^=j;sl&=~A[v];order.append(v);bounds.append(c)
  for v,c in zip(reversed(order),reversed(bounds)):
   if l+c<cap:return False
   X=C&A[v];wat=S&Z[v]
   while wat:
    b=wat&-wat;wat-=b;X&=~Z[b.bit_length()-1]
   if loop(l+1,S|1<<v,X):return True
   C^=1<<v
  return False
 v=loop(len(frame),0,(1<<n)-1);return(len(V),ns,v)
P0=tuple(-p%7 for p in x)

def replayer():
 out=[]
 for obj in [0,5,6,'opp']:
  y=P0 if obj=='opp'else next(y for y in P if y!=P0 and dp(x,y)==obj)
  z=test([x,y],11 if obj!='opp' else 8)
  assert z[-1] is False;out.append(z[:2])
 assert len(P)==2450 and out==[(420,131703),(434,135736),(469,161963),(336,22162)]
 print('PASS four complete private-root Gram orbits, no 11; antipodal root no 8',out)
replayer()
from fractions import Fraction as F
assert F(8470,84)==F(605,6)
assert 11*770==8470 and 11*6-7*8==10

```
