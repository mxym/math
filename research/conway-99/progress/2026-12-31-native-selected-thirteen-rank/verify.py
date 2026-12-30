"""Selected real rank, from the published 444 catalog. Pure Python."""
from pathlib import Path
from itertools import product,combinations,combinations_with_replacement
from fractions import Fraction as F
from math import lcm
from collections import Counter
import sys,json
P=Path(__file__).resolve().parent
f=Path(sys.argv[1]) if len(sys.argv)>1 else P.parent/'2026-12-30-native-short-word-planes'/'prices.json'
assert len(sys.argv)<=2
def planes(n):
 allow={6,8}|set(range(12,n+1))
 ans=[]
 for x,y,z in combinations_with_replacement(range(n+1),3):
  if x+y+z>n:continue
  w=(x+y,x+z,y+z)
  if set(w)<=allow and w.count(6)<=1 and (x,y,z) not in [(1,5,7),(3,3,5)]:ans.append((x,y,z))
 return ans
for n in range(6,14):
 assert planes(n)==([(4,4,4)]if n>=12 else [])
atlas=json.loads(f.read_bytes())['444'];ids=sorted((int(k.split()[0])<<64)+int(k.split()[1])for k,v in atlas.items()if v is None);assert len(ids)==15
def eliminate(A):
 A=[list(map(F,r))for r in A];i=0;p=[]
 for j in range(len(A[0])):
  h=next((h for h in range(i,len(A))if A[h][j]),None)
  if h is None:continue
  A[i],A[h]=A[h],A[i];v=A[i][j];A[i]=[x/v for x in A[i]]
  for h in range(len(A)):
   if h!=i and A[h][j]:
    a=A[h][j];A[h]=[v-a*w for v,w in zip(A[h],A[i])]
  p.append(j);i+=1
  if i==len(A):break
 return A,p
profiles=Counter();check=Counter()
for g in ids:
 edge=lambda i,j:0 if i==j else(g>>(max(i,j)*(max(i,j)-1)//2+min(i,j)))&1
 groups=[list(i for i in range(12)if i//4!=k)for k in range(3)]
 ne=[sum(edge(i,j)for i,j in combinations(core,2))for core in groups]
 if 0 not in ne:profiles['known nonempty triple ban']+=1;continue
 H=[[18*(i==j)+4-9*edge(i,j)for j in range(12)]for i in range(12)]
 live=all(sum(edge(i,j)for i in core)in(0,8)for core,h in zip(groups,ne)if h==8 for j in range(12)if j not in core)
 if not live:profiles['C exterior']+=1;continue
 _,ix=eliminate(H);rank=len(ix)
 assert rank>=11
 if rank==12:profiles['rank12']+=1;continue
 profiles['rank11']+=1
 iso=[i for i in range(12)if not any(edge(i,j)for j in range(12))]
 assert len(iso)==4
 core=sorted(set(range(12))-set(iso));assert sum(edge(i,j)for i,j in combinations(core,2))==8
 i=core[0];C={i}|{v for v in core if edge(i,v)};C|={w for v in list(C)for w in core if edge(v,w)}
 assert len(C)==4 and all(sum(edge(i,j)for j in C)==2 for i in C)
 U=[r[:] + [int(t==k)for k in range(rank)]for t,r in enumerate([[H[i][j]for j in ix]for i in ix])]
 U, piv=eliminate(U);assert piv==list(range(rank));I=[r[rank:]for r in U]
 L=lcm(*(x.denominator for r in I for x in r));I=[[int(L*x)for x in r]for r in I];omit=list(set(range(12))-set(ix))
 # All 2^12 candidate rows: if the new vector lies in the old span its
 # correlations with omitted coordinates and its squared norm are prescribed.
 valid=[]
 for bv in product((4,-5),repeat=12):
  y=[bv[i]for i in ix];z=[sum(v*b for v,b in zip(r,y))for r in I]
  if sum(v*w for v,w in zip(z,y))!=22*L:continue
  if any(sum(v*H[k][j]for k,v in zip(ix,z))!=L*bv[j]for j in omit):continue
  valid.append(bv)
 assert valid==[tuple(-5 if i in iso else 4 for i in range(12))]
 # 4X = 3*sum(C) - 2*sum(iso), even in raw indicators (sum weights 4).
 c=[3*(i in C)-2*(i in iso)for i in range(12)]
 assert sum(c)==4
 assert all(sum(c[i]*H[i][j]for i in range(12))==4*valid[0][j]for j in range(12))
 assert sum(c[i]*c[j]*H[i][j]for i in range(12)for j in range(12))==16*22
 check[len(valid)]+=1
assert profiles=={'known nonempty triple ban':5,'rank12':4,'C exterior':3,'rank11':3},profiles
assert check=={1:3}
print('PASS profiles for n=6..13; 15 ->',dict(profiles),'3 * 4096 outside rows -> one each; 48 odd stations contradict each lift. Selected ranks n-1 for n=6..13.')
