from base import get
from collections import defaultdict
from itertools import permutations
def sig(b):
 m,y,n,F=get(b);pair=[(0,1),(2,3),(0,3),(1,2)];best=None
 for d in range(4):
  for a in (-1,1):
   p=[(d+a*i)%4 for i in range(4)]
   for rev in (0,1):
    order=p+([9,8]if rev else[8,9]);cs=[next(j for j,x in enumerate(pair)if set(x)=={p[i]for i in h})for h in pair]
    def key(s):return tuple(3 if s==r else (y[r]>>s&1)for r in order)+tuple(F[j][s]for j in cs)
    L=tuple(sorted(key(t)for t in range(51)));Bs=sorted((key(i),key(j))if not rev else (key(j),key(i))for i,j in zip(range(51,55),m[4:]));z=(L,tuple(Bs))
    if best is None or z<best:best=z
 return best
def initial():
 r=defaultdict(list)
 for i in range(34):r[sig(i)].append(i)
 return list(r.values())
def maps(from_board,to_board):
 from itertools import permutations
 m,Y,N,F=get(from_board);mm,YY,NN,FF=get(to_board);edges=[(0,1),(2,3),(0,3),(1,2)]
 def key(s,ords,cc,y,fs):return tuple(3 if s==r else(y[r]>>s&1) for r in ords)+tuple(fs[j][s]for j in cc)
 ord0=[0,1,2,3,8,9];cc0=list(range(4));dst=defaultdict(list)
 for t in range(51):dst[key(t,ord0,cc0,YY,FF)].append(t)
 for d in range(4):
  for a in (-1,1):
   p=[(d+a*i)%4 for i in range(4)]
   for rev in (0,1):
    order=p+([9,8]if rev else[8,9]);cs=[next(j for j,x in enumerate(edges)if set(x)=={p[i]for i in h})for h in edges]
    src=defaultdict(list)
    for t in range(51):src[key(t,order,cs,Y,F)].append(t)
    if set(src)!=set(dst)or any(len(src[k])!=len(dst[k])for k in src):continue
    fixed={i:j for k,u in src.items()for i,j in zip(u,dst[k])}
    rr=list(zip(range(51,55),m[4:]));ss=list(zip(range(51,55),mm[4:]));rr=[(y,x)if rev else(x,y)for x,y in rr]
    for tt in permutations(ss):
     M=dict(fixed)
     for l,r in zip(rr,tt):
      for x,y in zip(l,r):M[x]=y
     if len(set(M.values()))!=59:continue
     if any(((Y[i]>>j^YY[M[i]]>>M[j])&1) or ((N[i]>>j^NN[M[i]]>>M[j])&1) for i in range(59)for j in range(i)):continue
     def values(fs,g):return sorted(tuple(z[g[i]] for i in range(59))for z in fs)
     ident={i:i for i in range(59)}
     if values(F[:4],ident)!=values(FF[:4],M)or values(F[4:8],ident)!=values(FF[4:8],M):continue
     def lines(fs,g):return sorted(min(tuple(z[g[i]]for i in range(59)),tuple(-z[g[i]]for i in range(59)))for z in fs)
     if lines(F[8:],ident)!=lines(FF[8:],M):continue
     yield M
def validate_mothers(groups):
 for ls in groups:
  for i in ls:assert next(maps(i,ls[0]),None) is not None, (i,ls[0])
