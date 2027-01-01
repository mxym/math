from itertools import product,combinations
from pathlib import Path
import json,runpy
p=Path(__file__).resolve().parent;z=runpy.run_path(str(p/'local.py'))
pairs=list(product((0,2,4),(1,3,5)))
def gfor(L):
 g=[0]*18
 for i in range(6):
  for a,b in [(i,(i+1)%6),(i,6+2*i),(i,7+2*i),(6+2*i,7+2*i)]:z['adds'](g,a,b)
 for (i,j),h in zip(pairs,L):
  for a,b in product(range(2),repeat=2):
   if h>>(2*a+b)&1:z['adds'](g,6+2*i+a,6+2*j+b)
 return g
def orbit(L):
 for sign,t in product((1,-1),range(6)):
  perm=[(sign*i+t)%6 for i in range(6)]
  for f in range(64):
   w=[0]*9
   for (i,j),h in zip(pairs,L):
    u,v=perm[i],perm[j];r=f>>i&1;s=f>>j&1
    for a,b in product(range(2),repeat=2):
     if not h>>(2*a+b)&1:continue
     c,d=(a^r,b^s)if u%2==0 else (b^s,a^r)
     w[pairs.index((u,v)if u%2==0 else(v,u))]|=1<<(2*c+d)
   yield tuple(w)
tot=0;S=set();claims=json.loads((p/'eight.json').read_text());closed=0;minmargin=None
for j in [-1]+[k for k,(a,b)in enumerate(pairs)if (a-b)%6!=3]:
 for L in product(*[(1,2,4,8)if k==j else(6,9) for k in range(9)]):
  tot+=1;g=gfor(L)
  if all((g[a]&g[b]).bit_count()+(g[a]>>b&1)<=2 for a,b in combinations(range(18),2)):S.add(L)
U=set()
for L,pr in claims:
 L=tuple(L);O=set(orbit(L));assert O<=S and not O&U;U|=O
 g=gfor(L);e,D,Y,C=z['ext'](g);b,T=z['system'](g,e,D,Y,C);v=[0]*len(b)
 for j,w in pr:assert not v[j] and w and isinstance(w,int);v[j]=w
 margin=-sum(x*y for x,y in zip(v,b));assert margin>0 and all(sum(v[j]*w for j,w in c)>=0 for c in T)
 minmargin=margin if minmargin is None else min(margin,minmargin);closed+=len(T)
 print('orbit',L,len(O),'exact columns',len(T),'margin',margin)
assert S==U and tot==6656 and len(claims)==8
# Every orientation with at least two partial side pairs costs at least seven;
# only two distinct edges with a common endpoint achieve seven or fewer.
adj=[h for h in pairs if (h[0]-h[1])%6!=3];stats={}
for h in range(64):
 P=[adj[i] for i in range(6) if h>>i&1]
 if len(P)<2:continue
 m=[sum(x in e for e in P) for x in range(6)]
 c=sum((0,2,3)[v]for v in m);assert c>=7
 if c==7:assert len(P)==2 and sorted(m)==[0,0,0,1,1,2] and len(set(P[0])&set(P[1]))==1
 stats[c]=stats.get(c,0)+1
print('PASS declared 0/1-partial tables/labeled codegree-legal/8 orbits/columns/min margin:',tot,len(S),len(claims),closed,minmargin,'; remaining cost table',stats)

