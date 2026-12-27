"""Exact compatibility of two 016 cores with a common one-edge diagram."""
from itertools import combinations, permutations, product
from collections import Counter
from functools import lru_cache
from math import comb
R=(53,77,83,106,154,166,169,212)
N=tuple(r<<8 for r in R)+tuple(sum(((r>>j)&1)<<i for i,r in enumerate(R)) for j in range(8))
V=range(16);F=(1<<16)-1
def bit(s,i):return s>>i&1
def ed(i,j):return bit(N[i],j)
def bm(xs):return sum(1<<v for v in xs)
def members(s):return [v for v in V if bit(s,v)]
def sz(i,j): return sum((N[i]&N[v]).bit_count()-1 for v in range(8) if v!=i and ed(j,v))
sh=[]
for p,b in permutations(range(8),2):
 for q,y in permutations(range(8,16),2):
  if (N[p]&N[b]).bit_count()!=(1) or (N[q]&N[y]).bit_count()!=1:continue
  if ed(p,q) and not(ed(p,y) or ed(b,q) or ed(b,y)):sh.append((p,q,b,y))
assert len(sh)==16
# All shore-preserving symmetries of the positive deficiency 8-cycle that lift.
cy=(0,3,7,6,2,5,1,4);gg=[]
for off,sg in product(range(8),(-1,1)):
 pi={cy[k]:cy[(off+sg*k)%8] for k in range(8)}
 for j in range(8,16):
  m=bm(pi[k] for k in members(N[j]))
  if m not in N[8:]:break
  pi[j]=N.index(m,8)
 else:
  assert len(set(pi.values()))==16
  assert all(ed(i,j)==ed(pi[i],pi[j]) for i,j in combinations(V,2))
  gg.append(pi)
reps=sorted(set(min(tuple(t[v] for v in s)for t in gg) for s in sh))
assert len(reps)==2 and sorted(sz(p,q)for p,q,b,y in reps)==[2,3]
# Full mask of neighbors of one neutral outside station in an 016.
ext=[]
for h in range(3):
 for pos,neg in product(combinations(range(8),h),combinations(range(8,16),h)):
  vs=pos+neg; w=bm(vs)
  if any((N[i]&N[j]).bit_count()>=2-ed(i,j)for i,j in combinations(vs,2)):continue
  if all((N[i]&w).bit_count()<=2-bit(w,i)for i in V):ext.append(w)
def solve(x,y,one=False,collect=None):
 cores=(x,y); S=tuple(bm(v)for v in cores); prs=tuple(tuple(members(F^s))for s in S)
 tags=[(b,i)for b in (0,1)for i in prs[b]]
 ds=[]
 for b,i in tags:
  need=bm(v for a,v in zip(cores[b],cores[1-b])if ed(i,a))
  ds.append([w for w in ext if w&S[1-b]==need and
    all((N[i]&N[a]).bit_count()+(w&N[v]&(F^S[1-b])).bit_count()<=2-ed(i,a)
      for a,v in zip(cores[b],cores[1-b]))])
 @lru_cache(None)
 def ok(k,l,w,t):
  b,i=tags[k]; c,j=tags[l]
  if b==c:
   return not(ed(i,j) and w.bit_count()==4 and t.bit_count()==4) and ((N[i]&N[j]).bit_count()+(w&t&(F^S[1-b])).bit_count()<=2-ed(i,j))
  return bit(w,j)==bit(t,i) and (w&N[j]).bit_count()+(t&N[i]&(F^S[b])).bit_count()<=2-bit(w,j)
 def rec(d):
  while True:
   changed=False
   for k in range(len(tags)):
    z=[w for w in d[k] if all(k==l or any(ok(k,l,w,t) for t in d[l])for l in range(len(tags)))]
    if not z:return 0
    if len(z)!=len(d[k]):changed=True;d[k]=z
   if not changed:break
  opts=[(len(z),k)for k,z in enumerate(d)if len(z)>1]
  if not opts:
   if collect is not None:collect.append(tuple(z[0]for z in d[:len(prs[0])]))
   return 1
  _,k=min(opts);out=0
  for w in d[k]:
   dd=d[:];dd[k]=[w];out+=rec(dd)
   if one and out:break
  return out
 return rec(ds)

