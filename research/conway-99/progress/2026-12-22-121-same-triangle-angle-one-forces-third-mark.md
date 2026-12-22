# Same-triangle 121 main edges, acute centered angle one and a common dark site

Let cu,cv be distinct edges on one host triangle carrying true norm-21 charge-one fields. Work under absence of signed-unit 018,024,026,228,230. Put P,R for their centered differences, each square48, and X,Y for their dark alternating six-cycles. Use the published shared-main-vertex theorem |X∩Y|≤2, as well as the common-sign and |δ|≤4 result for δ=P·R/4 in the same-triangle physical price proof. Suppose the intersection is not empty and |δ|=1. Orient the centers so P·R=4, then choose the signs of both so one selected common dark z has P(z)=R(z)=+2. At every common dark z' the two centers align, by the signed shared-dark condition. No rank assumption is used.

The genuine ordinary field U=(d_u+d_v+P+R)/2 is of charge one and square35. Integrality also follows directly from adding the two ordinary oriented 121 fields and subtracting d_c. At u and v it is +1 and at c it is −1. On the private neighbors of c it is (P+R)/2; on each of the private groups of u,v it lies in {0,−1}; in the 60 triangle-exterior stations it is the half-sum of the two centered dark cycles. Thus U has doubles only at the one or two common darks. Moreover **z is adjacent to no positive single of U**: the two main roots u,v miss it; at a c-private positive single both centered signs would be +1, whereas a private neighbor of a positive dark has the opposite sign; and a triangle-exterior positive single is a same-sign dark of one of the two fields, none adjacent to z in its corresponding alternating C6.

The genuine neutral field U−d_z has norm26 and is −1 at z. It acquires no positive doubles by the preceding observation. If z is the only common dark it is a true forbidden 026. If a second common z' is negative and adjacent to z then its double −2 also reduces to −1, again pure 026. If z' is positive then z' is not adjacent to z (same dark sign). A second subtraction at z' gives a charge −1 field of norm21. Its negative is a true 121 by the charge-one floor and purity lemma, but the adjacent u,v are now both negative (both blind to z,z'), impossible since a true 121's negative shore is independent. Thus the only possibility is another negative common dark z' nonadjacent to z. Opposite-sign nonneighbors on an alternating induced C6 are its two antipodes, in both cycles.

Finally f=U−d_z+d_z' has charge one and norm21, hence is an actual true 121. It is +1 on adjacent u,v, consequently uv is its unique positive main edge. With T=d_u+d_v−2f as centered direction, the three marked edges cu,cv,uv satisfy
  P+R+T=2(d_z−d_z'),
and all three centers are +2 at z, −2 at z'. Their squared norms are 48, and each pair product is 4. Each pair has exactly these same two common darks. The twelve remaining dark sites (four per field) are distinct. The triangles with a single common dark at angle one, or with a non-antipodal common pair, have therefore been excluded. This does not by itself rule out the three-field configuration or any disjoint-dark angle-one case.

## Geometry of the ensuing finite target
For each of c,u,v the restricted triangle-private signatures of its two active centers have values ±1 on six link mate pairs, reversed within each pair. Its third center has zero there. On that link the relation forces the two tip parents of z and the two tip parents of z' to be exactly mates, because these four entries are ±2. They are on two different mate axes. Over all three host roots, z and z' therefore have six distinct private neighbors each and six distinct intermediate dark neighbors each. The last two neighbors of each must be their same two common neighbors (the SRG law), and these are far from the triangle and dark for none of the three fields. For clarity: no private can see both z and z' because it is active in two of the marks and has a unique dark neighbor in each. No moving dark can see both antipodal darks inside its own induced cycle.

To enumerate initial centered directions, take the canonical 15+84 rooted-star construction used in the independent full 121 endpoint certificate. Label u and v as the two tips of axis zero about c. Three representatives for P suffice up to relabeling: its two signed matchings on the six remaining axes have 3,1,0 common matching edges. For each, generate all 7200 unoriented R vectors about cv and canonicalize by P's stabilizer (without swapping u and v). Retain exactly |X∩Y|=2, |P·R|=4, with the two common sites of opposite signs within each mark and their signs aligned after orienting δ=+1. The counts by the three P representatives are 2,3,0 orbits and 12,4,0 original R's. Representatives (zero-based R generation within fields(1)): (0,723),(0,726),(1,3376),(1,3377),(1,3407). These are five necessary initial templates, not five physical graphs. The five-template enumeration is appended below.

Independent replay passed with 2/3/0 normalized orbits and 12/4/0 underlying directions, as stated. To replay, extract `cover.py` from the base64 tar archive in the [published common-endpoint proof](https://github.com/mxym/math/blob/c10529570da68fc435aebf301e8dd86ae82869b0/research/conway-99/progress/2026-12-22-121-common-endpoint-dark-intersection-two.md) (archive SHA-256 d4c2431ac13e4e92856366c89de4a82577e86be20c1f6c308284b1a722121f9d). Save this code alongside it and run with Python and NumPy/SciPy. No five-template extension elimination is yet claimed.

```python
import sys,itertools as it,numpy as np,collections
# Run next to cover.py from the common-endpoint archive at c10529570da68fc435aebf301e8dd86ae82869b0.
from cover import fields,first,to,stabilizer
vec=[];which={}
for y,m in fields(1):v=np.asarray(y,dtype=np.int8);which[v.tobytes()]=len(vec);vec.append(v)
Y=np.asarray(vec); del vec
for t in range(3):
 x=to(first(t)[0]);seen=set();pp,ut=stabilizer(t);out=collections.Counter();keep=[]
 for i,y in enumerate(Y):
  if i in seen:continue
  orb=set()
  for perm in pp:
   w=y[perm];w=w*int(w[3]);orb.add(which[w.tobytes()])
  seen.update(orb)
  h=np.flatnonzero((abs(x)==2)&(abs(y)==2))
  if len(h)!=2:continue
  ctx=int(x@y)
  if abs(ctx)!=4:continue
  yy=y if ctx==4 else -y
  if not np.all(x[h]==yy[h]) or x[h[0]]==x[h[1]]:continue
  key=(len(orb),tuple(x[h]));out[key]+=1;keep.append((i,tuple(h),int(np.sign(ctx))))
 assert [k[0] for k in keep] == [[723,726],[3376,3377,3407],[]][t]
 assert sum(k[0]*v for k,v in out.items())==[12,4,0][t]
 print(t,len(keep),sum(k[0]*v for k,v in out.items()),list(out.items()),keep[:5])

```
