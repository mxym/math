#!/usr/bin/env python3
"""Conway 99: exact signed-core ledger and adjacency constraints at two eligible Fanos.
Zhang, Yongxian. Python 3.10+ standard library. Optional arguments: start stop (0..43).
A surviving ledger is printed as OPEN and raises, never silently rejected.
"""
from itertools import *
from collections import Counter,defaultdict
from math import comb
def physical(mask):
 # Physical corner x=2*i+j in sign i of Fano1 and sign j of Fano2.
 # Fano1 P ordered ++,+-, N ordered -+,--; Fano2 P ordered ++,-+, N ordered +-,--.
 f=[([0,1]+list(range(4,9)),[2,3]+list(range(9,14))),
    ([0,2]+list(range(14,19)),[1,3]+list(range(19,24)))]
 # Fano complement: dot(v,l)=1. Choose p1=1,p2=2, lines n1=2, n2=1 => off diagonal edges.
 def dot(x,y):return (x&y).bit_count()%2
 A=[set()for _ in range(24)]
 def edge(u,v):A[u].add(v);A[v].add(u)
 for P,N in f:
  for i,p in enumerate([1,2,3,4,5,6,7]):
   for j,q in enumerate([2,1,3,4,5,6,7]):
    if dot(p,q):edge(P[i],N[j])
 for i,j in product(range(2),repeat=2):
  P=f[0][i];N=f[1][j]
  a=[u for u in P[2:]if not A[u].intersection(N)]
  b=[u for u in N[2:]if not A[u].intersection(P)]
  assert len(a)==len(b)==2
  if mask>>(2*i+j)&1:b=b[::-1]
  for p,q in zip(a,b):edge(p,q)
 return f,A
def get(mask):
 f,A=physical(mask);V=range(24);pairs=list(combinations(V,2))
 cap={p:2-int(p[1]in A[p[0]])-len(A[p[0]]&A[p[1]])for p in pairs}
 if min(cap.values())<0:return
 cand=[]
 for i in range(2):
  for p in f[i][0][2:]:
   for q in f[i][1][2:]:cand.append((i,{p,q}))
 for ch in product(*(f[i][j]for i,j in product(range(2),repeat=2))):
  m=set(ch)
  if all(len(m&set(f[i][j]))==1 for i,j in product(range(2),repeat=2)):cand.append((2,m))
 cad=lambda m:all(cap[tuple(sorted(p))]>0 for p in combinations(m,2))and all(len(A[u]&m)<=2-int(u in m)for u in V)
 cand=sorted({(i,tuple(sorted(m)))for i,m in cand if cad(m)})
 return cand


