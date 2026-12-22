# Active-end 121 compatibility: four shared dark sites are impossible

Research progress, 2026-12-22. Zhang, Yongxian.

The following new rank-free proof requires only absence of genuine 018: when two primary edges through the same active vertex lie on distinct mate axes, their dark cycles intersect in at most three physical sites. This is a compatibility exclusion, not a proof of impossibility of five active edges. The companion coordinate system is [here](https://github.com/mxym/math/blob/0450af111680dc4a80862cd2d45038713a9a7c51/research/conway-99/progress/2026-12-22-020-at-least5922-and-active121-coordinates.md).

# Two 121 main edges through one active vertex, on distinct axes, cannot share four darks if 018 is absent

Assume a hypothetical Conway graph without a true neutral unit norm-18 field. Use the active-end coordinates of the sibling note. Fix two 121 main edges c u and c v whose other endpoints lie on different c-mate axes, and independently reverse the two fields so their signs at the other active tip are both −1. Let D_i and D_j denote their unsigned dark six-cycles. They are perfect matchings of the twelve c-tips off their own axis. At most four dark cells may be shared: the two distinct D_i edges meeting the two tips of the v-axis cannot occur in D_j.

Suppose four cells are shared. Each of the two fields has exactly two positive and two negative darks among these four, since the two darks meeting the other axis have opposite signs. Let r be signed agreements minus disagreements on the four; thus r∈{−4,0,4}. Of the ten tips on the five other axes, eight are used by these shared cells. The only remaining tips α and β are the tips meeting the darks through u or v and their mates. On the shared cells the c-tip signs agree precisely when the dark signs agree; hence exactly 4+r of the eight used tips have common signs. If g of the five axes agree in sign, then 2g is the total agreement count. It follows that either α and β both disagree, with (g,m)=((4+r)/2,0), or both agree, with (g,m)=((6+r)/2,2). Here m is the multiplicity of agreeing axes at the two partner tips through the other active ends, as in the coordinate proof.

Form the genuine lattice vectors a=f_i+f_j−d_c, b=f_i−f_j+d_v−d_u. Their charges are 1 and 0, and their norms A=23+2w, C=34−2w where w=g+m+r. The only doubles of a are shared like-signed darks and those of b are shared opposite-signed darks. Both signs of each kind occur if r=0 (two balanced size-two positive subsets on a four-set crossing in one point). At c, a(c)=−1; its negative neighbors in N(c) are precisely one per agreeing passive axis, hence g.

* r=4: w=8 or 11. The neutral b is unit with norm 18 or 12; the former is absent and the latter falls below the nonzero neutral minimum 14.
* r=−4: w=−4 or −1. The charge-one a is unit with norm 15 or 21. The former violates the charge-one floor 21. In the latter case g=1, so its negative c has a negative neighbor, contrary to independence of the negative shore in every true 121.
* r=0: w=2 or 5. In the former A=27 with a positive double. At its doubled site p, a−d_p has charge zero and norm 27+23−2(14+2)=18. A neutral norm-18 field must be unit: any double, after sign reversal if needed, would shift to a charge-one field of norm at most 13. In the latter C=24, but b has a double; a neutral norm-24 field with a double would shift to charge one of norm at most 19, again below 21.

All cases are impossible. Therefore |D_i∩D_j|≤3. No assumption about finite-field rank, 026, 024, 228, 230, or matrix-strip search is used. The one hypothesis needed by this proof is no true 018. The three-first-orbit standard-library control evaluates 3×12×7200 labelled second fields, tests all 168 maximum-overlap pairs, visits all six formal branches, and reconstructs A,C from the literal 99-coordinate fields. Outputs below. The 168 are counts relative to three first representatives, not graph-wide counts. This excludes an entire compatibility pattern, not five active primary edges or the graph.

source 0 ordered other axes (12 times 7200) 96 four-overlap table [((-4, 0, 0), 12), ((-4, 1, 2), 12), ((0, 2, 0), 24), ((0, 3, 2), 24), ((4, 4, 0), 12), ((4, 5, 2), 12)]
source 1 ordered other axes (12 times 7200) 48 four-overlap table [((-4, 0, 0), 12), ((-4, 1, 2), 4), ((0, 2, 0), 8), ((0, 3, 2), 8), ((4, 4, 0), 4), ((4, 5, 2), 12)]
source 2 ordered other axes (12 times 7200) 24 four-overlap table [((-4, 0, 0), 12), ((4, 5, 2), 12)]
PASS all six formal cases; none physically realizes a no018 graph


## Standard library control, independently replayed

```python
# 99 = c,14 tips,84 distinct off-axis pairs. Pure Python source and controls.
import itertools as it,collections,sys
U=range(14);S=[(a,b)for a,b in it.combinations(U,2)if a//2!=b//2];PI={e:i+15 for i,e in enumerate(S)}
def match(t):
 if not t:yield ();return
 for j in range(1,len(t)):
  for p in match(t[1:j]+t[j+1:]):yield((t[0],t[j]),)+p
def make(u,flags,m,n):
 # flags[h]=sign at tip 2h. Zero on active axis.
 H=u//2;J=[h for h in range(7)if h!=H];c=[0]*99;T=[2*h for h in J];s=[0]*14
 for h in J:s[2*h]=flags[h];s[2*h+1]=-flags[h]
 c[1:15]=s
 pin=lambda a,b:PI[min(a,b),max(a,b)]
 for t in U:
  if t//2!=H:c[pin(u,t)]=-s[t]
 for k,M in ((1,m),(-1,n)):
  for a,b in M:
   ta=2*a+int(flags[a]!=k);tb=2*b+int(flags[b]!=k)
   c[pin(ta,tb)]=-2*k
 return tuple(c)
def fields(u):
 J=[h for h in range(7)if h!=u//2];mats=list(match(J));assert len(mats)==15
 for sgn in it.product((1,-1),repeat=5):
  flags=[0]*7
  for h,s in zip(J,(1,)+sgn):flags[h]=s
  for m,n in it.product(mats,repeat=2):yield make(u,flags,m,n),(u,tuple(flags),m,n)
def first(t):
 flags=(0,1,1,1,1,1,1);m=((1,2),(3,4),(5,6));n=[m,((1,2),(3,5),(4,6)),((1,3),(2,5),(4,6))][t]
 return make(0,flags,m,n),(0,flags,m,n)
def gram(c,d):return sum(a*b for a,b in zip(c,d))
def near_checks(x,u):
 assert len(x)==99 and gram(x,x)==48 and sum(x)==0 and x[0]==x[1+u]==x[1+(u^1)]==0
 assert all(x[1+t]+x[1+(t^1)]==0 for t in U)
 assert all(sum(x[i]for e,i in PI.items()if t in e)==-3*x[1+t]for t in U)
 d=[e for e,i in PI.items()if abs(x[i])==2];assert len(d)==6
 assert sorted(a for e in d for a in e)==[t for t in U if t//2!=u//2]
 for e in d:assert x[PI[e]]==-2*x[1+e[0]]==-2*x[1+e[1]]
def controls():
 for t in range(3):near_checks(first(t)[0],0)
 for u in [0,1,2]:
  xs=set();ct=collections.Counter()
  for x,(v,s,m,n)in fields(u):
   near_checks(x,u);assert x not in xs;xs.add(x);ct[len(set(m)&set(n))]+=1
  assert len(xs)==7200 and ct=={3:480,1:2880,0:3840},ct
  print('orientation',u,'canonical rays',len(xs),'per-first-type',sorted(ct.items()))

def orientfour():
 from collections import Counter
 hc=Counter()
 for t in range(3):
  x1,_=first(t);d1=frozenset(i for i in range(15,99)if abs(x1[i])==2)
  H=Counter()
  for u in range(2,14): # different active axis from 0
   for x2,_ in fields(u):
    d2=frozenset(i for i in range(15,99)if abs(x2[i])==2);k=len(d1&d2)
    assert k<=4
    if k!=4:continue
    j=-x2[1];i=-x1[1+u];x=[i*a for a in x1];y=[j*a for a in x2]
    G={h for h in range(7)if h not in (0,u//2) and x[2*h+1]==y[2*h+1]};g=len(G)
    m=0
    for a,z in ((d1,u),(d2,0)):
     ds=[S[k-15]for k in a if z in S[k-15]];assert len(ds)==1
     m+=((ds[0][0]if ds[0][1]==z else ds[0][1])//2 in G)
    r=sum(x[s]*y[s]//4 for s in d1&d2)
    def dt(h):
     return [-1]+[(3 if c==h else -int(c==h^1))for c in U]+[-int(h in e)for e in S]
    d,u2=dt(0),dt(u)
    a=[(l+n+z+h)//2 for l,n,z,h in zip(d,u2,x,y)]
    b=[(n-l+z-h)//2 for l,n,z,h in zip(d,u2,x,y)]
    assert sum(a)==-11 and sum(b)==0
    w=g+m+r
    assert gram(a,a)==23+2*w and gram(b,b)==34-2*w
    assert (g,m)in((2+r//2,0),(3+r//2,2))
    if r==4:assert max(map(abs,b))==1 and gram(b,b)in(18,12)
    elif r==-4:
     assert max(map(abs,a))==1 and gram(a,a)in(15,21)
     if gram(a,a)==21:assert a[0]==-1 and a[1:15].count(-1)==1
    else:
     assert r==0 and min(a)==min(b)==-2 and max(a)==max(b)==2
     assert (gram(a,a),gram(b,b))in((27,30),(33,24))
    H[r,g,m]+=1
  print('source',t,'ordered other axes (12 times 7200)',sum(H.values()),'four-overlap table',sorted(H.items()),flush=True)
  hc.update(H)
 assert len(hc)==6
 print('PASS all six formal cases; none physically realizes a no018 graph')
if __name__=='__main__':orientfour()

```
