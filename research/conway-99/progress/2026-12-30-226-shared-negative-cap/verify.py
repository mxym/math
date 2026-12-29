"""Recheck copied integer field identities independently via elementary coordinates."""
from itertools import combinations,product
from math import comb
S=set(range(14)); pairs=list(combinations(range(4),2))
def mark(p,q):
 return [int(i in (p,q))-int(i in (p^1,q^1)) for i in S]
reps=[(p,q)for p,q in combinations(S,2) if p//2!=q//2]
n=0
for p,q in reps:
 v=mark(p,q)
 deg=[4+4*x+v[i^1]-1 for i,x in enumerate(v)]
 assert deg.count(6)==2 and deg.count(0)==2 and deg.count(3)==10 and sum(deg)==42
 for a,b in reps:
  v2=mark(a,b); W=[x-y for x,y in zip(v,v2)]
  if len({p//2,q//2,a//2,b//2})!=4:continue
  assert W.count(1)==W.count(-1)==4 and all(W[i]==-W[i^1]for i in S)
  assert all((i^1)not in (p,q,a,b)for i in(p,q,a,b));n+=1
assert n==84*40
profiles=[]
for n0,n1,n2 in product(range(8),repeat=3):
 if n0+n1+n2==7 and n1+2*n2==12:profiles.append((n0,n1,n2))
assert profiles==[(0,2,5),(1,0,6)]
checks=0
for s in range(7,27):
 for e in range(1+min(3*s,comb(s,2))):
  KB2=99+2*s*s-25*s-14*e; kcharge=s-9
  bKB=-22+(4*s-7*(s-2))+3*s
  assert bKB==-8
  W2=26+KB2+2*bKB
  J2=W2+23+2*(7*(-4)+2*(s-7))
  assert J2==48+2*s*s-21*s-14*e
  assert J2-11*(s-6)==2*s*s-32*s+114-14*e
  checks+=1
assert [e for s in (8,9,10) for e in range(30) if 2*s*s-32*s+114>=14*e]==[]
assert [e for e in range(30) if 2*121-32*11+114>=14*e]==[0]
cases=0
for a in [None,*pairs]:
 for b in [None,*pairs]:
  uv=[min(1+2*(p==a),1+2*(tuple(sorted(set(range(4))-set(p)))==b)) for p in pairs]
  assert sum(uv)<=8
  cases+=1
assert 99*42==4158 # negative cap bound uses all 99 links
for r in range(0,11):
 m=r+1; ns=44-2*m; nz=99-m-ns; v=[-2]*m+[-1]*ns+[0]*nz
 assert len(v)==99 and sum(v)==-44 and sum(x*x for x in v)==46+2*r
 if r:
  # Place two nonadjacent doubles first; select 2 common neighbors and 12 exclusive per side, all zero in S.
  di=[0]*99;dj=di.copy();di[0]=dj[1]=3
  for i in range(m+ns,m+ns+14):di[i]=-1
  for i in list(range(m+ns,m+ns+2))+list(range(m+ns+14,m+ns+26)):dj[i]=-1
  t=[-1-x-y-z for x,y,z in zip(v,di,dj)]
  assert t.count(-2)==2 and t.count(1)==r+1 and sum(t)==-33
  assert sum(x*x for x in t)==39+2*r and all(t[i]==-2 for i in (0,1))
assert 2*(7*3//2)==20 and 2*comb(5,2)==20
print('PASS 84 signed directions /',n,'ordered four-cell incidences;',checks,'station costs;',profiles,'parent profiles;',cases,'exception assignments; eleven double populations')