assert [i for i in range(16) if get(i) is not None]==[15]
f,A=physical(15);cs=get(15);RF={tuple(m)for cl,m in cs if cl==2};g=[z[2:]for h in f for z in h]
def cap(u,v):return 2-int(v in A[u])-len(A[u]&A[v])
locals=[]
for x in range(4):
 p=g[1-x//2];q=g[3-x%2];pa=[v for v in p if v in A[x]];pn=[v for v in p if v not in A[x]];qa=[v for v in q if v in A[x]];qn=[v for v in q if v not in A[x]]
 PN=[v for v in pn for _ in range(cap(x,v))];QN=[v for v in qn for _ in range(cap(x,v))];sol=[]
 for t,u in product(sorted(set(permutations(PN))),sorted(set(permutations(QN)))):
  W=[tuple(sorted([x,k,s]))for k,s in [*zip(qa,t),*zip(pa,u)]]
  if all(e in RF and cap(e[1],e[2])for e in W):sol.append(W)
 assert len(sol)==4 and len({tuple(sorted(w))for w in sol})==4;locals.append(sol);print('corner',x,len(sol),flush=True)
E=[];tot=[]
for i in (0,1):
 for j in (2,3):
  for u,v in product(g[i],g[j]):E.append((u,v));tot.append(cap(u,v))
R=[m for m in sorted(RF)if min(m)>=4];assert len(R)==298
Eid={e:k for k,e in enumerate(E)};V=[[Eid[e]for e in product((a,b),(c,d))]for a,b,c,d in R];by=[[i for i,col in enumerate(V)if k in col]for k in range(len(E))]
sub=[]
for arr in locals:
 sub.append([[Eid[tuple(sorted(m[1:]))]for m in row]for row in arr])
def marg(inds):
 target=tot.copy()
 for i,k in enumerate(inds):
  for e in sub[i][k]:target[e]-=1
 assert sum(target)==76 and min(target)>=0
 return target

import time,sys
Q=[(u,v)for a,b in [(0,1),(2,3)]for u,v in product(g[a],g[b])];X=E+Q;ix={p:i for i,p in enumerate(X)}
vfull=[[ix[p]for p in combinations(m,2)]for m in R];sf=[set(m)for m in R]
bs=[sum(1<<i for i,c in enumerate(vfull)if k in c)for k in range(150)]
dis=[sum(1<<t for t,b in enumerate(sf)if len(s&b)>=3)for s in sf]
cost=[sum(v in A[u]for u,v in [(m[0],m[1]),(m[2],m[3])])for m in R]
def go(inds,lim,maxn):
 tar=marg(inds)+[cap(*p)for p in Q];active=(1<<len(R))-1;ks={i for i,v in enumerate(tar[:100])if v};nodes=0;res=Counter();example=None;stop=False
 for i,c in enumerate(tar):
  if c==0:active&=~bs[i]
 def nexts(mask):
  while mask:
   b=mask&-mask;yield b.bit_length()-1;mask^=b
 def rec(A0,S,cum):
  nonlocal nodes,example,stop
  nodes+=1
  if nodes>=maxn:stop=True;return
  if len(S)==19:
   if True:  # no triangle threshold is assumed
    res[cum]+=1
    visit(inds,tuple(sorted(S)))
    if example is None:example=S.copy()
   if sum(res.values())>=lim:stop=True
   return
  k=0;best=10000;opts=0
  for i in ks:
   us=bs[i]&A0;c=us.bit_count()
   if c<tar[i]:return
   num=c if tar[i]==1 else c*(c-1)//2
   if num<best:k=i;best=num;opts=us
   if best==1:break
  n=tar[k]
  for rr in combinations(nexts(opts),n):
   if n==2 and dis[rr[0]]&(1<<rr[1]):continue
   new=A0;Z=[];bad=False
   for z in rr:
    new&=~dis[z]
    for e in vfull[z]:
     tar[e]-=1;Z.append(e)
     if tar[e]==0:
      if e<100:ks.remove(e)
      new&=~bs[e]
     if tar[e]<0:bad=True
   if not bad:rec(new,S+list(rr),cum+sum(cost[z]for z in rr))
   for e in reversed(Z):
    if tar[e]==0 and e<100:ks.add(e)
    tar[e]+=1
   if stop:return
 rec(active,[],0)
 return res,example,nodes,stop

def outside(ids,S):
 Wblocks=[]
 for u0,v0 in [(0,1),(2,3)]:
  W=[]
  for p,q in product(g[u0],g[v0]):
   d=cap(p,q)-sum(p in R[i]and q in R[i] for i in S)
   assert d>=0;W+=[(p,q)]*d
  assert len(W)==15;Wblocks+=W
 rs=[(0,3),(1,2)]+[m for x,t in enumerate(ids)for m in locals[x][t]]+[R[i]for i in S];assert len(rs)==45
 return Wblocks+rs
def loc99(ids,S,debug=False,depth=32,init=None):
 M=outside(ids,S);n=99;vl=[1<<i for i in range(n)];full=(1<<n)-1
 L=[sum(vl[y]for y in a)for a in A]+[sum(vl[y]for y in row)for row in M]
 for i,row in enumerate(M,24):
  for u in row:L[u]|=vl[i]
 cm=(1<<24)-1;ext=full^cm
 um=[((1<<15)-1)<<i for i in (24,39)]+[((1<<45)-1)<<54]
 U=L[:24]+[L[i]|(ext^vl[i])for i in range(24,99)]
 for i in range(24,54):U[i]&=~um[int(i>=39)]
 if init is not None:
  L,U=init[0][:],init[1][:]
 old=[(i,j)for i in range(24)for j in range(24,99)];oth=list(combinations(range(24,99),2))
 def refuse(*why):return False,why
 def bits(q):
  while q:
   w=q&-q;yield w.bit_length()-1;q^=w
 def pin(i,j):L[i]|=vl[j];L[j]|=vl[i]
 def kill(i,j):U[i]&=~vl[j];U[j]&=~vl[i]
 for h in range(depth):
  bef=sum(x.bit_count()for x in L)-sum(x.bit_count()for x in U)
  for i in range(24,99):
   stops=[(full,14)]
   if i<54:stops.extend([(um[int(i<39)],3),(um[2],9)])
   else:stops.extend([(um[0],3),(um[1],3),(um[2],14-6-len(M[i-24]))])
   for B,t in stops:
    lo=L[i]&B;hi=U[i]&B;a=lo.bit_count();b=hi.bit_count()
    if a>t or b<t or lo&~hi:return refuse('degree',h,i,a,b,t)
    if a==t:
     for v in bits(hi&~lo):kill(i,v)
    elif b==t:
     for v in bits(hi&~lo):pin(i,v)
  for i,j in (*old,*oth):
   e=vl[j];cf=L[i]&L[j];ch=U[i]&U[j];a=cf.bit_count()+bool(L[i]&e);b=ch.bit_count()+bool(U[i]&e)
   if a>2 or b<2 or (L[i]&e and not U[i]&e):return refuse('pair',h,i,j,a,b)
   if a==2:
    if not L[i]&e:kill(i,j)
    for v in bits((L[i]&U[j])&~cf):kill(j,v)
    for v in bits((L[j]&U[i])&~cf):kill(i,v)
   elif b==2:
    if U[i]&e:pin(i,j)
    for v in bits(ch&~cf):
     pin(i,v);pin(j,v)
  aft=sum(x.bit_count()for x in L)-sum(x.bit_count()for x in U)
  if aft==bef:break
 return True,(L,U)

from functools import lru_cache
@lru_cache(None)
def CM(m):return sum(1<<x for x in m)
CM24=[CM(a) if isinstance(a,tuple)else CM(tuple(a)) for a in A]
def initial_U(M):
 core=[CM(m)for m in M];n=len(M)
 U=[(1<<n)-1^(1<<j)for j in range(n)];bb=(1<<15)-1
 for j in range(30):U[j]&=~(bb<<(15*(j//15)))
 for j in range(n):
  for k in range(j):
   if (core[j]&core[k]).bit_count()>=2:U[j]&=~(1<<k);U[k]&=~(1<<j)
 return U
def rowcheck(ids,S,doProp=True,statsOnly=True,nmax=1,init=None,domain=False):
 M=outside(ids,S);K=24;n=75;types=[sum(1<<x for x in m)|(1<<(24+(0 if i<15 else 1 if i<30 else 2)))for i,m in enumerate(M)]
 if doProp:
  ok,z=loc99(ids,S,init=init)
  if not ok:return (None,z,None)if domain else ('prop',z)
  lo,hi=z;L=[v>>24 for v in lo[24:]];U=[v>>24 for v in hi[24:]]
 else:
  L=[0]*75;U=initial_U(tuple(M))
 core=[v&((1<<24)-1)for v in types];gates=[sum(1<<i for i,mask in enumerate(types)if mask>>k&1)for k in range(27)]
 def bs(x):
  while x:
   b=x&-x;yield b.bit_length()-1;x^=b
 clash=[1<<i for i in range(75)]
 for j,sj in enumerate(core):
  for k,sk in enumerate(core[:j]):
   if (sj&sk).bit_count()+(L[j]&L[k]).bit_count()+((L[j]>>k)&1)>=2:
    clash[j]|=1<<k;clash[k]|=1<<j
 tb=[tuple(bs(t))for t in types]
 def row(i):
  m=set(M[i]);tar=[2-int(x in m)-len(A[x]&m)for x in range(24)]
  tar+=([0,3,9]if i<15 else [3,0,9]) if i<30 else [3,3,8-len(m)]
  fixed=L[i];open_=U[i]&~fixed
  for k in range(27):
   tar[k]-=(fixed&gates[k]).bit_count()
   if tar[k]<0:return [],0
   if tar[k]==0:open_&=~gates[k]
  for j in bs(fixed):open_&=~clash[j]
  out=[];nodes=0
  def rec(av,w):
   nonlocal nodes;nodes+=1
   k=-1;cost=1<<40;opts=0
   for h,t in enumerate(tar):
    if not t:continue
    zz=av&gates[h];n=zz.bit_count()
    if n<t:return
    val=comb(n,t)
    if val<cost:k=h;opts=zz;cost=val
   if k<0:out.append(w|fixed);return
   t=tar[k]
   for ss in combinations(bs(opts),t):
    nx=av;mask=0;e=True;changes=[]
    for z in ss:
     if not(nx>>z&1):e=False;break
     nx&=~clash[z];mask|=1<<z
     for g in tb[z]:
      tar[g]-=1;changes.append(g)
      if tar[g]<0:e=False
      if tar[g]==0:nx&=~gates[g]
    if e:rec(nx,w|mask)
    for g in changes:tar[g]+=1
    if len(out)>=nmax:return
  rec(open_,0);return out,nodes
 if domain:return row,lo,hi
 result=Counter();xs=[]
 for i in [*range(56,75),*range(32,56),30,31,*range(30)]:
  out,nodes=row(i);result[len(out)]+=1
  if not out:return 'empty-row',(i,nodes,result)
  xs.append((i,len(out),nodes))
 return 'all-rows',(result,xs)
def autom(A):
 n=len(A);V=set(range(n));degrees=[len(a)for a in A];counts=lambda v:tuple(sorted(degrees[w]for w in A[v]))
 inv=[(degrees[v],counts(v))for v in V];S=[{j for j in V if inv[i]==inv[j]}for i in V]
 def rec(m,free):
  if len(m)==n:yield [m[i]for i in range(n)];return
  tx=None;ty=None
  for v in V-m.keys():
   opts=[j for j in S[v]&free if all((a in A[v])==(b in A[j])for a,b in m.items())]
   if not opts:return
   if tx is None or len(opts)<len(ty):tx=v;ty=opts
  for y in ty:yield from rec(dict(m)|{tx:y},free-{y})
 return list(rec({},V))


gp=autom(A);assert len(gp)==8
def sig(ids):return tuple(sorted(e for k,t in enumerate(ids)for e in locals[k][t]))
allids=list(product(range(4),repeat=4));D={sig(ids):ids for ids in allids};found=set();represent=[]
for ids in allids:
 if ids in found:continue
 m=sig(ids);o={D[tuple(sorted(tuple(sorted(p[i]for i in e))for e in m))] for p in gp};found|=o;represent.append((ids,len(o)))

def tight(ids,S,init=None,mx=80,verbose=False,allowbranch=0):
 full=(1<<75)-1;touched=0
 for turns in range(100):
  row,L,U=rowcheck(ids,S,True,nmax=mx,init=init,domain=True)
  if row is None:return 'P',turns,L
  changed=0;sizes=[];domains=[]
  for i in [*range(56,75),*range(32,56),30,31,*range(30)]:
   opts,n=row(i);touched+=n
   if not opts:return 'E',turns,i
   if len(opts)>=mx:continue
   l=full;u=0
   for o in opts:l&=o;u|=o
   v=i+24;p=1<<v
   if l&~(U[v]>>24)or (L[v]>>24)&~u:return 'C',turns,i
   new=l&~(L[v]>>24);cut=(U[v]>>24)&~u
   if new or cut:
    changed+=new.bit_count()+cut.bit_count()
    L[v]|=new<<24;U[v]&=~(cut<<24)
    while new:
     b=new&-new;L[23+b.bit_length()]|=p;new^=b
    while cut:
     b=cut&-cut;U[23+b.bit_length()]&=~p;cut^=b
   if len(opts)>1:sizes.append((len(opts),i));domains.append((len(opts),i,opts))
  if verbose:print('round',turns,changed,min(sizes,default=None),sum((u^l).bit_count()for l,u in zip(L,U))//2,flush=True)
  if changed:init=(L,U);continue
  if not any(l^u for l,u in zip(L,U)):
   assert all(l.bit_count()==14 for l in L)and all((L[i]&L[j]).bit_count()+((L[i]>>j)&1)==2 for i,j in combinations(range(99),2))
   return 'GRAPH',turns,L
  if allowbranch:
   n,i,opts=min(domains,key=lambda t:t[:2],default=(0,None,[]))
   if not n:return 'OPEN',turns,touched
   v=i+24;p=1<<v
   for o in opts:
    h,j=L[:],U[:];new=o&~(h[v]>>24);cut=(j[v]>>24)&~o;h[v]|=new<<24;j[v]&=~(cut<<24)
    while new:
     b=new&-new;h[23+b.bit_length()]|=p;new^=b
    while cut:
     b=cut&-cut;j[23+b.bit_length()]&=~p;cut^=b
    res=tight(ids,S,(h,j),mx,False,allowbranch-1)
    if res[0]in ('OPEN','GRAPH'):return res
   return 'B',turns,(i,n)
  return 'OPEN',turns,touched
 raise AssertionError('round limit')

assert len(represent)==43 and sum(m for _,m in represent)==256 and len(D)==256
assert all(len(s)==24 for s in gp)
ia,ib=map(int,sys.argv[1:3]) if len(sys.argv)>1 else (0,43);cc=Counter();t0=time.time()
def visit(ids,S):
 global cnt
 cnt+=1
 xx=rowcheck(ids,S,False)
 if xx[0]=='empty-row':c['raw']+=1;return
 yy=tight(ids,S,mx=32,allowbranch=0)
 c[yy[0],yy[1]]+=1
 if yy[0]=='OPEN':
  zz=tight(ids,S,mx=256,allowbranch=2);c['second',zz[0]]+=1
  if zz[0]not in ('OPEN','GRAPH'):return
  left.append(S)
  print('HOLD',ids,S,zz[:2],flush=True)
 if yy[0]=='GRAPH':
  print('GRAPH',ids,S,yy[2],flush=True);raise RuntimeError()
for it,(ids,m)in enumerate(represent):
 if not ia<=it<ib:continue
 c=Counter();left=[];cnt=0;r,s,n,st=go(ids,10**18,10**10);assert not st and cnt==sum(r.values())
 cc.update(c)
 print('CASE',it,ids,'mult',m,'tally',cnt,'remain',len(left),'stats',dict(c),round(time.time()-t0,1),flush=True)
 if left:raise AssertionError((it,'open or actual graph:',left))
print('PASS',ia,ib,dict(cc),round(time.time()-t0,1),flush=True)

