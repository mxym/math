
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
c1,a=opt(X);c2,b=opt(list(zip(*X)));mats=sorted(a|b);print('full 7edge J',c1,c2,len(a),len(b),len(mats),mats,flush=True)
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

@cache
def oriented(X,cut):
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
  J=tuple(j|k for j,k in zip(f,h))
  res.add(J)
 return res

JP=7;JN=56
LJ=tuple(sum(1<<(j+3) for j in range(3)if j!=i or i==0)for i in range(3))+tuple(sum(1<<i for i in range(3)if i!=j or i==0)for j in range(3))
ALLD=(1<<20)-1

def alternate(X,ja,jb,cA,cB):
 s=(cA&cB).bit_count()
 if s==5:return 0
 assert s in (4,6)
 # f on its owner D, old J sign +++---.  At s=4 use (−h) on complementary D, reversed J sign.
 tt=1 if s==6 else -1
 B0=cB if s==6 else (1<<20)-1-cB
 delta=[]
 for i in range(20):
  dd=1 if i<10 else -1;delta.append(dd*(((cA>>i)&1)-((B0>>i)&1)))
 vals=(1,1,1,-1,-1,-1)
 for i,j in enumerate(ja):
  if any(delta[y]==vals[i]for y in ids(j)):return None
 for i,j in enumerate(jb):
  if any(delta[y]==-tt*vals[i]for y in ids(j)):return None
 for i in range(10):
  if delta[i]and any(delta[j+10]==delta[i]for j in ids(X[i])):return None
 return tt

def node32(X,cA,ja,cB,jb):
 flag=alternate(X,ja,jb,cA,cB)
 if flag is None:return
 dd=tuple(x<<10 for x in X)+tuple(mask(i for i,n in enumerate(X)if n>>j&1)for j in range(10))
 groups=[]
 for c in (cA,cB):
  A=c&1023;B=c&~1023
  groups.append(((A,B),((1023<<10)^B,1023^A)))
 def rows(j,k,group):
  out=[]
  for i,nei in enumerate(j):
   al=[]
   for w in range(64):
    if flag==1 and w&(JN if i<3 else JP):continue
    if flag==-1 and w&(JP if i<3 else JN):continue
    u=(w&JP).bit_count();v=(w&JN).bit_count()
    if any((nei&p).bit_count()+u!=(nei&n).bit_count()+v or (nei&p).bit_count()+u>2 for p,n in group):continue
    if any((nei&dd[d]).bit_count()+sum((j[x]>>d)&1 for x in ids(LJ[i]))+sum((k[x]>>d)&1 for x in ids(w))>2-((nei>>d)&1) for d in range(20)):continue
    if any((nei&k[x]).bit_count()+(LJ[x]&w).bit_count()>2-((w>>x)&1) for x in range(6)):continue
    al.append(w)
   if not al:return
   out.append(al)
  return out
 rows0=rows(ja,jb,groups[1]);cols0=rows(jb,ja,groups[0])
 if not rows0 or not cols0:return
 # Reserve literal pre-existing D and within-kernel common neighbors.
 rat=[[2-((LJ[i]>>j)&1)-(ja[i]&ja[j]).bit_count()-(LJ[i]&LJ[j]).bit_count()for j in range(6)]for i in range(6)]
 cat=[[2-((LJ[i]>>j)&1)-(jb[i]&jb[j]).bit_count()-(LJ[i]&LJ[j]).bit_count()for j in range(6)]for i in range(6)]
 ddpair=[[2-(ja[i]&jb[j]).bit_count() for j in range(6)]for i in range(6)]
 from functools import cache
 @cache
 def prefixes(j,i,word):return any((w&((1<<i)-1))==word for w in cols0[j])
 def dfs(words,col):
  i=len(words)
  if i==6:
   if any((col[i]&col[j]).bit_count()>cat[i][j]for i,j in C(range(6),2)):return
   if any((LJ[i]&col[j]).bit_count()+(LJ[j]&words[i]).bit_count()+((words[i]>>j)&1)>ddpair[i][j] for j in range(6)for i in range(6)):return
   yield words;return
  for v in rows0[i]:
   if any((v&w).bit_count()>rat[i][j]for j,w in enumerate(words)):continue
   nex=tuple(c|(((v>>j)&1)<<i)for j,c in enumerate(col))
   if all(prefixes(j,i+1,word)for j,word in enumerate(nex)):
    yield from dfs(words+(v,),nex)
 yield from dfs((),(0,)*6)