# Independently assemble all exterior masks and evaluate each board by bitsets.
import json,gzip,base64,sys
from pathlib import Path
xx=yy=(3,14,0,15);p,q,b,y=xx
assert sz(p,q)==2
assert any(tuple(t[v]for v in xx)==z for z in reps for t in gg)
boards=[];assert solve(xx,yy,collect=boards)==3600 and len(set(boards))==3600
S=bm(xx);priv=[v for v in V if v not in xx];ll={**dict(zip(yy,xx)),**dict(zip(priv,range(16,28)))}
V28=range(28);fsg=[1]*8+[-1]*8+[0]*12;gsg=[0]*28
for k in V:gsg[ll[k]]=1 if k<8 else -1
seed=[0]*28
for i,j in combinations(V,2):
 if ed(i,j):
  for a0,b0 in ((i,j),(ll[i],ll[j])):
   seed[a0]|=1<<b0;seed[b0]|=1<<a0
def gmask(w):return bm(ll[k]for k in members(w))
ggmask=[gmask(w)for w in ext]
cols=sorted(set(a0|b0 for a0 in ext for b0 in ggmask if a0&S==b0&S))
assert len(cols)==3477
All=(1<<len(cols))-1
def cmake(pred):return sum((1<<k) for k,v in enumerate(cols) if pred(v))
P=[cmake(lambda v:bit(v,k)) for k in V28]
high=[cmake(lambda v:(v&F).bit_count()==4),cmake(lambda v:(v&gmask(F)).bit_count()==4)]
W0=[-bit(w,q)+bit(w,b)-bit(w,y) for w in cols]
W1=[-bit(w,p)-bit(w,q)-z for w,z in zip(cols,W0)]
Wy=[(sum(1<<k for k,v in enumerate(W)if v>0),sum(1<<k for k,v in enumerate(W)if v<0))for W in (W0,W1)]
unit=(sum(1<<k for k in range(len(cols))if max(abs(W0[k]),abs(W1[k]))<=1))
pairs=list(combinations(V28,2)); rows=[All]+P+[P[i]&P[j]for i,j in pairs]+[u for t in Wy for u in t]
assert len(rows)==411
receipt=json.loads(gzip.decompress(base64.b64decode(Path(sys.argv[1]).read_bytes())))
def mat(seq):
 G=seed[:]
 for i,w in zip(priv,seq):
  a=gmask(w&~S)
  G[i]|=a
  for j in priv:
   if bit(w,j):G[ll[j]]|=1<<i
 return G
def scalar(G):
 dq=lambda i,k:3*(i==k)-bit(G[k],i)
 A0=[fsg[i]+gsg[i]+dq(i,q)-dq(i,b)+dq(i,y)for i in V28]
 A1=[dq(i,p)+dq(i,q)-v for i,v in enumerate(A0)]
 return A0,A1
def ge23(ls):
 a=b=c=0
 for t in ls:
  c|=b&t;b|=a&t;a|=t
 return b,c
def touch(G,X):return sum((G[i]&X).bit_count() for i in V28 if bit(X,i))
def union(rs):
 s=0
 for t in rs:s|=t
 return s
