"""Independent standard-library integer verifier for the 32-point last panels."""
import itertools
from collections import defaultdict
ids=lambda n:[i for i in range(32)if n>>i&1]
def data(v,facts):
 cms,bxs,fas,FPT,pop,row=facts;
 cid=v[0];T=v[1:33];N,P=v[33:35];H=v[35:];assert len(H)==32
 Z=[0,0,0,1,-1,1,-1,2,-2,0];mm=[sum(1<<i for i,x in enumerate(T)if x==t)for t in range(10)]
 fs=fas[cid]+[0]*16; ds=lambda i:(3 if i==0 else -(H[i]&1))-(3 if i==1 else -(H[i]>>1&1))
 F=[ds(i)-2*fs[i]-(((P>>i&1)-(N>>i&1))+(3 if i==2 else -(H[i]>>2&1)))for i in range(32)]
 nm=[sum(1<<i for i,x in enumerate(F)if x==s)for s in (1,-1)]
 ep=[sum((H[i]&n).bit_count()for i in ids(n))//2 for n in nm]
 co={(i,j):2-(H[i]>>j&1)-(H[i]&H[j]).bit_count()for i in range(32)for j in range(i)}
 req=[14-h.bit_count()for h in H];bad=[sum((co[max(i,j),min(i,j)]==0)<<j for j in range(32)if i!=j)for i in range(32)]
 groups=defaultdict(list)
 for o in range(65536):
  ex=o<<16;ix=ids(ex);plus=(ex&P).bit_count();minus=(ex&N).bit_count()
  if plus>5 or minus>3 or any(bad[i]&ex or req[i]<=0 for i in ix):continue
  ban=0
  for i in ix:ban|=bad[i]
  groups[plus-minus].append((ex,ban))
 out=[];X0=(1<<16)-1
 for t in range(2,10):
  if mm[t].bit_count()>=pop[t]:continue
  for f in FPT[cid][t]:
   a=f&1;b=f>>1&1;x=f>>2&1; fv=-a+b+x
   if -a+b+2*x!=Z[t]or abs(fv)>1:continue
   l=ids(f)
   if any(bad[i]&f or req[i]<=0 for i in l):continue
   for ex,ban in groups[2-(f&P).bit_count()+(f&N).bit_count()]:
    if ban&f:continue
    h=f|ex;iis=ids(h)
    if (h&N).bit_count()>3:continue
    if any((H[i]&h).bit_count()>2-(h>>i&1)for i in range(32)):continue
    if t!=9 and any((h&mm[u]).bit_count()>row[t][u]for u in range(10)):continue
    if any(T[i]!=9 and (H[i]&mm[t]).bit_count()>=row[T[i]][t]for i in iis):continue
    if fv and ep[int(fv<0)]+(h&nm[int(fv<0)]).bit_count()>4:continue
    out.append((h,t,fv))
 tags=[('count',)]+[('site',i)for i in range(32)]+[('pair',j,i)for(i,j),c in co.items()if c]+[('role',t)for t in range(10)]+[('sr',i,t)for i in range(32)if T[i]!=9 for t in range(10)if row[T[i]][t]-(H[i]&mm[t]).bit_count()>0]+[('F',0),('F',1)]+[('fi',i)for i in range(32)]
 rhs=[67]+req+[c for(i,j),c in co.items()if c]+[pop[t]-mm[t].bit_count()for t in range(10)]+[row[T[i]][t]-(H[i]&mm[t]).bit_count()for i in range(32)if T[i]!=9 for t in range(10)if row[T[i]][t]-(H[i]&mm[t]).bit_count()>0]+[13-m.bit_count()for m in nm]+[-4*F[i]-(H[i]&nm[0]).bit_count()+(H[i]&nm[1]).bit_count()for i in range(32)]
 pos={t:i for i,t in enumerate(tags)};assert len(pos)==len(rhs)
 def atoms():
  for h,t,fv in out:
   ii=ids(h);ks=[('count',),('role',t)]+[('site',i)for i in ii]+[('pair',i,j)for i,j in itertools.combinations(ii,2)]+[('sr',i,t)for i in ii if T[i]!=9]+([('F',int(fv<0))]if fv else[])
   yield [pos[z]for z in ks],[pos[('fi',i)]for i in ii]if fv else [],fv
 return rhs,len(out),atoms()
def check(rows,prices,facts):
 counts=[];gaps=[];assert len(rows)==len(prices)
 for v in sorted(rows):
  n,gap,pp=prices.pop(tuple(v));rhs,nc,atoms=data(v,facts);assert nc==n and gap>0
  y=[0]*len(rhs);assert len({a for a,w in pp})==len(pp)
  for i,w in pp:assert 0<=i<len(rhs)and type(w)==int;y[i]=w
  assert -sum(z*r for z,r in zip(y,rhs))==gap
  for ks,ki,s in atoms:assert sum(y[u]for u in ks)+s*sum(y[u]for u in ki)>=0
  counts.append(n);gaps.append(gap)
 assert not prices
 return len(counts),sum(counts),min(gaps)