def physically32(X,c0,ja,c1,jb,w):
 # D = ten positive then ten negative. Actual (f,h) signs agree on cancelled J.
 base=[x<<10 for x in X]+[mask(i for i,n in enumerate(X)if n>>j&1)for j in range(10)]
 e=base+[ja[i]|(LJ[i]<<20)|(w[i]<<26) for i in range(6)]+[jb[j]|(LJ[j]<<26)|(mask(i for i in range(6)if w[i]>>j&1)<<20)for j in range(6)]
 for i in range(20):
  e[i]|=mask(20+j for j in range(6)if ja[j]>>i&1)|mask(26+j for j in range(6)if jb[j]>>i&1)
 pos=1023;neg=1023<<10;allD=pos|neg
 fs=[]
 for c,z in ((c0,20),(c1,26)):
  fs.extend([((c&pos)|(7<<z),(c&neg)|(56<<z)),((neg&~c)|(7<<z),(pos&~c)|(56<<z))])
 for pp,nn in fs:
  ss=pp|nn;zero=high=0;ht=[]
  for i in range(32):
   if 1<<i&ss:ht.append(-1);continue
   x=(e[i]&pp).bit_count()
   if x!=(e[i]&nn).bit_count() or x>2:return False
   ht.append(x)
   if x==2:high|=1<<i
   if x==0:zero|=1<<i
  if high.bit_count()>8 or zero.bit_count()>11 or any(e[i]&high for i in ids(high)):return False
  if sum((e[i]&zero).bit_count()for i in ids(zero))>10:return False
  rem=zero
  while rem:
   g=rem&-rem;f=g
   while f:
    v=f&-f;f-=v;j=v.bit_length()-1;h=e[j]&zero&~g;g|=h;f|=h
   if sum((e[j]&g).bit_count()for j in ids(g))!=2*g.bit_count()-2:return False
   rem&=~g
  for i,h in enumerate(ht):
   if h<0:continue
   # n_Z−n_H=3h−2 in the full graph at each zero.
   z=(e[i]&zero).bit_count();hh=(e[i]&high).bit_count();dd=3*h-2
   if z-hh>dd+8-high.bit_count() or z-hh<dd-11+zero.bit_count():return False
 # Both other axes from the four actual 016 lines have two decompositions.
 p0,m0=fs[0]
 for p,m in (fs[2],fs[3][::-1]):
  if (p0&m)|(m0&p):return False # cross-differences are signed unit
  pp=((p0&~p)|(m&~m0));nn=((m0&~m)|(p&~p0))
  s=pp.bit_count();assert s==nn.bit_count() and s in (10,11,12)
  deP=[(e[i]&pp).bit_count()for i in ids(pp)];deN=[(e[i]&nn).bit_count()for i in ids(nn)]
  if sum(deP)!=sum(deN) or sum(deP)%2:return False
  en=sum(deP)//2
  if en>{10:0,11:1,12:3}[s]:return False
  dd=sum(x*(x-1)//2 for x in deP+deN)
  budget=s*(s-1)-6*s-9*en-dd; above=s*s-19*s+99-5*en-dd
  for j in ids(((1<<32)-1)^(pp|nn)):
   own=e[j]&pp;opp=e[j]&nn;h=own.bit_count()
   if h!=opp.bit_count():return False
   budget-=h*(h-1)//2;above-=1 if h==0 else (h-1)*(h-2)//2 if h>=3 else 0
   if h==4 and s==10:return False
   if h==4 and s==11 and en==0 and all((e[k]&opp).bit_count()==1 for k in ids(own)) and all((e[k]&own).bit_count()==1 for k in ids(opp)):return False
  if budget<0 or above<0:return False
 return True

@cache
def alive2(X,cA,ja,cB,jb):return any(physically32(X,cA,ja,cB,jb,w)for w in node32(X,cA,ja,cB,jb))

def secondSignature(X,c,d):
 # positive side of signed d is P on ten first sites; compare both simultaneous owner choices.
 s=(c&d).bit_count()
 if s==5:return True
 if s==4:d^=(1<<20)-1;s=6
 assert s==6
 def J7(z):
  p=z&1023;n=z>>10
  if p.bit_count()!=3 or n.bit_count()!=3:return False
  rd=sorted((X[i]&n).bit_count()for i in ids(p));cd=sorted(sum((X[i]>>j)&1 for i in ids(p))for j in ids(n))
  return rd==cd==[2,2,3]
 return J7(c&d)and J7(((1<<20)-1)^(c|d))

def paircap(X,J0,goal=2):
 c0=31|(31<<10);bd=sub(budget(X),charge(J0));vv=[]
 for c in center(X):
  if not compatible(c,c0) or not secondSignature(X,c0,c):continue
  o=[]
  for j in oriented(X,c):
   w=charge(j)
   if w is None or sub(bd,w)is None:continue
   if alive2(X,c0,J0,c,j):o.append((j,w))
  if o:vv.append((c,o))
 vv.sort(key=lambda q:len(q[1]));maxseen=1
 def dfs(k,L,b):
  nonlocal maxseen
  maxseen=max(maxseen,1+len(L))
  if k>=len(vv)or 1+len(L)+len(vv)-k<=maxseen:return
  c,opts=vv[k]
  if all(compatible(c,d)and secondSignature(X,c,d)for d,_,_ in L):
   for j,w in opts:
    b2=sub(b,w)
    if b2 is not None and all(alive2(X,d,h,c,j)for d,h,_ in L):dfs(k+1,L+[(c,j,w)],b2)
  dfs(k+1,L,b)
 dfs(0,[],bd);return maxseen


def pairlist(X,J0):
 c0=31|(31<<10);bd=sub(budget(X),charge(J0));vv=[]
 for c in center(X):
  if not compatible(c,c0)or not secondSignature(X,c0,c):continue
  for j in oriented(X,c):
   w=charge(j)
   if w is None or sub(bd,w)is None:continue
   ms=[x for x in node32(X,c0,J0,c,j)if physically32(X,c0,J0,c,j,x)]
   if ms:vv.append((c,j,ms))
 return vv

ren=lambda v,p:mask(i for i,j in enumerate(p)if v>>j&1)

# Canonical colored graph word; individualize a tie and refine exhaustively.
def canon(E,sp):
 a=8-sp;sn=6-sp;groups=(tuple(range(sp)),tuple(range(sp,6)),tuple(range(6,6+a)),tuple(range(6+a,16)),tuple(range(16,16+a)),tuple(range(16+a,26)))
 def atom(G):
  while True:
   H=[];bs=[mask(x)for x in G]
   for g in G:
    if len(g)==1:H.append(g);continue
    t={}
    for v in g:t.setdefault(tuple((b&E[v]).bit_count()for b in bs),[]).append(v)
    H.extend(tuple(t[k])for k in sorted(t))
   if len(H)==len(G):break
   G=tuple(H)
  if len(G)==26:
   p=tuple(x[0]for x in G)
   return tuple(ren(E[v],p)for v in p),p
  i=min((i for i in range(len(G)) if len(G[i])>1),key=lambda j:len(G[j]))
  return min(atom(G[:i]+((v,),tuple(w for w in G[i] if w!=v))+G[i+1:]) for v in G[i])
 a0=[]
 for arr in ((0,1,2,3,4,5),(0,1,4,5,2,3),(1,0,3,2,5,4),(1,0,5,4,3,2)):
  # all nonempty current mothers balanced 3+3; general unbalanced orientations should keep split consistent.
  if sp!=sn and arr[0]!=0:continue
  k,p=atom(tuple(groups[i]for i in arr))
  a0.append(k)
 return min(a0)

from functools import cache
from collections import Counter,defaultdict
from itertools import product,combinations as C
import sys,base64,zlib,json
def ids(x):
 while x:
  u=x&-x;yield u.bit_length()-1;x-=u
mask=lambda it:sum(1<<i for i in it)
def ren(v,p):return mask(i for i,j in enumerate(p)if v>>j&1)
LJ=(56,40,24,7,5,3)
# fully fixed D / chosen J matrices, inter-J rows in natural lex part-pair order
def getE(X,J,bonds):
 e=[x<<10 for x in X]+[mask(i for i,x in enumerate(X)if x>>j&1)for j in range(10)]
 for a,js in enumerate(J):
  z=20+6*a
  e.extend(j|(LJ[i]<<z)for i,j in enumerate(js))
  for p in range(20):e[p]|=mask(z+i for i,j in enumerate(js)if j>>p&1)
 for (i,j),w in zip(C(range(len(J)),2),bonds):
  for k,r in enumerate(w):
   e[20+6*i+k]|=r<<(20+6*j)
   for h in ids(r):e[20+6*j+h]|=1<<(20+6*i+k)
 return tuple(e)
@cache
def ext26(X,c,j):
 e=getE(X,(j,),());fP=c&1023;fN=c&(1023<<10)
 p=tuple(range(20,26))+tuple(ids(fP))+tuple(ids(fN))+tuple(ids((1023<<10)^fN))+tuple(ids(1023^fP))
 E=tuple(ren(e[i],p)for i in p)
 for s,(r,o)in enumerate(((6,16),(16,6))):
  pp0=7|mask(range(r,r+5));high=mask(i for i in range(o,o+10)if (E[i]&pp0).bit_count()==2)
  if any(E[i]&high for i in ids(high)):return {}
 D=prep(E)
 if not D:return {}
 d=defaultdict(list)
 for w,t,u in D[0]:
  v=mask(p[k]for k in ids(w));dw=v&((1<<20)-1)
  if (dw&1023).bit_count()<4:d[dw].append(v>>20)
 return d
def allwordsG(X,cuts,Js,bonds,extra=False):
 e=getE(X,Js,bonds);n=len(e);full=(1<<n)-1
 ps=[(i,j)for j in range(n)for i in range(j+1)];rhs=[14-e[i].bit_count()if i==j else 2-((e[i]>>j)&1)-(e[i]&e[j]).bit_count()for i,j in ps]
 if min(rhs)<0:return [],e,ps,rhs,[]
 bf=[0]*n
 for i0,(i,j)in enumerate(ps):
  if not rhs[i0]:bf[i]|=1<<j;bf[j]|=1<<i
 fs=[];locals=[];alt=[]
 for a,c in enumerate(cuts):
  z=20+6*a
  fs.extend([((7<<z)|(c&1023),(56<<z)|(c&(1023<<10))),((7<<z)|((1023<<10)&~c),(56<<z)|(1023&~c))])
 for p,m in fs:
  ex=full^(p|m);h=[((e[i]&p).bit_count(),i)for i in ids(ex)]
  H=mask(i for k,i in h if k==2);Z=mask(i for k,i in h if k==0);glist=[];rem=Z
  if H.bit_count()>8 or Z.bit_count()>11 or any(e[i]&H for i in ids(H)):return [],e,ps,rhs,fs
  while rem:
   g=rem&-rem;fr=g
   while fr:
    u=fr&-fr;fr^=u;v=e[u.bit_length()-1]&Z&~g;g|=v;fr|=v
   if sum((e[i]&g).bit_count()for i in ids(g))!=2*g.bit_count()-2:return [],e,ps,rhs,fs
   glist.append(g);rem&=~g
  locals.append((p,H,glist))
 for i,j in C(range(len(cuts)),2):
  p0,m0=fs[2*i]
  for p,m in (fs[2*j],fs[2*j+1][::-1]):
   pp=(p0&~p)|(m&~m0);nn=(m0&~m)|(p&~p0);s=pp.bit_count()
   if s in(10,11) and not any(e[q]&pp for q in ids(pp)):alt.append((s,pp,nn))
 decks=[ext26(X,c,j)for c,j in zip(cuts,Js)];ws=[]
 for dv in set.intersection(*(set(d)for d in decks)):
  for jwords in product(*(d[dv]for d in decks)):
   q=dv|sum(r<<(20+6*i)for i,r in enumerate(jwords))
   if any(q&bf[i]for i in ids(q)) or any((q&e[i]).bit_count()>2-((q>>i)&1)for i in range(n)):continue
   def good():
    for p,H,Z in locals:
     t=(q&p).bit_count()
     if t==2 and q&H or t==0 and any((q&g).bit_count()>1 for g in Z):return False
    for s,p,m in alt:
     h=(q&p).bit_count();assert h==(q&m).bit_count()
     if h==4 and(s==10 or all((e[k]&m&q).bit_count()==1 for k in ids(p&q))and all((e[k]&p&q).bit_count()==1 for k in ids(m&q))):return False
    return True
   if good():ws.append(q)
 return ws,e,ps,rhs,fs

from math import comb
import base64,zlib,json
unpack=lambda x:json.loads(zlib.decompress(base64.b85decode(x)))
ps=[(i,j)for j in range(26)for i in range(j+1)];rm=[1<<i|1<<j for i,j in ps]
@cache
def extwords():
 @cache
 def cc(n,k):return tuple(mask(a)for a in C(range(n),k))
 V=[];ts=[]
 for i,j in product(range(3),repeat=2):
  for t,u in product(range(max(i,j),3),repeat=2):
   for x in product(*(cc(n,k)for n,k in zip((3,3,5,5,5,5),(i,j,t-i,t-j,u-i,u-j)))):
    V.append(sum(v<<sh for v,sh in zip(x,(0,3,6,11,16,21))));ts.append((t,u))
 n=len(V);sz=(n+7)//8;B=[bytearray(sz)for i in range(26)];flags=[[bytearray(sz)for t in range(3)]for s in (0,1)]
 for k,v in enumerate(V):
  j=k//8;u=1<<(k%8)
  for i in ids(v):B[i][j]|=u
  for s in (0,1):flags[s][ts[k][s]][j]|=u
 b=tuple(int.from_bytes(i,'little')for i in B);h=tuple(tuple(int.from_bytes(m,'little')for m in g)for g in flags)
 return V,ts,b,h
def prep(E):
 V,T,B,H=extwords();n=len(V);ava=(1<<n)-1;rhs=[];extra=[]
 for i,j in ps:
  v=14-E[i].bit_count()if i==j else 2-(E[i]>>j&1)-(E[i]&E[j]).bit_count();assert v>=0
  rhs.append(v)
  if not v:ava&=~(B[i]&B[j])
 for i in range(26):
  ge1=ge2=ge3=0
  for j in ids(E[i]):
   u=B[j];ge3|=ge2&u;ge2|=ge1&u;ge1|=u
  ava&=~(ge3|ge2&B[i])
 for s,(r,o)in enumerate(((6,16),(16,6))):
  P=7|mask(range(r,r+5));N=56|mask(range(r+5,r+10));h=[(E[i]&P).bit_count()for i in range(o,o+10)]
  assert h==[(E[i]&N).bit_count()for i in range(o,o+10)]
  high=mask(i for i,k in enumerate(h,o)if k==2);zero=mask(i for i,k in enumerate(h,o)if not k)
  for i in ids(high):
   assert not E[i]&high;ava&=~(H[s][2]&B[i])
  rem=zero
  while rem:
   bag=rem&-rem;front=bag
   while front:
    i=(front&-front).bit_length()-1;front^=1<<i;le=E[i]&zero&~bag;bag|=le;front|=le
   rem&=~bag
   if sum((E[i]&bag).bit_count()for i in ids(bag))!=2*(bag.bit_count()-1):return None
   for i,j in C(ids(bag),2):ava&=~(H[s][0]&B[i]&B[j])
  for t,tot in ((0,11),(2,8)):
   extra.append((s,t,None));rhs.append(tot-h.count(t))
  for i,t in enumerate(h,o):
   extra.append((s,None,i));rhs.append(3*t-2-(E[i]&zero).bit_count()+(E[i]&high).bit_count())
 return [(V[j],*T[j])for j in ids(ava)],rhs,extra

def e26(X,c,j):
 E=getE(X,(j,),());fp=c&1023;fn=c&(1023<<10)
 p=tuple(range(20,26))+tuple(ids(fp))+tuple(ids(fn))+tuple(ids((1023<<10)^fn))+tuple(ids(1023^fp))
 return tuple(ren(E[i],p) for i in p)
def canroot(X,c,j):return canon(e26(X,c,j),3)

@cache
def full32candidates(X,c0,J0,c,j):
 if not secondSignature(X,c0,c):return ()
 return tuple(tuple(w)for w in node32(X,c0,J0,c,j)if physically32(X,c0,J0,c,j,w))
def pairwords32(X,a,j,b,k,w):
 return allwordsG(X,(a,b),(j,k),(w,))
def canonPairBase(E,c,d):
 groups=tuple(tuple(i for i in range(20)if (i>=10)==s and (c>>i&1)==u and (d>>i&1)==v) for s,u,v in product(range(2),repeat=3))+tuple(tuple(range(20+i*3,23+i*3))for i in range(4))
 groups=tuple(g for g in groups if g)
 def atom(G):
  while True:
   hs=tuple(mask(g)for g in G);re=[]
   for g in G:
    if len(g)==1:re.append(g);continue
    fs={}
    for i in g:fs.setdefault(tuple((E[i]&v).bit_count()for v in hs),[]).append(i)
    re.extend(tuple(fs[t])for t in sorted(fs))
   if len(re)==len(G):break
   G=tuple(re)
  if len(G)==len(E):
   x=tuple(i[0]for i in G);return tuple(ren(E[i],x)for i in x)
  i=min((j for j in range(len(G)) if len(G[j])>1),key=lambda j:len(G[j]))
  return min(atom(G[:i]+((v,),tuple(j for j in G[i]if j!=v))+G[i+1:])for v in G[i])
 # Empty named classes carry meaning; keep all 12 original group sizes in the key.
 shape=tuple(sum((i>=10)==s and (c>>i&1)==u and(d>>i&1)==v for i in range(20))for s,u,v in product(range(2),repeat=3))
 return (shape,atom(groups))
def initialRoot(X,J0,valid):
 c0=31|(31<<10);b0=sub(budget(X),charge(J0));xx=[];count=Counter()
 for c in center(X):
  if not compatible(c,c0)or not secondSignature(X,c0,c):continue
  for q in sorted(oriented(X,c)):
   w=charge(q)
   if w is None or sub(b0,w)is None:continue
   count['cut']+=1
   sig=canroot(X,c,q)
   if sig not in valid:continue
   count['live-side']+=1;xx.append((c,q,w))
 todo=set()
 for i,j in C(range(len(xx)),2):
  a,q,w=xx[i];b,r,t=xx[j]
  if compatible(a,b)and secondSignature(X,a,b)and sub(sub(b0,w),t)is not None:todo.add((i,j))
 if not todo:return (count,[],[])
 idx=sorted(set(i for ij in todo for i in ij));good={}
 for i in idx:
  a,q,w=xx[i];ms=full32candidates(X,c0,J0,a,q)
  if ms:good[i]=ms;count['32mother']+=len(ms)
 todo=[(i,j)for i,j in sorted(todo)if i in good and j in good]
 if not todo:return count,[],[]
 idx=sorted(set(i for ij in todo for i in ij));idxmap={v:i for i,v in enumerate(idx)}
 return count,[(xx[i],good[i])for i in idx],[(idxmap[i],idxmap[j])for i,j in todo]

def removeJOrder(E,shape):
 p=list(range(20));c0=c1=0;ix=0
 for n,(s,u,v)in zip(shape,product(range(2),repeat=3)):
  mm=((1<<n)-1)<<ix
  if u:c0|=mm
  if v:c1|=mm
  ix+=n
 for x in (20,26):
  for a in P(range(x,x+3)):
   bb=next((b for b in P(range(x+3,x+6))if all(((E[i]>>j)&1)==(h!=k or h==0)for h,i in enumerate(a)for k,j in enumerate(b))),None)
   if bb is not None:break
  assert bb is not None;p.extend(a+bb)
 ed=tuple(ren(E[i],p)for i in p);X=tuple((ed[i]&((1<<20)-1))>>10 for i in range(10));j,k=(tuple(ed[v+i]&((1<<20)-1)for i in range(6))for v in(20,26));w=tuple((ed[20+i]>>26)&63 for i in range(6))
 assert getE(X,(j,k),(w,))==ed
 return X,c0,j,c1,k,w

from pathlib import Path
def exact(E,words,ps,ba,fs,receipt):
 m=len(E);nf=99-m;t,p=receipt
 if t=='empty':assert not words;return
 assert words
 if t=='single':assert type(p)is int and p!=0;p={str(abs(p)-1):1 if p>0 else -1}
 else:assert t=='cut'
 wt={int(k):v for k,v in p.items()};assert all(type(v)is int for v in wt.values())
 # Sparse pricing: scalar changes across all 67 or 73 outside vertices, never rounded.
 cost=[0]*len(words);target=0;off=0
 def add(rhs,fn):
  nonlocal off,target
  if off in wt:
   w=wt[off];target+=w*rhs
   for j,x in enumerate(words):cost[j]+=w*fn(x)
  off+=1
 for u,(i,j) in enumerate(ps):
  v=1<<i|1<<j;add(ba[u],lambda x: (x&v)==v)
 for P,N in fs:
  old=[(i,(e&P).bit_count())for i,e in enumerate(E)if not((P|N)>>i&1)]
  H=mask(i for i,h in old if h==2);Z=mask(i for i,h in old if h==0)
  for h,z in ((0,11),(2,8)):add(z-sum(t==h for _,t in old),lambda x:(x&P).bit_count()==h)
  for i,h in old:add(3*h-2-(E[i]&Z).bit_count()+(E[i]&H).bit_count(),lambda x: ((x>>i)&1)*(int((x&P).bit_count()==0)-int((x&P).bit_count()==2)))
 assert wt and min(wt)>=0 and max(wt)<off
 assert nf*min(cost)>target,(t,nf*min(cost),target)

from pathlib import Path
def data(n):return Path(sys.argv[1],n).read_text().strip()
# Four independent streams preserve a stable order without relying on process scheduling.
p26=sum([unpack(s)for s in data('cert26.b85').splitlines()],[])
p32=[unpack(s)for s in data('cert32.b85').splitlines()]
assert len(p26)==3698 and [len(v)for v in p32]==[225,208,197,256]
hist=Counter();gr=defaultdict(list)
for i,(_,_,_,e)in enumerate(out):
 n=rest(graph(e),oldJ(e));hist[n]+=1
 if n>=2:gr[canon(e,3)].append(i)
cl=sorted(gr.values());assert len(cl)==3698 and sum(map(len,cl))==18948
assert hist==Counter({1:38972,2:16536,3:1770,4:612,5:30})
print('PASS all 57920, including all 18948 nontrivial reference labels, in 3698 physically colored classes.',flush=True)
hi=Counter();good={}
for i,rr in enumerate(p26):
 E=canon(out[cl[i][0]][-1],3);t,m=rr;hi[t]+=1
 fs=[(7|mask(range(r,r+5)),56|mask(range(r+5,r+10)))for r in (6,16)]
 HH=[mask(i for i in range(26)if not ((p|n)>>i&1) and (E[i]&p).bit_count()==2)for p,n in fs]
 if t=='Hbond':assert any(E[i]&h for h in HH for i in ids(h));continue
 if t=='hold':good[i]=E;continue
 ww,ba,ex=prep(E)
 exact(E,[x for x,_,_ in ww],ps,ba[:len(ps)],fs,rr)
assert hi==Counter({'Hbond':206,'single':678,'cut':2132,'hold':682})
print('PASS 206 H-H edges, 678 exact single rows, 2132 exact multiple rows; 682 retained.',flush=True)
D0=31|(31<<10);valid=set(good.values());allstat=Counter();census=[];prtot=Counter()
tab1=[(47,8600,2162,450,212,13),(37,8142,2180,416,178,30),(42,8174,2198,394,168,29),(48,9402,2608,512,200,56)]
canroot=cache(canroot)
for stream,(left,right)in enumerate(((0,170),(170,340),(340,510),(510,682))):
 cert=iter(p32[stream]);cache32={};ct=Counter();pr=Counter();physical=0
 for i in list(good)[left:right]:
  E=out[cl[i][0]][-1];X=graph(E);jr=oldJ(E);bd=sub(budget(X),charge(jr));rootlive=False
  for c in center(X):
   if not compatible(c,D0)or not secondSignature(X,D0,c):continue
   for j in sorted(oriented(X,c)):
    u=charge(j)
    if u is None or sub(bd,u)is None:continue
    ct['D']+=1
    if canroot(X,c,j)not in valid:continue
    ct['mutual']+=1
    for w in full32candidates(X,D0,jr,c,j):
     ct['bond']+=1;rootlive=True
     ky=canonPairBase(getE(X,(jr,j),(w,)),D0,c)
     if ky in cache32:continue
     xx,a,ja,b0,jb,mat=removeJOrder(ky[1],ky[0])
     words,ed,pp,ba,fs=allwordsG(xx,(a,b0),(ja,jb),(mat,));rr=next(cert)
     exact(ed,words,pp,ba,fs,rr);cache32[ky]=True;pr[rr[0]]+=1
  physical+=rootlive
 census.append((physical,ct['D'],ct['mutual'],ct['bond'],pr['single'],pr['cut']))
 assert next(cert,None)is None and census[-1]==tab1[stream],(stream,census[-1])
 prtot.update(pr);allstat.update(ct)
 print('PASS stream',stream,census[-1],flush=True)
assert sum(z[0]for z in census)==174 and allstat==Counter({'D':34318,'mutual':9148,'bond':1772})
assert prtot==Counter({'single':758,'cut':128})
print('PASS no 020 can have two 016 decompositions. All 1772 labeled bond completions excluded; 886 signed physical representatives across four streams.')

