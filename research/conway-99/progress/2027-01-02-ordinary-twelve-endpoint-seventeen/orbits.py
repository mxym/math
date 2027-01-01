from pathlib import Path
import json,sys
from functools import lru_cache
from itertools import combinations
from collections import Counter
def canonical(S,G,m):
 n=len(S);N=14+n;W=[[0]*N for _ in range(N)]
 for i,j in m:W[i][j]=W[j][i]=1
 for f,s in enumerate(S):
  for j in range(14):
   if s>>j&1:W[j][14+f]=W[14+f][j]=1
  for h in range(f):W[f+14][h+14]=W[h+14][f+14]=int(G[f][h])%7
 def run(P):
  while True:
   V=[]
   for cell in P:
    B={}
    for i in cell:
     # encode each multiset of colored adjacencies, not merely its sum
     k=tuple(tuple(sorted(W[i][j]for j in c))for c in P);B.setdefault(k,[]).append(i)
    V.extend(B[k]for k in sorted(B))
   if len(V)==len(P):break
   P=V
  ix=min((i for i,c in enumerate(P)if len(c)>1),key=lambda i:len(P[i]),default=None)
  if ix is None:
   T=[c[0]for c in P[:14]];F=[c[0]-14 for c in P[14:]];assert all(i<14 for i in T)and min(F)>=0
   mate=tuple(next(j for j in range(14)if W[t][T[j]])for t in T)
   masks=tuple(sum((S[f]>>t&1)<<j for j,t in enumerate(T))for f in F)
   g=''.join(str(int(G[i][j])%7)for a,i in enumerate(F)for j in F[:a])
   return mate,masks,g
  C=P[ix]
  return min(run(P[:ix]+[[i],[j for j in C if j!=i]]+P[ix+1:])for i in C)
 return run([list(range(14)),list(range(14,N))])
def getdata(s,g):
 G=[[16 if i==j else 0 for j in s]for i in s];I=iter(map(lambda x:-1 if x=='6'else int(x),g))
 for i in range(len(s)):
  for j in range(i):G[i][j]=G[j][i]=next(I)
 return G
if __name__=='__main__':
 sys.path.insert(0,str(Path(__file__).resolve().parent));import minors as ex
 pref=sys.argv[1];ex.base=[list(map(int,l.split()))for l in Path(pref+'.in').read_text().splitlines()];ex.Z=[(int(a),f)for a,f in (l.split()for l in Path(pref+'.mats').read_text().splitlines())]
 C=Counter();a=n=b=0
 for l in Path(sys.argv[2]).read_text().splitlines():
  S,G=ex.decode(l);a+=1;A=[[8*G[i][j]+14-21*(s&t).bit_count()for j,t in enumerate(S)]for i,s in enumerate(S)]
  for m in ex.matches(S):
   n+=1;pi={i:j for a0 in m for i,j in(a0,a0[::-1])};B=[sum(1<<pi[i] for i in range(14)if s>>i&1)for s in S]
   K=[[A[i][j]-7*(s&t).bit_count()for j,t in enumerate(B)]for i,s in enumerate(S)]
   if ex.prepare(K) is not None:
    b+=1;key=canonical(S,G,m);C[key]+=1
 for (p,s,g),mult in sorted(C.items()):print(json.dumps([p,s,g,mult],separators=(',',':')))
 print('raw',a,'match',n,'eligible',b,'exact classes',len(C),file=sys.stderr)

