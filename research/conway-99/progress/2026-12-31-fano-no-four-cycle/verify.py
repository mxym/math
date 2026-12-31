from pathlib import Path
from collections import Counter,defaultdict
from itertools import permutations,combinations,product
from functools import lru_cache
import hashlib,sys,json,importlib.util
HH=Path(__file__).resolve().parent
folder=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else HH.parent/'2026-12-31-fano-four-cycles-weak-diagonal'
p=folder/'cases.py';assert hashlib.sha256(p.read_bytes()).hexdigest()=='cb723bc86f3963c805a8c02c618673054ac15ade0b42f77cf266416433b61956'
sp=importlib.util.spec_from_file_location('weak',p);c=importlib.util.module_from_spec(sp);sp.loader.exec_module(c);v=c.v
import zlib,base64
if not __debug__:raise RuntimeError('assertions must be enabled')
def oriented(t,pr,sg):return tuple((t[i]^(sg[k]<0))if t[i]<2 else t[i] for k,i in enumerate(pr))
def sign(t):return 1 if t>0 else -1
def canonical(o,m,rev):
 C=c.field(o);ts=list(zip(*C));I=[i for i,t in enumerate(ts)if min(t[2:])<2]
 H=[[0,o[4],4,4],[o[4],0,*[4 if v.sq[a]&v.div(o[4])[0]else -4 for a in o[0]]],[4,0,0,o[5][0]],[4,0,o[5][0],0]]
 H[2][1]=H[1][2];H[3][1]=H[1][3]
 left,right=((2,3),(0,1))if rev else((0,1),(2,3))
 best=None;maps=[]
 for l,r,f in product(permutations(left),permutations(right),(-1,1)):
  pr=l+r;sg=(f,)+tuple(f*sign(H[pr[0]][j]) for j in pr[1:])
  gr=tuple(H[pr[i]][pr[j]]*sg[i]*sg[j]for i,j in combinations(range(4),2));groups=defaultdict(list)
  for i in I:groups[oriented(ts[i],pr,sg)].append(i)
  cols=tuple(sorted((t,len(V))for t,V in groups.items()))
  if best is not None and (gr,cols)>best[:2]:continue
  for parts in product(*(permutations(groups[t])for t,_ in cols)):
   order=sum(parts,());mask=sum(((m[i]>>j)&1)<<k for k,(i,j)in enumerate(combinations(order,2)));key=gr,cols,mask
   if best is None or key<best:best=key;maps=[]
   if key==best:maps.append((pr,sg,order))
 assert maps
 return best,maps
def fp(t,M,mp):
 pr,sg,ii=mp
 return (oriented(t,pr,sg),sum(((M>>j)&1)<<d for d,j in enumerate(ii)))
def external(o,m,mp):
 ii=set(mp[2]);return tuple(sorted(Counter(fp(t,m[i],mp)for i,t in enumerate(zip(*c.field(o))) if i not in ii).items()))
canon=canonical;ext=external;orient=oriented
@lru_cache(None)
def data(i):
 o,m=boards[i];C=c.field(o);M=list(v.cats(o,C));assert len(M)==1;return C,v.raw(m,C,2,M[0])
@lru_cache(None)
def get(i,rev):
 o,m=boards[i];key,mp=canon(o,m,rev);return key,mp
def ports(i,mp):
 C,X=data(i);bins=defaultdict(int)
 for l,(mask,t)in enumerate(X):
  if min(t[2:])<2:bins[fp(t,mask,mp)]|=1<<l
 return bins
def targets(i,pool):
 o,m=boards[i];key,maps=get(i,0);mp=maps[0];bins=ports(i,mp);pa=defaultdict(list)
 for k in pool:
  key2,mm=get(k,1)
  if key!=key2:continue
  O,A=boards[k]
  for n in mm:
   F=dict(ext(O,A,n))
   if set(F)<=set(bins):pa[tuple(sorted((x,F.get(k,0))for k,x in bins.items()))].append((k,n))
 return mp,pa
def lifted(z,lut):return sum(1<<j for a,j in enumerate(lut)if z>>a&1)
def align(i,mp,j,opp):
 oo,aa=boards[i];pp,bb=boards[j];Cg,Xg=data(i);Ch,Xh=data(j);Ca=[orient(t,*mp[:2])for t in zip(*Cg)];Cb=[orient(t,*opp[:2])for t in zip(*Ch)]
 I,K=mp[2],opp[2];u=[x for x in range(len(aa))if x not in I];w=[x for x in range(len(bb))if x not in K]
 n=len(I)+len(u)+len(w);h=len(I);A=[(I+tuple(u)).index(x)for x in range(len(aa))];B=[K.index(x) if x in K else len(aa)+w.index(x) for x in range(len(bb))]
 T=[None]*n
 for c,lut in ((Ca,A),(Cb,B)):
  for x,y in enumerate(lut):
   assert T[y] is None or T[y]==c[x];T[y]=c[x]
 la=[lifted(z,A)for z in aa];lb=[lifted(z,B)for z in bb];D=[None]*n
 for l,(a,b)in enumerate(zip(I,K)):D[l]=[la[a]|lb[b]]
 for C,X,mp1,Idx,l,other,mp2,T2,lk,A2,ids in [(Cg,Xg,mp,I,A,w,opp,Cb,lb,bb,B),(Ch,Xh,opp,K,B,u,mp,Ca,la,aa,A)]:
  opts=defaultdict(set)
  for z,t in X:
   if min(t[2:])<2:opts[fp(t,z,mp1)].add(lifted(z,l))
  for x in other:
   key=T2[x],sum((((A2[x]>>a)&1)<<k)for k,a in enumerate(mp2[2]))
   D[ids[x]]=sorted({lk[x]|z for z in opts.get(key,())})
 by=[[[y for y,t in enumerate(T)if t[k]==b]for b in range(4)]for k in range(4)];by=[[sum(1<<y for y in V)for V in L]for L in by]
 for i,(t,V)in enumerate(zip(T,D)):
  def ok(Q):
   if Q.bit_count()>14:return False
   for a,ta in enumerate(t):
    for b,lim in enumerate(v.cap[ta]):
     q=(Q&by[a][b]).bit_count()
     if q>lim or (b<2 and q!=lim):return False
   return True
  D[i]=[q for q in V if ok(q)]
 return T,D
