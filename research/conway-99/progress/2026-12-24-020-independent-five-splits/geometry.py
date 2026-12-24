
from itertools import combinations as C,permutations as P,product
from collections import Counter
from functools import cache,lru_cache
m0=[53,77,83,106,154,166,169,212];X=[[m0[i]>>j&1 for j in range(8)]for i in range(8)]
def opt(x):
 out=set();hits=0
 for A in P(range(8),3):
  # p full, q full, opposite missing diagonal in 1,2.
  for B in P(range(8),3):
   if not all(x[i][j]==int(k!=l or k==0)for k,i in enumerate(A)for l,j in enumerate(B)):continue
   hits+=1;rest=list(set(range(8))-set(B));R=list(set(range(8))-set(A));best=None
   for bb in P(rest):
    L=tuple(sum(x[r][j]<<k for k,j in enumerate(B+bb))for r in A+tuple(R))
    V=L[:3]+tuple(sorted(L[3:]))
    if best is None or V<best:best=V
   out.add(best)
 return hits,out
c1,a=opt(X);c2,b=opt(list(zip(*X)));mats=sorted(a|b);assert c1==c2==128 and a==b and len(mats)==16
print('full 7edge J',c1,c2,len(a),len(b),len(mats),mats,flush=True)
def ids(z):
 while z:
  t=z&-z;yield t.bit_length()-1;z-=t
mask=lambda xx:sum(1<<z for z in xx)
# 0:3 positives common,3:6 negatives common,6:11 f+,11:16 f-,16:21 h+,21:26 h-.
def embed(x,i):
 L=tuple(range(3))+tuple(range(6+10*i,11+10*i));M=tuple(range(3,6))+tuple(range(11+10*i,16+10*i));ad=[0]*26
 for k,r in enumerate(L):
  ad[r]|=mask(M[t]for t in ids(x[k]))
  for t in ids(x[k]):ad[M[t]]|=1<<r
 return ad
@cache
def boards(rr,cc):
 out=[]
 def f(i,C0,rows):
  if i==5:
   if max(C0)==0:out.append(tuple(rows))
   return
  for ys in C([j for j,v in enumerate(C0)if v],rr[i]):
   t=list(C0)
   for j in ys:t[j]-=1
   f(i+1,t,rows+[tuple(ys)])
 f(0,list(cc),[]);return tuple(out)
def build(l,r):
 e=[x|y for x,y in zip(embed(l,0),embed(r,1))]
 def exc(ad):return any((ad[i]&ad[j]).bit_count()>2-(ad[i]>>j&1)for i in range(26)for j in range(i))
 if exc(e):return
 J=63
 k=tuple((e[i]&J).bit_count() for i in range(26))
 if max(k[6:])>2:return
 for t in (0,):
  pp=[(-1,-1,-1,-1)]if not t else product(range(5),repeat=4)
  for x,y,u,v in pp:
   # F+ x -- H- y and F- u -- H+ v are the only own edges of D.
   a0=e.copy()
   if t:
    for i,j in [(6+x,21+y),(11+u,16+v)]:
     a0[i]|=1<<j;a0[j]|=1<<i
   dp=(k[6:11],k[11:16],k[16:21],k[21:26]);req=[tuple(w+int(t and i==end)for i,w in enumerate(lst))for end,lst in zip((x,u,v,y),dp)]
   if any(max(z)>2 for z in req)or exc(a0):continue
   def half(i,rows):
    A=(6,11)[i];B=(16,21)[i];a=[0]*26
    for j,yy in enumerate(rows):
     for u0 in yy:a[A+j]|=1<<(B+u0);a[B+u0]|=1<<(A+j)
    return a
   good=[]
   for i in (0,1):
    gg=[]
    for rows in boards(req[i],req[i+2]):
     a=half(i,rows);z=[v|w for v,w in zip(a0,a)]
     if not exc(z):gg.append(a)
    good.append(gg)
   for a,b in product(*good):
    E=tuple(x|y|z for x,y,z in zip(a0,a,b))
    if not exc(E):yield t,E
