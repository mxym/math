import numpy as np
from itertools import combinations,permutations,product,combinations_with_replacement
from collections import Counter
E=list(combinations(range(6),2));G={}
for p in permutations(range(6)):
 twin=tuple(sorted(tuple(sorted((p.index(2*r),p.index(2*r+1)))) for r in range(3)))
 # input raw p maps source local y to target coordinate in some other-root prism
 key=sum(6**i for i,(u,v) in enumerate(E) if (p[u]^p[v])==1 or p[u]%2==p[v]%2)
 G.setdefault(twin,set()).add(key)
tw=sorted(G);GG=np.array([sorted(G[m]) for m in tw],dtype=np.int64);assert GG.shape==(15,4)
# Give each of the 3 colors a different twin edge on this column.
# Construct meet-in-middle hash of any 2/3 columns to target labelled color degrees.
unit=np.array([[6**(2*i+c) for c in range(2)] for i in range(6)],dtype=np.uint64)
def table(mt):
 out=[]
 for j in permutations(range(3)):
  out.append(sum(int(unit[y,c]) for c in (0,1) for y in mt[j[c]]))
 return np.array(out,dtype=np.uint64)
tab=np.array([table(t) for t in tw]);target=sum(int(unit[y,c])*(2-(y//2==c)) for c in (0,1) for y in range(6))
pair={}
from functools import lru_cache
for (i,j) in combinations_with_replacement(range(15),2):
 pair[i,j]=set(int(z) for z in (tab[i,:,None]+tab[j,:]).ravel())
triple={}
for i,j,k in combinations_with_replacement(range(15),3):
 triple[i,j,k]=set(target-int(z) for z in (tab[i,:,None,None]+tab[j,None,:,None]+tab[k,None,None,:]).ravel())
def genuine_choices(ids):
 cc=[np.array([],dtype=np.int64)]*len(ids)
 def go(i,prev=-1):
  if i==len(ids):yield ();return
  for j in range(prev if i and ids[i]==ids[i-1] else 0,4):
   for suff in go(i+1,j):yield (j,)+suff
 return np.array(list(go(0)),dtype=np.int8)
def run():
 valid=0;ncount=0;arr=[];dg=Counter();stars=[]
 for T in combinations_with_replacement(range(15),5):
  if not pair[T[:2]].intersection(triple[T[2:]]):continue
  valid+=1;rows=genuine_choices(T)
  z=GG[np.array(T)[None,:],rows].sum(axis=1)
  ncount+=len(z);arr.append(z)
  stars.append((T,z))
 print('feasible twin multisets',valid,'prism multisets',ncount,flush=True)
 z=np.concatenate(arr);u,c=np.unique(z,return_counts=True);print('distinct',len(u),'max',max(c),'uniques',sum(c==1),'hist',sorted(Counter(c).items())[:8],flush=True)
 return stars

I=np.eye(6,dtype=np.int64);D=np.array([[int(x!=y and ((x^y)==1 or x%2==y%2)) for x in range(6)] for y in range(6)],dtype=np.int64);T0=np.array([[int((x^y)==1) for x in range(6)] for y in range(6)],dtype=np.int64)
def minetest(G):
 # restrict quadratic form to the 5 basis vectors e_i-e_5
 S=G[:,:5,:5]+G[:,5,5,None,None]-G[:,5,:5][:,None,:]-G[:,:5,5][:,:,None]
 assert np.max(np.abs(S))<=210
 U=S;ts=[None];ee=[np.ones(len(G),dtype=np.int64)];bad=np.zeros(len(G),dtype=bool)
 for k in range(1,6):
  ts.append(np.trace(U,axis1=1,axis2=2))
  w=sum(((-1)**(j-1))*ee[k-j]*ts[j] for j in range(1,k+1))
  assert np.max(np.abs(w))<2**62 and not np.any(w%k)
  ee.append(w//k);bad|=(ee[-1]<0)
  if k<5:U=U@S
 return bad
def extra(stars):
 idx=np.array(E); pw=6**np.arange(15,dtype=np.int64);ans=Counter();aall=[];anop=[];rc=Counter()
 for T,Ks in stars:
  V=np.zeros((6,6),dtype=np.int64)
  for ti in T:
   for u,v in tw[ti]:V[u,v]+=1;V[v,u]+=1
  raw=Ks[:,None]//pw[None,:]%6
  K=np.zeros((len(Ks),6,6),dtype=np.int64);K[:,idx[:,0],idx[:,1]]=K[:,idx[:,1],idx[:,0]]=raw
  gneg=90*I+40*D+4*K+V-15*T0
  gpos=27*I-30*D-3*K+V-8*T0
  b1=minetest(gneg);b2=minetest(gpos);res=b1.astype(np.int8)+2*b2.astype(np.int8)
  ans.update(dict(zip(*np.unique(res,return_counts=True))));good=~(b1|b2);aall.append(Ks[good])
 print('exact sign sieve',ans,'K',len(np.unique(np.concatenate(aall))),flush=True)
if __name__=='__main__':extra(run())