def getmatrix(T,D):
 # An elementary, deterministic arc-consistency fixed point. If all entries are singletons, the board is completely forced.
 while True:
  diff=False
  for x,A in enumerate(D):
   for y,B in enumerate(D):
    if x==y:continue
    V=[g for g in A if any((g>>y&1)==(h>>x&1)and(g&h).bit_count()<=2-(g>>y&1)for h in B)]
    if not V:return 'excluded',None
    if len(V)<len(A):D[x]=A=V;diff=True
  if not diff:break
 if any(len(V)>1 for V in D):return 'nonunique',tuple(map(len,D))
 return 'full',tuple(d[0]for d in D)
def outer(i,mp,j,opp,T,m,gg):
 I,K=mp[2],opp[2];L=len(I);N=len(boards[i][1]);N2=len(boards[j][1]);u=[x for x in range(N)if x not in I];w=[x for x in range(N2)if x not in K]
 A=[(I+tuple(u)).index(x)for x in range(N)];B=[K.index(x)if x in K else N+w.index(x)for x in range(N2)]
 def opts(id,mp,A):
  C,X=data(id);Z=defaultdict(set)
  for M,t in X:
   if min(t)<2:continue
   key=fp(t,M,mp);Z[key].add(lifted(M,A))
  return Z
 X=opts(i,mp,A);Y=opts(j,opp,B);Z=[]
 req=[1<<x|1<<y for x,y in combinations(range(len(T)),2)if (m[x]&m[y]).bit_count()==2-((m[x]>>y)&1)]
 for key in sorted(X.keys()&Y.keys()):
  for a in sorted(X[key]):
   for b in sorted(Y[key]):
    M=a|b
    if any(M&z==z for z in req)or any((M&g).bit_count()>2-(M>>x&1)for x,g in enumerate(m)):continue
    Z.append((M,key[0]))
 assert len(Z)==len(set(Z))
 C=list(zip(*T));tabs=[]
 for (x,y),g in zip(combinations(range(4),2),gg):
  pop=v.pop(g,0);U=Counter(zip(C[x],C[y]));tab=[[pop[a][b]-U[a,b]for b in range(4)]for a in range(4)]
  if any(q<0 for row in tab for q in row):return 'pairpop',len(Z),None
  tabs.append(tab)
 rows=list(v.lines(m,C,Z,tabs));q=v.elim(rows,None,len(Z))
 return q,len(Z),rows

def prices():
 out={}
 for p in sorted(HH.glob('prices-*.txt')):
  rows=json.loads(zlib.decompress(base64.b85decode(''.join(p.read_text().split()).encode())))
  for i,g,xy in rows:
   assert i not in out;k=0;pr=[]
   for dx,v in xy:k+=dx;pr.append((k,v))
   out[i]=[g,pr]
 return out
def checkbranch(i,mp,j,m2,T,D,stats):
 a,m=getmatrix(T,D);stats[a]+=1
 if a=='excluded':return
 if a=='full':
  gg=get(i,0)[0][0];r,n,_=outer(i,mp,j,m2,T,m,gg)
  assert r in ('inconsistent','negative','contained','pairpop'),('open',i,j,n,r)
  stats['full:'+r]+=1;stats['exterior-columns']+=n;return
 assert a=='nonunique'
 x=min((len(d),x) for x,d in enumerate(D) if len(d)>1)[1]
 for g in D[x]:
  E=D[:];E[x]=[g];checkbranch(i,mp,j,m2,T,E,stats)
def main():
 global boards
 boards=c.domain('22');pr=prices();assert len(pr)==365 and all(0<=i<len(boards)for i in pr)
 pool=[];count=Counter();cn=tn=0;minimum=None
 for i,(o,m)in enumerate(boards):
  C,X=data(i);M=list(v.cats(o,C));assert len(M)==1
  rr=list(v.lines(m,C,X,M[0]));s=v.elim(rr,None,len(X));cn+=len(X)
  if s is not None:assert i not in pr;count[s]+=1
  elif i in pr:
   g,t=v.price(rr,len(X),pr[i]);tn+=t;count['price']+=1;minimum=min(g,minimum)if minimum is not None else g
  else:pool.append(i)
 assert count==Counter(inconsistent=748,contained=14,price=365) and (len(pool),cn,tn,minimum)==(65,956769,50920,1)
 print('primary',dict(count),'kept',len(pool),'columns',cn,'price-terms',tn,'min',minimum,flush=True)
 stats=Counter();edges=0
 for ix,i in enumerate(pool):
  mp,options=targets(i,pool)
  for axes in options.values():
   for j,m2 in axes:
    edges+=1;T,D=align(i,mp,j,m2);checkbranch(i,mp,j,m2,T,D,stats)
  if ix%10==0:print('paired',ix+1,edges,dict(stats),flush=True)
 assert edges==2218
 print('pairs',edges,'all branches',dict(stats),flush=True)
 print('PASS: the rank-38 four-contact graph contains no four-cycle.')
if __name__=='__main__':main()
