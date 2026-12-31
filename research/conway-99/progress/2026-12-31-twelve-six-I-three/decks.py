"""Exact one-station integer transportation across 10 near triples/eight far doubles and 22 single wing singletons."""
import numpy as np,itertools,collections,functools
def deck(f,n,E,k0,rr,a,root0=(),forceI=False):
 # Enumerate only class counts for neighbors in I minus its four leaves.
 ns=[];w=[];b=[];ids=[];Ilist=rr[8:];uC=np.unique(Ilist,return_counts=True)
 for k,s in zip(*uC):
  ok=bool(E[a,k]&2)
  if forceI and (f[a,4:8].sum()-f[a,:4].sum())==-2:
   wa=np.flatnonzero(f[a,:4]<0);wk=np.flatnonzero(f[k,:4]<0)
   if len(wa) or len(wk):ok &= len(wa)==len(wk)==1 and (wa[0]-wk[0])%4==2
   else:ok &= not np.any((f[a,4:8]<0)&(f[k,4:8]<0))
  ns.append((int(s)-int(a==k))if ok else 0);w.append((f[k,:4]<0).astype(int));b.append((f[k,4:8]<0).astype(int));ids.append(k)
 W=np.array(w);B=np.array(b);dg=sorted(set(tuple(x)for x in itertools.product(*[range(z+1)for z in ns]) if sum(x)<=9))
 Y=np.array(dg,int);R=Y@W;C=Y@B;sel=(R<=2).all(1)&(C<=6).all(1);R,C,Y=R[sel],C[sel],Y[sel]
 subsets=[(R[sz],C[sz],Y[sz])for j in range(10)if (sz:=Y.sum(1)==j)is not None]
 # Available actual residual sites: not self, all possible allowed actual zero wing-singleton neighbors.
 Wv=f[:,4:8].sum(1)-f[:,:4].sum(1);wings=[[[] for j in range(3)]for k in range(4)]
 for k in range(4):
  x=[]
  for z in range(8,k0):
   if Wv[z]!=0 or f[z,k]!=-1 or not E[a,z]&2:continue
   loc=np.flatnonzero(f[z,4:8]<0);assert len(loc)==1
   x.extend([int(loc[0])]*(int(n[z])-(a==z)-root0.count(z)))
  for j in range(3):
   wings[k][j]=list(set(sum(1<<(3*t)for t in p)for p in itertools.combinations(x,j)))
 # Bit width4 for each tally up to8 (one wing can supply 2). Use arith.4bit not3 in first set if possible 8.
 for k in range(4):
  for j in range(3):
   wings[k][j]=[sum(((v>>(3*t))&7)<<(4*t)for t in range(4)) for v in wings[k][j]]
 cod=np.array([1,16,256,4096],int);rco=np.array([1,3,9,27]);trans=[]
 for rrn in itertools.product(range(3),repeat=4):
  st={0}
  for k,z in enumerate(rrn):st={p+q for p in st for q in wings[k][z]}
  trans.extend([int(rco@rrn)*65536+x for x in st])
 tbl=np.array(sorted(set(trans)),int)
 @functools.lru_cache(None)
 def go(di,rs,cs,rem,whole=False):
  if not 0<=di<=9:return None
  R,C,Y=subsets[di];r=np.array(rs)-R;c=np.array(cs)-C
  ok=(r>=0).all(1)&(r<=2).all(1)&(c>=0).all(1)&(c<=8).all(1)&(r.sum(1)==c.sum(1))&(r.sum(1)<=rem-di)
  ids0=np.flatnonzero(ok)
  if not len(ids0):return None
  key=(r[ids0]@rco)*65536+(c[ids0]@cod)
  ix=np.searchsorted(tbl,key);ix=np.minimum(ix,len(tbl)-1)
  ids0=ids0[tbl[ix]==key]
  if not len(ids0):return None
  z=Y[ids0]
  return z.tolist()if whole else (z.min(0),z.max(0))
 return go,ids,tbl,rco,cod