fallback={}
def classify(seq):
 G=mat(seq);T0,T1=scalar(G)
 Y=[]; extras=[]
 for t in T0,T1:
  pp=bm(i for i in V28 if t[i]>0);mm=bm(i for i in V28 if t[i]<0)
  if any(abs(i)>1 for i in t) or touch(G,pp)!=2 or touch(G,mm) or pp.bit_count()>5 or mm.bit_count()>16:return '121'
  Y.append((pp,mm));extras.extend([5-pp.bit_count(),16-mm.bit_count()])
 active=unit
 mu=[2-bit(G[i],j)-(G[i]&G[j]).bit_count()for i,j in pairs]
 assert min(mu)>=0
 for i in V28:
  s,t=ge23(P[j] for j in V28 if bit(G[i],j));active&=~(t|(s&P[i]))
  for h,msk in enumerate((F,gmask(F))):
   if not bit(msk,i) and (G[i]&msk).bit_count()==4:active&=~(high[h]&P[i])
 for (pp,mm),(wp,wm)in zip(Y,Wy):
  active&=~(wp&union(P[j]for j in V28 if bit(pp,j)))
  active&=~(wm&union(P[j]for j in V28 if bit(mm,j)))
 rhs=[71]+[14-z.bit_count() for z in G]+mu+extras
 assert min(rhs)>=0 and len(rhs)==len(rows)
 active&=~union(rc for rc,n in zip(rows,rhs)if n==0)
 if any(n>0 and not(active&rc) for rc,n in zip(rows,rhs)):return 'zero'
 key=','.join(map(str,seq))
 if key not in receipt:
  fallback[key]=(seq,G,(T0,T1),active)
  return 'deep'
 price=receipt[key];assert len(set(i for i,v in price))==len(price)
 assert all(isinstance(i,int) and 0<=i<411 and isinstance(v,int) and v for i,v in price)
 # Partition surviving columns by the small subsets of flags in the price.
 masses={0:active}
 for i,value in price:
  new={}
  for n,aa in masses.items():
   for h,bb in ((n,aa&~rows[i]),(n+value,aa&rows[i])):
    if bb:new[h]=new.get(h,0)|bb
  masses=new
 assert not masses or min(masses)>=0
 assert sum(rhs[i]*v for i,v in price)<0
 return 'price'
hist=Counter(classify(s)for s in boards)
print("28-station and 71-exterior census:",hist,flush=True)

assert hist=={'121':2095,'zero':1307,'price':195,'deep':3} and len(receipt)==195
deep=json.loads(gzip.decompress(base64.b64decode(Path(sys.argv[2]).read_bytes())))
assert set(deep)==set(fallback)
from itertools import combinations_with_replacement as cwr
def rowsigns(v):
 return bm(i for i,y in enumerate(v)if y>0),bm(i for i,y in enumerate(v)if y<0)
def itbits(s):
 while s:
  t=s&-s;yield t.bit_length()-1;s-=t
