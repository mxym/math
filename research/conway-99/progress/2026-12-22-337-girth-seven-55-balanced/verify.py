from itertools import combinations,combinations_with_replacement as cwr,product
from collections import Counter
from math import comb
import sys,time
def gen(n,e,h):
 Z=2*e-2*h-int(h==0); d0=4 if h else 3; lown=n-2*e+h
 smax=n if h else (n*n-7*n-24*e-2*(5*e-n)-lown*max(0,n-15))//(2*e)
 arms=[(p,b) for p in (0,1) for b in range(2+p)]
 for vec in cwr(arms,d0):
  a=sum(q for q,k in vec); b=sum(k for q,k in vec)
  if (h and a+b<2) or a+b>Z:continue
  V=1+3*d0+2*a+b;s=n-V
  if s<0 or s>smax:continue
  edges=[(0,i) for i in range(1,d0+1)];armsB=[];leaves=[];q=1+d0;start=1+2*d0+a
  for i,(extra,k) in enumerate(vec):
   br=[]
   for j in range(1+extra):
    edges.append((i+1,q));hi=(j<k)
    for tt in range(1+int(hi)):
     edges.append((q,start));br.append(start);leaves.append(start);start+=1
    q+=1
   armsB.append(br)
  assert start==V
  out=list(range(V,n));L=leaves+out;highleft=Z-a-b;nb=len(L); rr=list(range(n))
  if e+s+1>nb*(nb-1)//2:continue
  for otherhats in combinations(L,max(0,h-1)):
   excl=set(otherhats)
   for otherhigh in combinations([x for x in L if x not in excl],highleft):
    H=set(otherhats)|({0} if h else set())
    deg=[2]*n
    deg[0]=d0
    for q,d in enumerate(vec,1):deg[q]=2+d[0]
    q=1+d0
    for a0,k in vec:
     for j in range(1+a0):deg[q]=2+int(j<k);q+=1
    for v in otherhats:deg[v]=4
    for v in otherhigh:deg[v]=3
    rem={v:deg[v]-(v<V) for v in L}
    N=[0]*n
    for i,j in edges:N[i]|=1<<j;N[j]|=1<<i
    def ball(v):
     B=N[v]|(1<<v);u=N[v]
     while u:i=(u&-u).bit_length()-1;B|=N[i];u&=u-1
     return B
    def far(i,j):
     A=ball(i);B=ball(j)
     if A&B:return False
     bb=B
     while bb:
      p=(bb&-bb).bit_length()-1
      if N[p]&A:return False
      bb&=bb-1
     return True
    def rec():
     active=[v for v in L if rem[v]]
     if not active:
      yield tuple(N);return
     sel=None;cost=1000000
     for i in active:
      tar=[j for j in active if i!=j and far(i,j) and not (i in H and j in H)]
      k=rem[i]
      if len(tar)<k:return
      w=comb(len(tar),k)
      if w<cost:sel=(i,k,tar);cost=w
     i,k,tar=sel
     rem[i]=0
     for T in combinations(tar,k):
      ne=[]
      for j in T:
       if not far(i,j) or any((N[hh]>>j)&1 for hh in H if i in H and hh!=i):break
       if j in H and any((N[hh]>>i)&1 for hh in H if hh!=j):break
       N[i]|=1<<j; N[j]|=1<<i; rem[j]-=1;ne.append(j)
      if len(ne)==k:yield from rec()
      for j in ne:N[i]^=1<<j;N[j]^=1<<i;rem[j]+=1
     rem[i]=k
    yield from rec()
def cv(N):return tuple(v.bit_count() for v in N)
def color(N,x,y):
 n=len(N);D=cv(N);hats=sum(1<<i for i,d in enumerate(D) if d==4);B=[i for i,d in enumerate(D) if d==3];cm=(1<<n)-1
 for I in combinations(B,x-hats.bit_count()):
  P=sum(1<<i for i in I)|hats;Q=hats|((sum(1<<i for i in B))&~P)
  if Q.bit_count()!=y:continue
  if x==y and P>Q: continue
  if any((N[i]&r).bit_count()>2-((r>>i)&1) for i in range(n) for r in (P,Q)):continue
  if any((N[i]&N[j]).bit_count()+((P>>i)&(P>>j)&1)+((Q>>i)&(Q>>j)&1)>2-((N[i]>>j)&1) for i,j in combinations(range(n),2)):continue
  U=cm&~(P|Q)
  if sum((v&U).bit_count()==2 for i,v in enumerate(N) if U>>i&1)>3:continue
  if any(((P|Q)&N[hat])==0 and any(not any((N[k]&r&~hats) for k in range(n) if (N[hat]>>k)&1) for r in (P,Q)) for hat in range(n) if hats>>hat&1):continue
  yield P,Q
