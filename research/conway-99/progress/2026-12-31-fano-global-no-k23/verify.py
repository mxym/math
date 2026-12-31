from pathlib import Path
from itertools import combinations,permutations,product
from functools import lru_cache
from collections import Counter,defaultdict
import sys,json,importlib.util
here=Path(__file__).resolve().parent
def openbase():
 if len(sys.argv)>1: root=Path(sys.argv[1]).resolve()
 else: root=here.parent/'2026-12-31-fano-global-no-k24'
 P=root/'verify.py'
 import hashlib
 assert hashlib.sha256(P.read_bytes()).hexdigest()=='00756ae6dcf3f6cf9a6770c90b96d53f7cfd57600699904a4c9d5630846819f7'
 t=importlib.util.spec_from_file_location('k24',P);z=importlib.util.module_from_spec(t);t.loader.exec_module(z)
 return z
base=openbase()
for name in ('sq','div','sub','normalize','pairdom','joint','graphs','cap','pop'):globals()[name]=getattr(base,name)
def traces(j,n=3):
 cent,B=div(j);A={};H=defaultdict(list);D=[]
 # configurations quotient binary automorphisms that fix central roots/shore. Avoid brute repeated isomorphic seven-systems by restricting blind configurations under the same group.
 Bsym=set(); L=range(1,8)
 for aa in permutations(L,3):
  if aa[0]^aa[1]==aa[2]:continue
  g=[(aa[0]if u&1 else 0)^(aa[1]if u&2 else 0)^(aa[2]if u&4 else 0)for u in range(8)]
  if g[1]!=1:continue
  h=[next(v for v in range(8)if all(((v&g[t]).bit_count()-(u&t).bit_count())%2==0 for t in (1,2,4)))for u in range(8)]
  if j==2 and h[1]!=1:continue
  Bsym.add(tuple(g[1:]+[7+t for t in h[1:]]))
 seen=set();cols=Counter()
 for w in B:
  for s,c in sub(w,cent,j,n):
   objects=(tuple(sorted(w)),tuple(sorted(sq.index(z)for z in s)))
   if objects in seen:continue
   for p in Bsym:
    wp=tuple(sorted(p[t-1]for t in w));sp=tuple(sorted(sq.index(frozenset(p[t-1]for t in z))for z in s))
    seen.add((wp,sp))
   (k,ps),(l,pp)=[normalize(s,c,t)for t in [False,True]]
   A.setdefault(k,[]).append((s,ps,w));H[l].append((s,pp,w))
   cols[tuple(sorted(c))]+=1

 for K in sorted(set(A)&set(H)):
  for S,ps,w in A[K]:
   p=ps[0];sa=[S[i]for i in p]
   for T,pt,wt in H[K]:
    for q in pt:
     sb=[T[i]for i in q];D=pairdom(sa,sb,w,wt,cent);D=joint(sa,sb,w,wt,cent,j,D)if D else None
     if D is not None:
      for gg in product(*D):
       yield [[sq.index(s)for s in sa],[sq.index(t)for t in sb],sorted(w),sorted(wt),j,list(gg)]

@lru_cache(None)
def group(j,rev):
 G=[];L=range(1,8)
 for aa in permutations(L,3):
  if aa[0]^aa[1]==aa[2]:continue
  g=[(aa[0]if u&1 else 0)^(aa[1]if u&2 else 0)^(aa[2]if u&4 else 0)for u in range(8)]
  h=[next(v for v in range(8)if all(((v&g[t]).bit_count()-(u&t).bit_count())%2==0 for t in (1,2,4)))for u in range(8)]
  if g[1]!=1 or(j==2 and h[1]!=1):continue
  z=(0,)+tuple((x+7 if rev else x)for x in g[1:])+tuple((x if rev else x+7)for x in h[1:]);S=tuple(sq.index(frozenset(z[x]for x in t))for t in sq);G.append((z,S))
 return G
