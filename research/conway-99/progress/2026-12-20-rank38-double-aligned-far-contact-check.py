"""Check contact inequalities without optimization software. Input JSON: charts from the 42 connected tables, grouped by a declared word u and its whole admissible colour classes. 
A FULL certificate is pre-symmetrized, so the replay never assumes symmetry of a graph.
Use Python >=3.8, standard library.
"""
import json,sys
from itertools import combinations,product
from collections import Counter
from functools import lru_cache
def shell(pi):
 def join(A,i,j): A[i].add(j);A[j].add(i)
 W=[set()for i in range(39)]
 for i,j in combinations(range(3),2):join(W,i,j)
 for i in range(36):
  join(W,3+i,i//12)
  if not i%2:join(W,3+i,4+i)
 for i,p in enumerate(pi):
  for a,b in [(3+i,15+i),(15+i,27+i),(27+i,3+p)]:join(W,a,b)
 A=[{j-3 for j in w if j>=3}for w in W[3:]]
 D=[[12*(i==j)+2-int(3+j in W[3+i])-len(W[3+i]&W[3+j])for j in range(36)]for i in range(36)]
 assert all(D[i][i]==10 for i in range(36))
 return A,D
def weighted(h,mode,D,weights):
 hh=[(7+(i%12)) if i//12==mode else a for i,a in enumerate(h)]
 def lev(x):return h[12*mode+x-7] if x>=7 else x
 L=[];z=Counter()
 for j in range(3):
  t=Counter(tuple(sorted((hh[a],hh[b])))for a,b in combinations(range(12*j,12*j+12),2) if (a^1)!=b);L.append(sorted(t))
  for key,v in t.items():z[(j,)+key]=v
 for j,k in combinations(range(3),2):
  for a in range(12*j,12*j+12):
   for b in range(12*k,12*k+12):z[3+j+k*(k-1)//2,hh[a],hh[b]]+=D[a][b]
 w={tuple(key):a for key,a in weights};cols=0;ma=-10**100
 for trio in product(*L):
  if sum(lev(v) for p in trio for v in p)%7:continue
  terms=[(i,*v)for i,v in enumerate(trio)]
  for j,k in combinations(range(3),2):terms.extend((3+j+k*(k-1)//2,a,b)for a in trio[j]for b in trio[k])
  if any(z[t]<=0 for t in terms):continue
  cols+=1;ma=max(ma,sum(w.get(t,0)for t in terms))
 value=sum(z[t]*q for t,q in w.items())
 assert ma<=0<value
 return [cols,value,ma]
@lru_cache(None)
def _rawmask(pi):
 A,D=shell(pi);out=[]
 L=[list((a,b)for a,b in combinations(range(12*j,12*j+12),2)if (a^1)!=b)for j in range(3)]
 for tri in product(*L):
  w=tri[0]+tri[1]+tri[2]; pairs=list(combinations(w,2))
  if any(D[i][j]==0 for i,j in pairs):continue
  sums=Counter(w)
  for i in w:sums.update(A[i])
  if max(sums.values())>2:continue
  out.append(w)
 return out
def full(pi,h,D,weights):
 v=0;maxp=0;k=0;d={tuple(ij):val for ij,val in weights}
 for w in _rawmask(pi):
  if sum(h[i]for i in w)%7:continue
  k+=1;a=sum(d.get((i,i),0)for i in w)+sum(d.get((i,j),0)for i,j in combinations(w,2))
  v+=max(0,a);maxp=max(maxp,a)
 value=sum(D[i][j]*z for (i,j),z in d.items())
 assert value>v
 return [k,value,v]
def main():
 data=json.load(open(sys.argv[1]));last=None;cnt=Counter()
 for x in data:
  pi=tuple(x['pi']);h=x['h'];A,D=shell(pi)
  assert sorted(pi)==list(range(12))
  assert all(sum(h[12*i:12*i+12])%7==0 for i in range(3)) and all((3*h[i]-sum(h[j]for j in A[i]))%7==0 for i in range(36))
  cc=x['cert'];mode=cc['mode']
  if mode=='full':rs=full(pi,h,D,cc['weights'])
  else:rs=weighted(h,mode,D,cc['weights'])
  assert rs==cc['score'],(rs,cc['score'])
  cnt[mode]+=1;print(x['key'],x['ray'],mode,rs)
  if last!=pi:_rawmask.cache_clear()
  last=pi
 print('verified',len(data),dict(cnt))
if __name__=='__main__':main()