def deal(n,e,h,x):
 y=2*e-x;cnt=Counter(); start=time.monotonic();exs=[]
 for N in gen(n,e,h):
  cnt['raw']+=1
  ok=list(color(N,x,y));cnt['colored']+=len(ok)
  if ok and len(exs)<3:exs.append((N,ok[0]))
 print('BFS',n,e,h,x,dict(cnt),'time_s',round(time.monotonic()-start,2),'ex',exs[:1],flush=True)
def canon(N,P,Q):
 n=len(N)
 def rec(cells):
  stable=cells
  while True:
   parts=[]
   for group in stable:
    by=defaultdict(list)
    for i in group:by[tuple((N[i]&m).bit_count() for m in masks)].append(i)
    parts.extend(tuple(by[k]) for k in sorted(by))
   if len(parts)==len(stable):break
   stable=parts;masks[:]=[sum(1<<i for i in row) for row in stable]
  base=stable; nm=tuple(masks)
  lst=[(len(row),i) for i,row in enumerate(base) if len(row)>1]
  if not lst:
   st=[a[0] for a in base]
   return tuple(sum(1<<j for j,v in enumerate(st) if N[i]>>v&1) for i in st),sum(1<<j for j,v in enumerate(st) if P>>v&1),sum(1<<j for j,v in enumerate(st) if Q>>v&1)
  _,pos=min(lst);cell=base[pos];cs=[]
  for v in cell:
   ns=base[:pos]+[(v,),tuple(i for i in cell if i!=v)]+base[pos+1:];masks[:]=[sum(1<<j for j in a) for a in ns];cs.append(rec(ns))
  return min(cs)
 from collections import defaultdict
 cells=[tuple(i for i in range(n) if (((P>>i)&1)+2*((Q>>i)&1))==c) for c in range(4)];cells=[a for a in cells if a]
 masks=[sum(1<<j for j in row) for row in cells]
 return rec(cells)
def cat(n,e,h,x):
 y=2*e-x;keys=set();old={}
 for N in gen(n,e,h):
  if N not in old:old[N]=canon(N,0,0)[0]
 sub=sorted(set(old.values()))
 for N in sub:
  for P,Q in color(N,x,y):
   a=canon(N,P,Q)
   if x==y:a=min(a,canon(N,Q,P))
   keys.add(a)
 print('catalog',n,e,h,x,'raw graphs',len(old),'graphs',len(sub),'colored',len(keys),flush=True)
 return sorted(keys)
def sig(N,P,Q):
 n=len(N);G=[i for i in range(n) if ((P|Q)>>i)&1];H=[i for i in G if ((P&Q)>>i)&1];F=[i for i in range(n) if not ((P|Q)>>i)&1]
 z=lambda W:[2-((W>>i)&1)-(N[i]&W).bit_count() for i in range(n)]
 e=lambda W:sum((v&W).bit_count() for i,v in enumerate(N) if W>>i&1)//2
 Hm=P&Q;Fm=((1<<n)-1)&~(P|Q)
 ha=sum((N[i]&(P|Q)).bit_count() for i in H);iso=sum(not (N[i]&(P|Q)) for i in H);fint=sum((N[i]&Fm).bit_count()==2 for i in F)
 hlow=sum((N[i]&Hm)!=0 and (N[i]&(P^Q))!=0 for i in F);tlow=sum((N[i]&P)!=0 and (N[i]&Q)!=0 and not (N[i]&Hm) for i in F)
 return e(P),e(Q),z(P).count(2),z(Q).count(2),e(Fm),ha,iso,fint,hlow+tlow
def sigs(n,e,h,x):
 ks=cat(n,e,h,x);from collections import defaultdict
 dd=defaultdict(list)
 for i,(N,P,Q) in enumerate(ks):
  dd[sig(N,P,Q)].append((i,0))
  if x==2*e-x:dd[sig(N,Q,P)].append((i,1))
 return ks,dd
