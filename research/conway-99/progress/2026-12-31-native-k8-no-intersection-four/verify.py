from itertools import combinations, permutations, product
from collections import Counter
from pathlib import Path
import json,sys
atlas=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-30-native-short-word-planes'/'prices.json'
g=(2<<64)+11152808977013861022
panels=[4095^s for s in [15,240,3840]]
def ed(g,i,j):
 i,j=sorted((i,j));return (g>>(j*(j-1)//2+i))&1
def tri(g,m):
 return sum(all(ed(g,u,v)for u,v in combinations(ids,2))for ids in combinations([i for i in range(12)if m>>i&1],3))
G=[(int(s.split()[0])<<64)+int(s.split()[1])for s,z in json.loads(atlas.read_text())['444'].items()if z is None]
assert len(G)==15 and [f for f in G if any(tri(f,m)>0 for m in panels)]==[g] and all(tri(g,m)==8 for m in panels)
K0={0:14,255:1,**{1<<i|16<<j:7 for i in range(4)for j in range(4)if i!=j}}
K1={0:17,**{1<<i|16<<j:(1 if i==j else 6)for i in range(4)for j in range(4)},**{a|16*(15^a):1 for a in range(16)if a.bit_count()==2}}
def iso(m):
 idx=[i for i in range(12)if m>>i&1];out=set()
 for p in permutations(idx):
  if all(ed(g,p[i],p[j])==(i//4==j//4 or j==i+4) for i,j in combinations(range(8),2)):
   for Q in (K0,K1):out.add(tuple(sorted((sum(1<<p[i]for i in range(8)if k>>i&1),n)for k,n in Q.items())))
 assert len(out)==2;return sorted(out)
def proj(q,m):
 s=Counter()
 for k,n in q:s[k&m]+=n
 return s
A=[q for q in product(*map(iso,panels))if all(proj(q[i],panels[i]&panels[j])==proj(q[j],panels[i]&panels[j])for i,j in combinations(range(3),2))]
assert len(A)==2
def masks(q):
 return [b for b in range(4096)if all(b&m in dict(v)for m,v in zip(panels,q))]
B=masks(A[0]);assert len(B)==24 and all(dict(s)[m]==1 for s,m in zip(A[0],panels))
assert [b for b in B if b&panels[0]==panels[0]]==[4095]
assert all(sum(ed(g,i,j)for j in range(12)if i!=j)==6 for i in range(12))
assert (12*7)**2>28*12*(22-5*6+4*5)
B=masks(A[1]);D=dict(zip(panels,map(dict,A[1])));assert len(B)==51
x,y=821,3274
assert x^y==4095 and x.bit_count()==y.bit_count()==6
for b in [x,y]:
 m=panels[0];a=b&m
 assert D[m][a]==1 and [u for u in B if u&m==a]==[b]
 assert all(u.bit_count()>=3 for u in B if u!=0 and not(u&b))
terms=[(4080,i,1)for i in (1360,1440,2640,2720)]+[(255,0,1)]+[(4080,i,-1)for i in (1536,2304)]+[(3855,i,-1)for i in (1280,2560)]
assert sum(D[m][a]*sg for m,a,sg in terms)==7
assert all(sum(sg*(b&m==a)for m,a,sg in terms)>=int(b==0)for b in B)
assert 2*(14-(4*6)//3)-7==5>2
print('PASS 15 -> one K chart; eight panel combinations -> two compatible populations; 24 / 51 masks; complementary roots, <=7 blind, >=5 shared neighbors.')