tot=Counter()
for key,(ss,G,vecs,active) in fallback.items():
 masks2=sorted(cols[i]for i in itbits(active))
 def close28(c):
  w0=-bit(c,q)+bit(c,b)-bit(c,y);w1=-bit(c,p)-bit(c,q)-w0
  for t,w,iso in zip(vecs,(w0,w1),(y,b)):
   pos,neg=rowsigns(t)
   for h1,h2 in ((p,q),(p,iso),(q,iso)):
    assert not(G[h1]&G[h2]&~neg)
    if w!=-1 and bit(c,h1) and bit(c,h2):return False
   if w>0:
    if c&(G[p]|G[q])&~neg:return False
    if (c&G[iso]&neg).bit_count()>1 or (c&G[iso]&~(pos|neg)).bit_count()>1:return False
   if w<0 and (c&pos).bit_count()>2:return False
  return True
 masks2=[c for c in masks2 if close28(c)]
 def W(c):
  z=-bit(c,q)+bit(c,b)-bit(c,y)
  return z,-bit(c,p)-bit(c,q)-z
 cand=[[c for c in masks2 if W(c)[j]>0]for j in (0,1)]
 assert list(map(len,cand))==[8,8]
 open0=[c for c in masks2 if max(W(c))<=0]
 choice={}
 for X,Z in product(cwr(cand[0],2),cwr(cand[1],2)):
  for zz in ([Z]if Z[0]==Z[1]else[Z,Z[::-1]]):
   names=X+zz;H=G[:]+list(names)
   for k,col in enumerate(names,28):
    for i in itbits(col):H[i]|=1<<k
   for i,j in [(28,30),(29,31)]:H[i]|=1<<j;H[j]|=1<<i
   pairs32=list(combinations(range(32),2))
   mu=[2-bit(H[i],j)-(H[i]&H[j]).bit_count()for i,j in pairs32]
   if min(mu)<0:continue
   vec32=[vecs[0]+[1,1,-1,-1],vecs[1]+[-1,-1,1,1]]
   ok=True
   for vi in vec32:
    pos,neg=rowsigns(vi)
    for i in range(32):
     zp=(H[i]&pos).bit_count();dn=(H[i]&neg).bit_count()
     if (vi[i]<0 and (zp!=2 or dn)) or (vi[i]>0 and dn>6+zp) or (vi[i]==0 and zp>3):ok=False
    for i,j in combinations(itbits(pos),2):
     cap=1 if (i in (p,q))==(j in(p,q)) else 2
     if (H[i]&H[j]&neg).bit_count()>cap or (H[i]&H[j]&~(pos|neg)).bit_count()>2-bit(H[i],j)-cap:ok=False
   if ok:choice[names]=(H,vec32,mu)
 tot['32 boards']+=len(choice)
 seenprices=set()
 for names,(H,vec32,mu)in choice.items():
  pairs32=list(combinations(range(32),2));pn={t:33+i for i,t in enumerate(pairs32)}
  vs32=[rowsigns(v0)for v0 in vec32];sr=[];rhs=[67]+[14-h.bit_count()for h in H]+mu
  for pos,neg in vs32:
   rhs.append(16-neg.bit_count());extra=[]
   for i,j in combinations(itbits(pos),2):
    cap=1 if (i in(p,q))==(j in(p,q)) else 2
    extra.append((i,j,cap))
    rhs.append(cap-(H[i]&H[j]&neg).bit_count())
   sr.append(extra)
  assert min(rhs)>=0 and len(rhs)==551
  zero=bm(i for i,v1 in enumerate(rhs)if v1==0);need=bm(i for i,v1 in enumerate(rhs)if v1>0)
  hhmask=[bm(i for i in range(32)if not bit(F,i) and (H[i]&F).bit_count()==4),
   bm(i for i in range(32)if not bit(gmask(F),i) and (H[i]&gmask(F)).bit_count()==4)]
  ppkey=','.join(map(str,names));price=deep[key].get(ppkey);reached=0;mn=None
  if price is not None:
   assert len(set(i for i,v1 in price))==len(price) and all(isinstance(v1,int) and v1 and 0<=i<551 for i,v1 in price)
   assert len(price)==5 and all(abs(v1)==1 for i,v1 in price) and sum(rhs[i]*v1 for i,v1 in price)==-2
  for c in open0:
   w=W(c)
   for top in range(16):
    n=c|(top<<28)
    if any((h&n).bit_count()>2-bit(n,i)for i,h in enumerate(H)):continue
    if any((n&hhmask[j]) and (c&ss).bit_count()==4 for j,ss in enumerate([F,gmask(F)])):continue
    tmp=1|(n<<1)
    for i,j in combinations(itbits(n),2):tmp|=1<<pn[i,j]
    if tmp&zero:continue
    for j,((pos,neg),v0) in enumerate(zip(vs32,w)):
     np=(n&pos).bit_count();nn=(n&neg).bit_count()
     if not(-1<=v0<=0) or (v0<0 and (np!=2 or nn)) or (v0==0 and nn>2+np):break
     off=529+j*11
     if v0<0:tmp|=1<<off
     for a1,(i,i2,cap) in enumerate(sr[j],1):
      if bit(n,i) and bit(n,i2):
       if v0<0:tmp|=1<<(off+a1)
       elif 2-bit(H[i],i2)-cap==0:break
     else:continue
     break
    else:
     if tmp&zero:continue
     reached|=tmp
     if price is not None:
      z=sum(v1*bit(tmp,i) for i,v1 in price)
      mn=z if mn is None else min(mn,z)
  if reached&need!=need:tot['zero']+=1
  else:
   assert price is not None and mn is not None and mn>=0,(key,names,mn)
   tot['price']+=1;seenprices.add(ppkey)
 assert seenprices==set(deep[key])
print('32-station and 67-exterior census:',tot,flush=True)
assert tot=={'32 boards':40,'zero':33,'price':7}

from fractions import Fraction as FF
den=5249615071054262472021579722018949512283544694238991794794060703499799
C0=FF(2539138626979386265937785020714142854752866498992118913878998875384064739,den)
q0=FF(16770769379814351127313720933763940572319484235017814675289744492909600,den)
for k in range(100):
 for t in range(6):assert 5*k+t<=5*(1+comb(k,2)+k*t)
assert 4158//24==173 and 24>q0 and 183<(4158+C0-259*q0)/(24-q0)<184
print("PASS: the one-edge four-product is excluded; D<=173 (no 228), D<=183 (with 228).")