def joint(n,e,h,x):
 ks,A=sigs(n,e,h,x);kk,B=sigs(35-n,10-e,2-h,10-x);P=[];stat=Counter()
 for a,av in A.items():
  for b,bv in B.items():
   t=[u+v for u,v in zip(a,b)]
   ep,eq,kp,kq,s,ha,u,intf,isl=t
   if (ep,eq)!=(3,3) or max(kp,kq)>6:continue
   if not 1<=s<=7 or intf>(2 if s==7 else 3):continue
   nz=s-5+ha
   if nz<0:continue
   # Exact cross slot bound: F uses 60−4c+a+s_iso+t_iso, hats use u
   c=17-s
   if 60-4*c+ha+isl+u>20+c-ha:continue
   stat['pair-types']+=1;stat['labeled-sign-pairs']+=len(av)*len(bv);P.extend((i,j) for i in av for j in bv if i[1]==0)
 print('JOINT',n,e,h,x,'surviving',dict(stat),'components',len(set(i[0] for i,j in P)),len(set(j[0] for i,j in P)),flush=True)
 return ks,kk,P


def gram_pairs(kleft,kright,f,g):
 A=[]
 N0,p,q=kleft;N1,pp,qq=kright
 if f:p,q=q,p
 if g:pp,qq=qq,pp
 n=len(N0);N=list(N0)+[r<<n for r in N1];p|=pp<<n;q|=qq<<n
 assert len(N)==35
 for i in range(35):N[i]|=((p>>i)&1)<<35|((q>>i)&1)<<36
 N.extend((p,q))
 return [[27*(i==j)-9*((N[i]>>j)&1)+1 for j in range(37)] for i in range(37)]
def stable_psd(M):
 from math import gcd
 a=[row[:] for row in M]
 while a:
  if any(a[i][i]<0 or (a[i][i]==0 and any(a[i])) for i in range(len(a))):return False
  p=a[0][0]
  if p==0:a=[r[1:] for r in a[1:]];continue
  a=[[p*a[i][j]-a[0][j]*a[i][0] for j in range(1,len(a))] for i in range(1,len(a))]
  d=gcd(*(v for r in a for v in r)) if a else 0
  if d>1:a=[[v//d for v in row] for row in a]
 return True
def principal(G,I):return [[G[i][j] for j in I] for i in I]
def det(M):
 A=[v[:] for v in M];n=len(A);d=1;sg=1
 for k in range(n-1):
  i=next((i for i in range(k,n) if A[i][k]),None)
  if i is None:return 0
  if k!=i:A[k],A[i]=A[i],A[k];sg=-sg
  v=A[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):
    t=v*A[i][j]-A[i][k]*A[k][j];z,rem=divmod(t,d);assert not rem;A[i][j]=z
  d=v
 return sg*A[-1][-1]
def main():
 import sys,time,json,hashlib
 st=time.monotonic();ks,kk,p=joint(17,5,0,4)
 assert (len(ks),len(kk),len(p))==(41,73,23)
 W=[]; given=json.load(open(sys.argv[sys.argv.index('--literal')+1],encoding='utf8')) if '--literal' in sys.argv else None
 if given is not None:assert len(given)==23
 for idx,((i,f),(j,g)) in enumerate(sorted(p)):
  G=gram_pairs(ks[i],kk[j],f,g)
  if given is not None:
   ii,ff,jj,gg,I,aa=given[idx];assert (ii,ff,jj,gg)==(i,f,j,g) and I==sorted(set(I)) and I[0]>=0 and I[-1]<37
   a=det(principal(G,I));assert a==int(aa)<0
  else:
   I=list(range(37));assert not stable_psd(G),(idx,i,f,j,g)
   for k in reversed(range(37)):
    T=[z for z in I if z!=k]
    if not stable_psd(principal(G,T)):I=T
   a=det(principal(G,I));assert a<0
  W.append([i,f,j,g,I,str(a)])
 sha=hashlib.sha256(json.dumps(W,separators=(',',':')).encode()).hexdigest()
 assert sha=='6e344a67445389534acd93d81bed4d021619f1bc7a1703be6a29f8e918d3c743'
 print('negative principal certificates',len(W),'sizes',sorted(Counter(len(x[4]) for x in W).items()),'SHA256',sha,'seconds',round(time.monotonic()-st,2),flush=True)
 if '--emit' in sys.argv:print('WITNESS',json.dumps(W,separators=(',',':')),flush=True)
if __name__=='__main__':main()
