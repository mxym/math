from itertools import combinations,permutations,product
from collections import Counter,defaultdict
import json,sys,hashlib
from pathlib import Path
path=Path(sys.argv[1]);assert hashlib.sha256(path.read_bytes()).hexdigest()=='990d2720a25b7c586a4246119a59cce11a5a45754a65fd282a3343d10e8d66aa'
r=json.loads(path.read_bytes())['rows']; pairs=list(combinations(range(5),2))
def af(m,e):
 return [[int(i!=j and (e>>pairs.index(tuple(sorted((i,j)))))&1) for j in range(5)] for i in range(5)]
def canon(a,M,x):
 n=len(M);ids=set(range(5))-set(M);best=None
 for prm in permutations(M):
  for pl in permutations(ids):
   p=prm+pl
   k=(sum(1<<b for b,(i,j) in enumerate(pairs)if a[p[i]][p[j]]),p.index(x));best=k if best is None else min(k,best)
 e,t=best
 return f'{n}.{e}/{t}'
def zero():
 tab=defaultdict(Counter)
 for k in sorted(r):
  m,b=map(int,k.split('.'));a=af(m,b)
  for x in range(m):
   if sum(a[x]):continue
   k1=canon(a,list(range(m)),x);v=canon(a,[x]+list(range(m,5)),x)
   tab[(k1,v)][k]+=1
 for (k,v),z in sorted(tab.items()):
   if k<=v:print(k,z,'<->',v,tab.get((v,k)))
if __name__=='__main__':zero()
def allrows():
 # Shape and actual canonical marked class, with all roots canonical.
 C=Counter()
 for k in sorted(r):
  m,b=map(int,k.split('.'));A=af(m,b)
  for x in range(m):C[canon(A,list(range(m)),x)]+=1
 return C
def match(root,root2,edges=False):
 m,b=map(int,root.split('/')[0].split('.'));x=int(root.split('/')[1]);A=af(m,b)
 mm,c=map(int,root2.split('/')[0].split('.'));z=int(root2.split('/')[1]);B=af(mm,c)
 oldM=[i for i in range(m)if i!=x];oldN=[i for i in range(m,5)if A[x][i]];oldF=[i for i in range(m,5)if not A[x][i]];a=len(oldN)
 newM=[i for i in range(mm)if i!=z];newN=[i for i in range(mm,5)if B[z][i]];newF=[i for i in range(mm,5)if not B[z][i]]
 if any(A[x][i] for i in oldM) or any(B[z][i] for i in newM) or len(oldN)!=len(newN) or len(newM)!=len(oldF) or len(oldM)!=len(newF):return False
 for u,v in product(permutations(oldF),permutations(oldM)):
  mp={z:x};mp.update(zip(newM,u));mp.update(zip(newF,v));mp.update(zip(newN,range(5,5+a)))
  if any(A[mp[j]][mp[k]]!=B[j][k] for j,k in combinations([z]+newM+newF,2)):continue
  N=5+a;H=[[0 for i in range(N)] for j in range(N)]
  for i,j in combinations(range(5),2):H[i][j]=H[j][i]=A[i][j]
  for j,k in combinations(range(5),2):H[mp[j]][mp[k]]=H[mp[k]][mp[j]]=B[j][k]
  R=oldN+list(range(5,N))
  if any(sum(H[i][j] for j in R)>1 for i in R):continue
  left=[s for s in oldN if not any(H[s][j] for j in R)];right=[s for s in range(5,N)if not any(H[s][j] for j in R)]
  Y=[-2 if i<m else 1 if i<5 else -1 for i in range(N)]
  Z=[-1-y-(3 if i==x else -H[i][x]) for i,y in enumerate(Y)]
  for q in range(min(len(left),len(right))+1):
   for l in combinations(left,q):
    for rr in permutations(right,q):
      for i,j in zip(l,rr):H[i][j]=H[j][i]=1
      ok=all(sum(H[i][z]*H[z][j] for z in range(N))<=2-H[i][j] for i,j in combinations(range(N),2))
      if ok:
       for i in range(N):
        neg=sum(H[i][j]*Y[j]for j in range(N))+4*Y[i]+8
        nneg=sum(H[i][j]*Z[j]for j in range(N))+4*Z[i]+8
        zero=14-sum(H[i])-neg-nneg
        if min(neg,nneg,zero)<0 or zero!=(14-2*a if i==x else 2-H[i][x]-sum(H[i][j]for j in R)):
         ok=False;break
      if ok:return True
      for i,j in zip(l,rr):H[i][j]=H[j][i]=0
 return False
def tables():
 C=allrows();N=sorted(C);D={j:[] for j in C}
 for i,j in combinations(N,2):
  if match(i,j):D[i].append(j);D[j].append(i)
 for j in N:
  if match(j,j):D[j].append(j)
 out={i:[C[i],sorted(D[i])]for i in N}
 for i,(k,d) in out.items():
  if not d and i.split('/')[0] not in ['2.59','2.221','2.0','3.0','3.4','4.0']:print('NO',i)
 B={'2.0','3.0','3.4','4.0'}
 while 1:
  z={i.split('/')[0]for i,(k,d) in out.items() if i.split('/')[0] not in ('2.59','2.221') and not any(j.split('/')[0] not in B for j in d)}-B
  if not z:break
  print('newly excluded',z);B|=z
 print('all rooted',len(out),'ordinary arcs',sum(len(d)for k,d in out.values()),'self',sum(i in d for i,(k,d) in out.items()),'banned',B)
 assert len(out)==89 and sum(len(d)for k,d in out.values())==295 and sum(i in d for i,(k,d)in out.items())==17
 assert B=={'2.0','3.0','3.4','4.0'}
 raw=(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n').encode()
 if len(sys.argv)>2:Path(sys.argv[2]).write_bytes(raw)
 assert (Path(__file__).parent/'switch454.json').read_bytes()==raw
 print('PASS byte-identical full 454 negative-double transition table')
if __name__=='__main__':tables()
