from itertools import permutations,product,combinations
from collections import Counter, defaultdict
from functools import lru_cache
Z=tuple(permutations(range(3),2))
def zexp(e):
 e=tuple(e);x=[]
 for z in Z:
  k=3-sum(z);a,b=z;r=z[e[k]]
  x.append((k,k,3-k-r))
 return x
@lru_cache(None)
def colorrows(e):
 opts=[list(set(permutations(w))) for w in zexp(e)]
 ans=[]
 for x in product(*opts):
  p=tuple(zip(*x))
  if all(sorted(w)==[0,0,1,1,2,2] for w in p) and p==tuple(sorted(p)):ans.append(p)
 return ans

def zzwords(e,co,f):
 ans=[]
 ords=[]
 for a in range(3):
  k=[0,0,0];row=[]
  for u in co[a]:
   row.append(2*u+(k[u]^((f[a]>>u)&1)));k[u]+=1
  ords.append(row)
 for z,(a,b) in enumerate(Z):
  k=3-a-b
  v=[2*x for x in range(3)];v[k]=2*((a,b)[e[k]])+1
  ans.append(tuple(v+[m[z] for m in ords]))
 return ans
labels=[(1,0),(1,1),(2,0),(2,2)]
def candidates(i,s):
 k=3-i;t=3-k-s
 out=[]
 for r in range(3):
  if r==t:continue
  for w in product(range(6),repeat=3):
   v=[-1]*3;v[s]=2*s;v[k]=2*k+1;v[t]=2*r+1;word=tuple(v)+w
   if all(sum(x//2==j for x in word)==2 for j in range(3)):out.append(word)
 return out
ds=[candidates(*u) for u in labels]
for vi,v in zip(labels,ds):assert len(v)>0
def fs(x,y):
 i,s=x;j,t=y
 return int(i==j or s==t==0)
def pair(i,j,x,y):
 E=fs(labels[i],labels[j]);co=sum(a==b for a,b in zip(x,y))
 # adjacent inside same mark sees own p_k; adjacent across marks sees cap0.
 if E and co!=1:return False
 if not E and co>2:return False
 if labels[i][0]==labels[j][0]:
  k=3-labels[i][0]
  if any(((u^v)&1)==0 for a,(u,v) in enumerate(zip(x,y)) if a!=k):return False
 return True
pairc={}
for i,j in combinations(range(4),2):
 for p,x in enumerate(ds[i]):
  pairc[i,j,p]=sum(1<<q for q,y in enumerate(ds[j]) if pair(i,j,x,y))
def inds(x):
 while x:
  a=x&-x;x-=a;yield a.bit_length()-1
def possible(i,YY):
 # co counts with full six zeros; non-neighbors => <=2
 keep=[]
 for p,x in enumerate(ds[i]):
  if all(sum(a==b for a,b in zip(x,y))<=2 for y in YY):keep.append(p)
 return keep
# Two-root overlap canonical. W is the marked root's entire first shell, excluding its three sites.
WG=[set([6*a+v^1] +[6*a+2*u+(v%2) for u in range(3) if u!=v//2]) for a in range(6) for v in range(6)]
assert all(len(v)==3 for v in WG)
def projection(X):
 h=[None]*36
 for i,z in enumerate(X):
  for a,x in enumerate(z):
   v=6*a+x
   if a<3 and x==2*a:continue
   assert h[v] is None
   h[v]=i
 for a in range(3):
  for v in range(6*a,6*a+6):
   if h[v] is None:h[v]=6+a
 assert None not in h
 return h
def sign2(X,h,r,Y0,Yr,swap=False):
 # physical root 0 and other root r. Y0 and Yr have diagonal hat colors 0 and r. k is the crossed color
 k=3-r;p=6*k+2*k+1;G={}
 ca=tuple(6*a+2*a for a in range(3));rem=set(ca)
 for b,V in [(k,WG[p]),(0,[6*a+x for a,x in enumerate(Y0)]),(r,[6*a+x for a,x in enumerate(Yr)])]:
  for v in V:
   if v==p or v in rem:continue
   if v in G:return None
   f=h[v];a=(v%6)//2
   if f>=6:return None
   G[v]=(f,a,b)
 if len(G)!=10:return None
 if len(set(G.values()))!=10:return None
 aa=Counter((f,a) for f,a,b in G.values());bb=Counter((f,b) for f,a,b in G.values())
 if any(n>1+(a not in Z[f]) for (f,a),n in [*aa.items(),*bb.items()]):return None
 if swap:
  tr=list(range(3));tr[0],tr[r]=r,0
  pv={v:9*Z.index(tuple(tr[x] for x in Z[f]))+3*tr[b]+tr[a] for v,(f,a,b) in G.items()}
 else:
  pv={v:9*f+3*a+b for v,(f,a,b) in G.items()}
 key=sorted(pv,key=pv.get);row=0
 for ii,v in enumerate(key):
  for j in range(ii):row=(row<<1)|(key[j] in WG[v])
 return bytes(pv[v] for v in key)+row.to_bytes(6,'little')
def genpairs(roots=[1],details=False):
 GR=[set() for r in roots];pr=[set() for r in roots];nc=[0]*len(roots);tot=0;nchart=0
 for e in product(range(2),repeat=3):
  for ci,co in enumerate(colorrows(e)):
   for f in product(range(4),repeat=3):
    X=zzwords(e,co,f);hp=projection(X);nchart+=1
    for rx,r in enumerate(roots):
     i=2*r-2;j=i+1;m=sum(1<<z for z in possible(j,X))
     for p in possible(i,X):
      for q in inds(m&pairc[i,j,p]):
       tot+=1;key=sign2(X,hp,r,ds[i][p],ds[j][q]);rev=sign2(X,hp,r,ds[i][p],ds[j][q],True) if key else None
       if key is not None:
        GR[rx].add(key);pr[rx].add(rev);nc[rx]+=1
 for gr,rr in zip(GR,pr):print('tworoot keys',nchart,'pair chart extensions',tot,'physical passes',nc,'keys',len(gr),'reverse',len(rr),'symjoin',len(gr&rr),flush=True)
 return [(gr&rr) for gr,rr in zip(GR,pr)]

from time import monotonic
def transkey(key,perm=(0,1,2),swap=False):
 labs=list(key[:10]);bits=int.from_bytes(key[10:],'little');A=[[0]*10 for _ in range(10)]
 for i in range(9,-1,-1):
  for j in range(i-1,-1,-1):A[j][i]=A[i][j]=bits&1;bits>>=1
 new=[]
 for h in labs:
  z,ab=divmod(h,9);a,b=divmod(ab,3);a,b=(b,a) if swap else (a,b)
  new.append(9*Z.index(tuple(perm[v] for v in Z[z]))+3*perm[a]+perm[b])
 order=sorted(range(10),key=new.__getitem__);row=0
 for i,u in enumerate(order):
  for v in order[:i]:row=(row<<1)|A[u][v]
 return bytes(new[i] for i in order)+row.to_bytes(6,'little')
@lru_cache(None)
def ak(key,r):
 return key if r==1 else transkey(key,(0,2,1))
def wpro(r,Y,Yp):
 k=3-r;p=6*k+2*k+1
 d={v:k for v in WG[p]}
 for b,word in [(0,Y),(r,Yp)]:
  for a,v0 in enumerate(word):
   v=6*a+v0
   if v!=p:
    assert v not in d
    d[v]=b
 return d
def headpair(hp,u,v,pi,pr,rv,with3=True):
 # global orientation: of root pair pr,rv in ascending order.
 # u=map local 0->x other rv, v=local0->third
 vv=[]
 for w,t in u.items():
  f=hp[w]
  if f>=6:continue
  a=(w%6)//2;b=t;c=v.get(w,3)
  if pr>rv:a,b=b,a
  F=Z.index(tuple(pi[z] for z in Z[f]));a=pi[a];b=pi[b];c=pi[c] if c<3 else 3
  vv.append((9*F+3*a+b,c,w))
 vv.sort();row=0
 for i,(_,_,x) in enumerate(vv):
  for _,_,y in vv[:i]:row=(row<<1)|(y in WG[x])
 return tuple(x*4+(c if with3 else 0) for x,c,w in vv)+(row,)
def triples(ks,alloc=False,with3=True):
 pats=[set() for _ in range(3)];sur=[0,0,0,0];kept=0;tt=monotonic();RR0=[[set(),set()] for i in range(3)]
 PIS=((0,1,2),(1,0,2),(2,0,1));samples={}
 for e in product(range(2),repeat=3):
  for ci,co in enumerate(colorrows(e)):
   for f in product(range(4),repeat=3):
    X=zzwords(e,co,f);hp=projection(X);dd=[]
    for r in [1,2]:
     i=2*r-2;j=i+1;m=sum(1<<z for z in possible(j,X));rr=[]
     for p in possible(i,X):
      for q in inds(m&pairc[i,j,p]):
       key=sign2(X,hp,r,ds[i][p],ds[j][q])
       if key is not None and ak(key,r) in ks:rr.append((p,q,wpro(r,ds[i][p],ds[j][q])))
     dd.append(rr)
    if not all(dd):continue
    sur[0]+=1
    for p,q,u in dd[0]:
     for a,b,v in dd[1]:
      pass  # No inter-mark test is needed.
      sur[1]+=1
      # triple-contact fibers must not repeat a high color pair; domains include two true wing neighbors per high on missing hat only
      pass  # Keep all locally compatible two-wing assignments.
      sur[2]+=1
      for m,pi in enumerate(PIS):
       h1=headpair(hp,u,v,pi,pi[0],pi[1],with3);h2=headpair(hp,v,u,pi,pi[0],pi[2],with3);pats[m].add((h1,h2))
       if alloc:samples[(m,h1,h2)]=e,ci,f,(p,q,a,b)
 arr0,arr1,arr2=pats
 inv=defaultdict(set)
 # root0 records [(01),(02)],root1 [(01),(12)],root2 [(02),(12)].
 for a,c in arr1:inv[a].add(c)
 joins=[(a,b,c) for a,b in arr0 for c in inv[a] if (b,c) in arr2]
 print('three-root tries',(sur),len(arr0),len(arr1),len(arr2),'jointkeys',len(joins),'sec',monotonic()-tt,flush=True)
 if joins and alloc:
  a,b,c=joins[0];print('trace',samples[0,a,b],samples[1,a,c],samples[2,b,c],flush=True)
 return joins,pats,samples

if __name__=="__main__":
    two=genpairs()[0]
    control,_,_=triples(two,False,False)
    result,_,_=triples(two,False,True)
    assert len(control)==8 and not result