def maps(obj):
 sa,sb,w,d,j,gg=obj;f0,s=div(j);z=[t for t in range(1,15)if t not in f0];hidx={x:(x-1 if x in f0 else 14+z.index(x))for x in range(1,15)}
 signs=[1 if sq[t]&f0 else -1 for t in sa];best=None;imgs=[]
 for flip,rev in product(range(2),range(j)):
  ra,rb,wa,wb=(sb,sa,d,w)if flip else(sa,sb,w,d)
  for a,A in group(j,rev):
   for b,B in group(j,rev):
    pairs=[(A[x],B[y])for x,y in zip(ra,rb)];p=sorted(range(len(ra)),key=lambda i:pairs[i])
    def val(i,k):
     i,k=sorted((i,k));return gg[k*(k-1)//2+i]*(signs[i]*signs[k]if flip else 1)
    key=(tuple(sorted(a[t]for t in wa)),tuple(sorted(b[t]for t in wb)),tuple(sorted(pairs)),tuple(val(p[i],p[k])for k in range(len(p))for i in range(k)))
    if best is not None and key>best:continue
    if flip:perm=[hidx[b[x]]for x in range(1,15)]+[a[x]-1 for x in z]
    else:perm=[a[x]-1 for x in range(1,15)]+[hidx[b[x]]for x in z]
    assert len(set(perm))==len(perm)
    if best is None or key<best:best=key;imgs=[]
    imgs.append(perm)
 return best,imgs
def code(m,per):
 e=[(i,t)for i in range(len(m))for t in range(i)if m[i]>>t&1]
 def f(i,t):a,b=sorted((i,t));return b*(b-1)//2+a
 return min(sum(1<<f(p[i],p[t])for i,t in e)for p in per)

def cats(obj,C):
 sa,sb,w,d,j,gg=obj;h=len(C);ix=tuple(combinations(range(h),2))
 vals={(0,1):j}
 for i in range(2,h):
  vals[0,i]=4;vals[1,i]=4 if sq[sa[i-2]]&div(j)[0]else -4
  for k in range(2,i):vals[k,i]=gg[(i-2)*(i-3)//2+k-2]
 L=[]
 for i,k in ix:
  v=vals[i,k];u=Counter(zip(C[i],C[k]))
  L.append([tuple(tuple(M[a][b]-u[a,b]for b in range(4))for a in range(4))for t in range(2 if abs(v)==1 else 1)for M in [pop(v,t)]if all(M[a][b]>=q for (a,b),q in u.items())])
 return product(*L)
@lru_cache(None)
def masks(j):
 fixed=div(j)[0];xx=[a for a in range(1,15)if a not in fixed];hi={a:(a-1 if a in fixed else 14+xx.index(a))for a in range(1,15)};fq=sum(1<<(u-1)for u in fixed)
 A=[0]+[(1<<i)|(1<<k)for i in range(7)for k in range(7,14)]
 B=[0]+[(1<<hi[i])|(1<<hi[k])for i in range(1,8)for k in range(8,15)]
 return [(x|y,2+(x!=0),2+(y!=0))for x in A for y in B if x&fq==y&fq]
def raw(m,C,j,tab):
 h=len(C);K=len(m);q=tuple(combinations(range(h),2));typ=[[sum(1<<i for i,x in enumerate(c)if x==t)for t in range(4)]for c in C]
 req=[(1<<i|1<<k)for i,k in combinations(range(K),2)if (m[i]&m[k]).bit_count()==2-(m[i]>>k&1)]
 out=[]
 low={(i,t):0 for i in range(2,h) for t in (0,1)}
 for i,t in low:
  for x,tx in enumerate(C[i]):
   if tx==t:low[i,t]|=m[x]&~typ[i][1-t]
 for v,a,b in masks(j):
  if any(v&g==g for g in req)or any((v&t).bit_count()>2-(v>>i&1)for i,t in enumerate(m)):continue
  opts=[]
  for i in range(2,h):
   cnt=[(v&t).bit_count()for t in typ[i]]
   opts.append([k for k in range(4)if all(x<=y for x,y in zip(cnt,cap[k])) and (not cnt[0]>1 or k==1) and (not cnt[1]>1 or k==0) and (k>=2 or not v&low[i,k])])
  for pp in product(*opts):
   z=(a,b,*pp)
   if all(F[z[i]][z[k]]>0 for F,(i,k)in zip(tab,q)):out.append((v,z))
 return out
def lines(m,C,cols,M):
 h=len(C);K=len(m);n=99-K
 adj=[0]*K;terms=[[0]*4 for i in C]
 for l,(v,z)in enumerate(cols):
  w=1<<l
  for i,t in enumerate(z):terms[i][t]|=w
  while v:
   bit=v&-v;adj[bit.bit_length()-1]|=w;v-=bit
 yield (1<<len(cols))-1,n
 for x in range(K):
  yield adj[x],14-m[x].bit_count()
  for y in range(x):yield adj[x]&adj[y],2-(m[x]>>y&1)-(m[x]&m[y]).bit_count()
 for i,c in enumerate(C):
  for t,g in enumerate((7,7,15)):
   T=sum(1<<a for a,s in enumerate(c)if s==t)
   yield terms[i][t],g-T.bit_count()
   for x in range(K):yield terms[i][t]&adj[x],cap[c[x]][t]-(m[x]&T).bit_count()
 for L,(i,k)in zip(M,combinations(range(h),2)):
  for a,b in product(range(3),repeat=2):yield terms[i][a]&terms[k][b],L[a][b]
def elim(rr,ii,n):
 U=(1<<n)-1
 for a,k in rr:
  if k<0:return 'negative'
  if k==0:U&=~a
 for depth in range(12):
  ds={}
  for a,k in rr:
   a&=U
   if a in ds and k!=ds[a]or not a and k:return 'inconsistent'
   ds[a]=k
  pos=sorted([(a.bit_count(),v,a)for a,v in ds.items()if a and v]);drop=0
  for i,(na,v,a)in enumerate(pos):
   for _,w,b in pos[i+1:]:
    if w>v or a&b!=a:continue
    if w<v:return 'contained'
    drop|=b^a
  if not drop:break
  U&=~drop
 return None

def serial(obj,m):return json.dumps([obj,list(m)],separators=(',',':'))
def price(rr,n,p):
 weights=p[1];assert len(set(i for i,x in weights))==len(weights) and all(0<=i<len(rr) and type(x)is int for i,x in weights)
 t=sum(rr[i][1]*x for i,x in weights);assert t==-p[0]<0
 assert all(sum(x for i,x in weights if rr[i][0]>>k&1)>=0 for k in range(n))
 return -t,len(weights)
def main(j,notes):
 chosen={serial(obj,m):data for obj,m,data in notes if obj[-2]==j};reps={};total=boards=0;found=set()
 for obj in traces(j):
  total+=1;_,mm,C=graphs(obj)
  if not mm:continue
  key,ps=maps(obj);boards+=len(mm)
  for m in mm:
   kk=(key,code(m,ps));sid=serial(obj,m);picked=sid in chosen
   if picked:found.add(sid)
   if kk not in reps or picked:reps[kk]=(obj,m,C)
 assert found==set(chosen)
 assert (total,boards,len(reps))=={1:(642,147,59),2:(43,1796,314)}[j]
 st=Counter();vmax=cols=costs=0;minimum=None;used=set()
 for obj,m,C in reps.values():
  sid=serial(obj,m)
  opts=list(cats(obj,C));assert len(opts)>0
  for op,M in enumerate(opts):
   X=raw(m,C,j,M);rows=list(lines(m,C,X,M));r=elim(rows,None,len(X));cols+=len(X);vmax=max(vmax,len(X))
   if r is None:
    assert sid in chosen and str(op)in chosen[sid],('open',sid,op,len(X))
    gap,nn=price(rows,len(X),chosen[sid][str(op)]);r='integer';costs+=nn;minimum=gap if minimum is None else min(minimum,gap);used.add((sid,str(op)))
   st[r]+=1
 assert used=={(sid,z)for sid,v in chosen.items()for z in v}
 print('PASS',j,total,boards,len(reps),dict(st),cols,vmax,costs,minimum,flush=True)
if __name__=='__main__':
 notes=json.loads((here/'prices.json').read_text())
 js=map(int,sys.argv[2:]) if len(sys.argv)>2 else (1,2)
 for j in js:main(j,notes)