tot=Counter();out=[]
for i,l in enumerate(mats):
 for j,r in enumerate(mats[i:],i):
  dat=list(build(l,r));ct=Counter(t for t,E in dat)
  print('j7',i,j,ct,flush=True);tot.update(ct)
  out.extend((i,j,t,E)for t,E in dat)
print('TOTAL mother26',tot,len(out),flush=True)

import sys
@cache
def rowmask(x,B):
 return sum((x>>j&1)<<k for k,j in enumerate(ids(B)))
# A normalized unordered cut has its first P vertex in A.
s5=tuple(m for m in range(1024)if m.bit_count()==5)
As=[a for a in s5 if a&1];ls={a:tuple(ids(a))for a in s5};bb0=list(range(5))
T=set()
for mm in mats:
 for pi in P(range(5)):
  vv=tuple(sorted(sum((rr>>(c+3)&1)<<k for k,c in enumerate(pi))for rr in mm[3:]))
  T.add(vv)
print('private kernel templates',len(T),flush=True)
def graph(E):
 A=list(range(6,11))+list(range(21,26));B=list(range(11,21))
 return tuple(sum((E[i]>>j&1)<<k for k,j in enumerate(B))for i in A)
@cache
def center(X):
 XX=tuple(sum((X[i]>>j&1)<<i for i in range(10))for j in range(10));XX=tuple(XX)
 assert all(m.bit_count()==4 for m in X+XX);cuts=[]
 for a in As:
  ll=tuple((a&n).bit_count()for n in XX)
  if sum(max(0,k-2) for k in ll)!=5:continue
  need=mask(j for j,k in enumerate(ll)if k>2);eq=[j for j,k in enumerate(ll)if k==2]
  for ss in C(eq,5-need.bit_count()):
   b=need|mask(ss);assert b.bit_count()==5
   r=sorted(rowmask(X[i],b) for i in ls[a])
   if tuple(r)not in T:continue
   if tuple(sorted(rowmask(X[i],1023^b)for i in ls[1023^a]))not in T:continue
   cuts.append(a|(b<<10))
 assert cuts
 return tuple(cuts)
def clique(cuts):
 A=[mask(j for j,w in enumerate(cuts)if j!=i and 4<=(w&v).bit_count()<=6)for i,v in enumerate(cuts)]
 best=0
 def dfs(avail,n):
  nonlocal best
  best=max(n,best)
  while avail and n+avail.bit_count()>best:
   t=avail&-avail;avail-=t;dfs(avail&A[t.bit_length()-1],n+1)
 dfs((1<<len(cuts))-1,0);return best

@cache
def embeds():
 result={}
 pp=list(P(range(5)))
 for m in mats:
  ma=[[r>>i&1 for i in range(8)]for r in m]
  # index map private old rows/columns in desired order.
  for jj in pp:
   J=tuple(3+j for j in jj)
   h=tuple(mask(z for z,j in enumerate(J)if ma[i][j])for i in range(3))
   raw=tuple(mask(z for z,j in enumerate(J)if ma[i][j])for i in range(3,8))
   for ii in pp:
    c=tuple(raw[k]for k in ii)
    v=tuple(mask(z for z,k in enumerate(ii)if ma[3+k][j])for j in range(3))
    result.setdefault(c,set()).add(h+v)
 return {k:tuple(sorted(v))for k,v in result.items()}
dd=embeds();print('private fixed 5x5 completions',len(dd),Counter(map(len,dd.values())),flush=True)
def maked(X,cut):
 a,b=cut&1023,cut>>10;ab=ls[a];ac=ls[1023^a];bb=ls[b];bc=ls[1023^b]
 x=tuple(rowmask(X[i],b)for i in ab)
 y=tuple(mask(j for j,u in enumerate(ac)if X[u]>>v&1)for v in bc)
 oldf=dd[x];oldh=dd[y]
 def convert(q,lib):
  return mask(lib[j]for j in ids(q))
 A=ab;B=tuple(v+10 for v in bb);C0=tuple(v+10 for v in bc);D=ac
 def to(f,a,b):return tuple(convert(q,a if i>=3 else b)for i,q in enumerate(f))
 F=[to(f,A,B)for f in oldf];H=[to(h,C0,D)for h in oldh]
 res=set()
 for f,h in product(F,H):
  J=tuple(sorted(j|k for j,k in zip(f,h)))
  res.add(J)
 return res
@cache
def pairindex(q):
 # structural D pair mask on 190 pairs, retaining multiplicity by two bit planes on rest.
 return mask(j*(j-1)//2+i for i,j in C(list(ids(q)),2))
def charge(J):
 e=o=0
 for u in J:
  s=pairindex(u)
  if o&e&s:return None
  o|=e&s;e|=s
 return e,o
def budget(X):
 E=tuple(x<<10 for x in X)+tuple(mask(i for i,n in enumerate(X)if n>>j&1)for j in range(10))
 z=k=0
 for i,j in C(range(20),2):
  a=2-((E[i]>>j)&1)-(E[i]&E[j]).bit_count();v=1<<(j*(j-1)//2+i)
  assert a in(0,1,2)
  if a:z|=v
  if a==2:k|=v
 return z,k
def sub(b,w):
 o,t=b;p,q=w
 if (p&~o or q&~t):return
 return (o&~p)|(t&p&~q),t&~p
def oldJ(E):
 D=list(range(6,11))+list(range(21,26))+list(range(11,21))
 return tuple(mask(j for j,v in enumerate(D)if E[i]>>v&1)for i in range(6))
@cache
def options(X,cut):
 bud=budget(X); u=set()
 for J in maked(X,cut):
  w=charge(J)
  if w is not None and sub(bud,w)is not None:u.add(w)
 return sorted(u)
def compatible(v,w):return 4<=(v&w).bit_count()<=6
def rest(X,J0):
 c0=31|31<<10;cuts=center(X);assert c0 in cuts;bd=sub(budget(X),charge(J0));assert bd is not None
 vv=[(c,[w for w in options(X,c)if sub(bd,w)is not None])for c in cuts if compatible(c,c0)];vv=[(c,ws)for c,ws in vv if ws];top=0
 def dfs(k,used,b):
  nonlocal top
  top=max(len(used),top)
  if k==len(vv)or len(used)+len(vv)-k<=top:return
  c,ws=vv[k]
  if all(compatible(c,z)for z in used):
   for w in ws:
    u=sub(b,w)
    if u is not None:dfs(k+1,used+(c,),u)
  dfs(k+1,used,b)
 dfs(0,(),bd)
 return 1+top

def normalizeJ(n,rows):
 return min(tuple(sorted(mask(k for k,c in enumerate(p)if r>>c&1)for r in rows))for p in P(range(n)))
@cache
def recodes(n,p):
 return tuple(mask(k for k,c in enumerate(p)if z>>c&1)for z in range(1<<n))
def getmin():
 out={}
 for a in (4,5,6):
  b=10-a;c=8-a;d=8-b
  dic=out[a]={}
  for aa in C(range(8),a):
   A=set(aa);J=[i for i in range(8)if i not in A]
   for bb in C(range(8),b):
    B=set(bb);K=[i for i in range(8)if i not in B]
    e=sum(X[i][j]for i in J for j in K)
    if e<5:continue
    js=tuple(mask(k for k,j in enumerate(K)if X[i][j])for i in J)
    ds=[t.bit_count()for t in js]+[sum(X[i][j]for i in J)for j in K]
    c0=sum((4-u)*(3-u)//2 for u in ds)
    if c0>10:continue
    pat=normalizeJ(d,js);ww=tuple(mask(k for k,j in enumerate(bb)if X[i][j])for i in aa)
    for p in P(range(b)):
     mp=recodes(b,p);key=tuple(sorted(mp[z]for z in ww))
     dic.setdefault(key,{})[pat]=c0
 print('full C8 kernel profile counts',[(a,len(d))for a,d in out.items()],flush=True)
 return out
# cache actual code host for every cardinality.
DI=getmin();assert [(a,len(DI[a]))for a in (4,5,6)]==[(4,2520),(5,7772),(6,90)]
ls0={a:tuple(ids(a))for a in range(1024)};As0=[a for a in range(1024)if a&1 and a.bit_count()in(4,5,6)]
@cache
def allcuts(X):
 XX=tuple(mask(i for i,n in enumerate(X)if n>>j&1)for j in range(10));ret={}
 for a in As0:
  A=ls0[a];ac=ls0[1023^a];bsize=10-len(A);mm=DI[len(A)]
  ds=tuple((a&x).bit_count()for x in XX)
  e=2*bsize-8+sum(max(0,v-2)for v in ds)
  if not 5<=e<=7:continue
  req=mask(i for i,d in enumerate(ds)if d>2);free=[i for i,d in enumerate(ds)if d==2];cnt=bsize-req.bit_count()
  if cnt<0 or cnt>len(free):continue
  for q in C(free,cnt):
   b=req|mask(q);bc=ls0[1023^b]
   k0=tuple(sorted(rowmask(X[i],b)for i in A))
   f=mm.get(k0)
   if not f:continue
   h=mm.get(tuple(sorted(rowmask(XX[i],1023^a)for i in bc)))
   if not h:continue
   t=f.keys()&h.keys()
   if t:ret[a|b<<10]=min(f[y] for y in t)
 return ret
def six(X,J0):
 v0=31|31<<10;sc=allcuts(X);assert sc.get(v0)==4
 bd=sub(budget(X),charge(J0));assert bd is not None
 vv=[]
 for v,p in sc.items():
  if not compatible(v,v0):continue
  w=([w for w in options(X,v)if sub(bd,w)is not None]if p==4 else[None])
  if w:vv.append((v,p,w))
 vv.sort(key=lambda k:k[1])
 def dfs(i,used,board,usedp):
  if len(used)==6:return used,usedp
  n=6-len(used)
  if i+n>len(vv)or usedp+sum(vv[j][1]for j in range(i,i+n))>30:return
  v,p,ops=vv[i]
  if usedp+p<=30 and all(compatible(v,z)for z in used):
   for w in ops:
    new=board if w is None else sub(board,w)
    if new is not None:
     x=dfs(i+1,used+(v,),new,usedp+p)
     if x:return x
  return dfs(i+1,used,board,usedp)
 return dfs(0,(v0,),bd,4)

from functools import lru_cache
# For a fixed private block, realize all actual C8 embeddings cheaply by subtracting its six-site complement.
# Compute list of ordered PRIVATE column images whose available old eight row signatures include each desired row with multiplicity.
@cache
def coldeck(b):
 DD=[]
 for bb in P(range(8),b):
  K=tuple(j for j in range(8)if j not in bb)
  masks=tuple(mask(k for k,j in enumerate(bb)if X[i][j])for i in range(8))
  DD.append((bb,K,masks))
 return DD
@cache
def shuffJ(rows,d):
 n=len(rows);pp=[]
 # return all reorderings of six common sites putting their true pattern in canonical order.
 best=None
 for p in P(range(d)):
  mp=recodes(d,p);k0=tuple(mp[z]for z in rows);kk=tuple(sorted(k0))
  if best is None or kk<best:best=kk;pp=[]
  if kk!=best:continue
  for y in P(range(n)):
   if tuple(k0[i]for i in y)==kk:pp.append((y,p))
 return best,tuple(pp)
@cache
def oldlist(a,rows):
 # Normalize Y sorted private rows only; tied rows will be assigned in all ways.
 b=10-a;v=[[]for i in range(1<<b)]
 for j,r in enumerate(rows):v[r].append(j)
 types=tuple((i,len(h))for i,h in enumerate(v)if h)
 data=set();all8=tuple(range(8))
 for bb,K,ww in coldeck(b):
  if any(ww.count(r)<m for r,m in types):continue
  ix={r:[j for j in all8 if ww[j]==r] for r,m in types}
  vals=[P(ix[r],n)for r,n in types]
  for y in product(*vals):
   aa=tuple(j for group in y for j in group)
   J=tuple(j for j in all8 if j not in aa)
   jmat=tuple(mask(k for k,j in enumerate(K)if X[i][j])for i in J)
   degrees=[r.bit_count()for r in jmat]+[sum(X[i][j]for i in J)for j in K]
   cost=sum((4-d0)*(3-d0)//2 for d0 in degrees)
   if cost>10:continue
   canon,ms=shuffJ(jmat,len(K))
   nrows=[ww[k]for k in J];nbits=[mask(k for k,i0 in enumerate(aa)if X[i0][col])for col in K]
   for si,sj in ms:
    sig=tuple(nrows[k]for k in si)+tuple(nbits[k]for k in sj)
    data.add((cost,canon,sig))
 return tuple(sorted(data))
@cache
def suball(X0,c):
 a,b=c&1023,c>>10;A=ls0[a];N=ls0[b];Ac=ls0[1023^a];Nc=ls0[1023^b];X1=tuple(mask(k for k,n in enumerate(X0)if n>>j&1)for j in range(10))
 def left(rows,cc,oldp,oldn):
  yy=tuple(rowmask(t,cc)for t in rows);pos=sorted(range(len(yy)),key=lambda i:yy[i]);o=oldlist(len(yy),tuple(sorted(yy)));a0=tuple(oldp[i] for i in pos);kup={}
  for co,shape,seq in o:
   ids0=tuple(mask((oldn if j<len(shape)else a0)[z]for z in ids(v))for j,v in enumerate(seq))
   kup.setdefault((co,shape),set()).add(ids0)
  return kup
 f=left([X0[z]for z in A],b,A,tuple(k+10 for k in N))
 h=left([X1[z]for z in Nc],1023^a,tuple(k+10 for k in Nc),Ac)
 b0=budget(X0);o=set()
 for co,shape in f.keys()&h.keys():
  for v,w in product(f[co,shape],h[co,shape]):
   J=tuple(x|y for x,y in zip(v,w));pot=charge(J)
   if pot is None or sub(b0,pot)is None:continue
   o.add((co,pot))
 return tuple(sorted(o))
def f6(X0,JJ,cut):
 sc=allcuts(X0);bd=sub(budget(X0),charge(JJ));assert cut in sc and sc[cut]==4
 arr=[]
 for w,cost in sc.items():
  if not compatible(cut,w):continue
  if cost==4:sup=[(4,p)for p in options(X0,w)]
  else:sup=suball(X0,w)
  sup=[(co,p)for co,p in sup if sub(bd,p)is not None]
  if sup:arr.append((w,sup,min(c for c,p in sup)))
 arr.sort(key=lambda r:r[2]);best=None
 def dfs(i,us,bb,t):
  if len(us)>=6:return us,t
  n=6-len(us)
  if len(arr)-i<n or t+sum(arr[j][2]for j in range(i,i+n))>30:return
  u,mo,_=arr[i]
  if all(compatible(u,v)for v in us):
   for co,p in mo:
    if t+co>30:continue
    nf=sub(bb,p)
    if nf is not None:
     res=dfs(i+1,us+(u,),nf,t+co)
     if res:return res
  return dfs(i+1,us,bb,t)
 return dfs(0,(cut,),bd,4)

from time import monotonic
acc=Counter();left=[];tm=monotonic()
begin,end=map(int,sys.argv[1:]) if len(sys.argv)>1 else(0,len(out))
ref={(0,14500):(13814,593,93),(14500,30000):(14881,471,148),(30000,44000):(13475,393,132),(44000,57920):(13338,441,141),(0,57920):(55508,1898,514)}
assert (begin,end)in ref and len(out)==57920
for i in range(begin,end):
 l,r,t,E=out[i];X0=graph(E);J0=oldJ(E)
 # Six physical decompositions would require at least three seven-edge ones.
 if clique(center(X0))<3 or rest(X0,J0)<3:acc['no-three']+=1;continue
 if not six(X0,J0):acc['first6']+=1;continue
 rr=f6(X0,J0,31|31<<10)
 if rr is None:acc['exact']+=1
 else:
  acc['maybe']+=1;left.append(i)
  if len(left)<3:print('res',i,rr,flush=True)
 if (acc['exact']+len(left))%20==0:print('joint',i,acc,round(monotonic()-tm,2),flush=True)
assert not left and (acc['no-three'],acc['first6'],acc['exact'])==ref[begin,end]
print('PASS',begin,end,'all physically compatible six-decomposition candidates rejected:',dict(acc),flush=True)
