from core import exterior,parse,bits
from itertools import combinations
from collections import Counter
import itertools
def prep(p):
 i,I,N,rot,v,G,K,w,W,l,m,ex=p;g=G.copy();k=K.copy()
 dt=[0]*N
 for q,b in enumerate(v):
  for t,s in enumerate(b):dt[s]+=(1-2*q)*(1 if t<8 else -1)
 u,=[i for i,h in enumerate(dt) if h==2];t,=[i for i,h in enumerate(dt) if h==-2];assert g[u]>>t&1
 F=[]
 for rr,ep in ((u,-1),(t,1)):
  h=[3*int(x==rr)-(g[x]>>rr&1)+ep*dt[x] for x in range(N)]
  assert set(h)<=set((-1,0,1)) and h.count(1)==6 and h[u]==h[t]==1
  pos=sum(1<<x for x in range(N) if h[x]==1);neg=sum(1<<x for x in range(N) if h[x]==-1)
  F.append((rr,h,pos,neg))
 def put(a,b,x):
  if k[a]>>b&1:return (g[a]>>b&1)==x
  k[a]|=1<<b;k[b]|=1<<a
  if x:g[a]|=1<<b;g[b]|=1<<a
  return True
 for rr,h,pos,ng in F:
  for a,b in combinations([a for a in range(N) if pos>>a&1],2):
   if not put(a,b,int({a,b}=={u,t})):return None,('posconflict',rr)
 changed=True
 while changed:
  kk=g.copy(),k.copy()
  for rr,h,pos,ng in F:
   ne=sum((g[a]&ng).bit_count() for a in range(N) if ng>>a&1)//2
   if ne>2:return None,('negconflict',rr)
   for a in range(N):
    if h[a]!=-1:continue
    d=(g[a]&pos).bit_count();n=(g[a]&ng).bit_count()
    # max positive degree from the six core positives only, and available negative edges.
    mx=6-(k[a]&~g[a]&pos).bit_count();lo=max(d,2+n);hi=min(mx,2+n+(2-ne))
    if lo>hi:return None,('negposdegrees',rr)
    if hi==d:
     for q in range(N):
      if pos>>q&1 and not(k[a]>>q&1):put(a,q,0)
    if lo==mx:
     for q in range(N):
      if pos>>q&1 and not(k[a]>>q&1):put(a,q,1)
    if hi==2+n:
     for q in range(N):
      if ng>>q&1 and not(k[a]>>q&1):put(a,q,0)
  for a,b in combinations(range(N),2):
   c=(g[a]&g[b]).bit_count();lim=2-(g[a]>>b&1)
   if c>lim:return None,('codeg',a,b)
   if c==2 and not(k[a]>>b&1):put(a,b,0)
   if c==lim:
    for r in range(N):
     if g[a]>>r&1 and not(k[b]>>r&1):put(b,r,0)
     if g[b]>>r&1 and not(k[a]>>r&1):put(a,r,0)
  changed=(g,k)!=kk
 p1=list(p);p1[5]=g;p1[6]=k
 return p1,F
def common(p,F,cc,E):
 n=p[2];g=p[5];G=[g[i]|sum((h>>i&1)<<(n+j) for j,h in enumerate(cc)) for i in range(n)]+[h|(E[i]<<n) for i,h in enumerate(cc)];t=len(G)
 if any((G[i]&G[j]).bit_count()>2-(G[i]>>j&1) for i,j in combinations(range(t),2)):return
 Fields=[]
 for j,V in enumerate(p[7:9]):
  row=V.copy()+[-((h & (3 if not j else (1<<p[3][0]|1<<p[3][1]))).bit_count()) for h in cc];assert min(row)==-1;Fields.append((4,row))
 for rr,V,pp,nn in F:Fields.append((2,V.copy()+[-(h>>rr&1) for h in cc]))
 for shift,V in Fields:
  P=sum(1<<j for j,x in enumerate(V) if x==1);N=sum(1<<j for j,x in enumerate(V) if x==-1)
  if shift==2 and sum((G[i]&N).bit_count() for i in bits(N))//2>2:return
  if shift==4 and any(G[i]&G[j]&N for i in bits(N) for j in bits(G[i]&N)):return
  for i in range(t):
   # all edges to all positive sites of 230 known; for 123 positives only new-cap edges are guaranteed known
   if (i>=n or shift==4) and (G[i]&N).bit_count()>shift+4*V[i]+(G[i]&P).bit_count():return
 return G,Fields
def metadata(p,ex,word):
 i,I,N,rot,v,g,k,w,W,l,m,x=p;full=(1<<N)-1;nat=[sum(1<<u for u in s) for s in v]
 ng=[sum(1<<i for i,y in enumerate(h) if y<0) for h in (w,W)]
 masks=[[sum(1<<z for a,z in enumerate(vv) if y>>a&1) for y in word] for vv in v];dx=len(ex);dom={}
 for t in range(N):
  if k[t]==full:continue
  j,=[a for a in (0,1) if not nat[a]>>t&1];Z=[]
  for H in masks[j]:
   if H&k[t]!=g[t]&nat[j]:continue
   h=H|g[t]
   if any(val[t]<0 and any(g[z]&h&neg for z in bits(h&neg)) for val,neg in zip((w,W),ng)):continue
   Z.append((dx,h));dx+=1
  dom[t]=Z
 return dom
def filled(p,dom):
 n=p[2];G,K=p[5:7];un=[(i,j) for i in range(n) for j in range(i) if not K[i]>>j&1];src=[(t,tuple(set(h for _,h in d))) for t,d in dom.items()];src.sort(key=lambda z:len(z[1]))
 # No missing pair is unrepresented: each unknown spans the two private shores.
 def rec(it,g,k):
  if it==len(src):
   assert all(x==(1<<n)-1 for x in k)
   if not any((g[i]&g[j]).bit_count()>2-(g[i]>>j&1) for i,j in combinations(range(n),2)):yield g
   return
  t,ds=src[it]
  for h in ds:
   if h&k[t]!=g[t]:continue
   gg=g.copy();kk=k.copy()
   for j in bits(((1<<n)-1)^k[t]):
    if h>>j&1:gg[j]|=1<<t
    kk[j]|=1<<t
   kk[t]=(1<<n)-1;gg[t]=h
   yield from rec(it+1,gg,kk)
 yield from rec(0,G,K)
def select(r,other,g,z,D):
 n=len(g);count=[(7 if a==r else 2-(g[r]>>a&1)-(g[r]&g[a]).bit_count())-(z>>a&1) for a in range(n)]
 if min(count)<0:return []
 def rec(du,options,chosen):
  if any(q<0 for q in du):return
  options=[h for h in options if all(du[a]>0 for a in bits(h))]
  if not du[r]:
   if not any(du):yield tuple(sorted(chosen))
   return
  if len(options)<du[r]:return
  def cfor(i):return [h for h in options if h>>i&1]
  tight=None
  for i,nb in enumerate(du):
   if nb and i!=r:
    ds=cfor(i)
    if len(ds)<nb:return
    score=(len(ds)-nb,len(ds))
    if tight is None or score<tight[0]:tight=(score,i,ds)
  if tight:_,i,ds=tight
  else:i=r;ds=options
  rest=[h for h in options if not h>>i&1]
  for pick in combinations(ds,du[i]):
   if any((a&b).bit_count()>2 for a,b in combinations(pick,2)):continue
   d=du.copy()
   for h in pick:
    for j in bits(h):d[j]-=1
   if min(d)<0:continue
   yield from rec(d,[h for h in rest if all((h&q).bit_count()<=2 for q in pick)],chosen+list(pick))
 return list(rec(count,[h for h in D if h>>r&1 and not h>>other&1 and (h&z).bit_count()<=2],[]))
def pm(nodes,ok):
 if not nodes:yield ();return
 a=nodes[0]
 for j in range(1,len(nodes)):
  b=nodes[j]
  if ok(a,b):
   for t in pm(nodes[1:j]+nodes[j+1:],ok):yield ((a,b),)+t
def bip(A,B,ok):
 if len(A)!=len(B):return
 if not A:yield ();return
 a=A[0]
 for j,b in enumerate(B):
  if ok(a,b):
   for t in bip(A[1:],B[:j]+B[j+1:],ok):yield ((a,b),)+t
def process(line,word,onstart,onboard):
 p,F=prep(parse(line));ex=exterior(p,word);dom=metadata(p,ex,word);n=p[2];r,v=[z[0] for z in F];C=Counter();onstart(ex,r,v)
 for ig,g in enumerate(filled(p,dom)):
  ib=0;C['filled']+=1;seed=list(p);seed[5]=g
  coreF=common(seed,F,[],[])
  if coreF is None:continue
  C['core']+=1;masks=[]
  for h,*_ in ex:
   if not(h>>r&1 or h>>v&1):continue
   if any((h&g[k]).bit_count()>2-(h>>k&1) for k in range(n)):continue
   if any((g[k]&g[l]).bit_count()+1>2-(g[k]>>l&1) for k,l in combinations(bits(h),2)):continue
   charge=[-int(bool(h&3)),-int(bool(h&(1<<p[3][0]|1<<p[3][1]))),-(h>>r&1),-(h>>v&1)]
   d=None
   for (shift,val),valx in zip(coreF[1],charge):
    P=sum(1<<t for t,tt in enumerate(val) if tt==1);N=sum(1<<t for t,tt in enumerate(val) if tt==-1);cn=h&N
    if cn.bit_count()>shift+4*valx+(h&P).bit_count():d=0;break
    if valx<0 and shift==4 and any(g[k]&cn for k in bits(cn)):d=0;break
   if d==0:continue
   masks.append(h)
  for z in masks:
   if not(z>>r&z>>v&1):continue
   C['cap']+=1
   for rr,rv in [(r,v),(v,r)]:assert all(h.bit_count()>=3 for h in masks if h>>rr&1 and not h>>rv&1)
   left=select(r,v,g,z,masks);right=select(v,r,g,z,masks);C['left']+=len(left);C['right']+=len(right)
   if not(left and right):continue
   C['bothcap']+=1;C['cart']+=len(left)*len(right)
   for xx in left:
    for yy in right:
     Hs=[z]+list(xx)+list(yy);k=len(Hs);assert k==13
     if any((a&b).bit_count()>2 for a,b in itertools.product(xx,yy)):continue
     G=[g[j]|sum((h>>j&1)<<(n+l) for l,h in enumerate(Hs)) for j in range(n)]+Hs
     t=n+k
     if any((G[s]&G[b]).bit_count()>2-(G[s]>>b&1) for s,b in combinations(range(t),2)):continue
     C['bnd']+=1
     il=tuple(range(n+1,n+7));ir=tuple(range(n+7,n+13));L=g[r]&~(1<<v);Rr=g[v]&~(1<<r)
     def needs(J,Q):
      return tuple(j for j in J if not G[j]&Q)
     def ok(a,b):return (G[a]&G[b]).bit_count()<=1
     L1,R1=needs(il,L),needs(ir,Rr);L2,R2=needs(il,Rr),needs(ir,L)
     for le in pm(L1,ok):
      for re in pm(R1,ok):
       for ce in bip(L2,R2,ok):
        C['match']+=1;E=[0]*k
        for a,b in le+re+ce:E[a-n]|=1<<(b-n);E[b-n]|=1<<(a-n)
        Z=common(seed,F,Hs,E)
        if Z is None:continue
        G2,Fs=Z;C['local']+=1
        assert all(len(Fs[k][1])==39 for k in (2,3))
        if any(sum(f[q] for q in bits(G2[t]))!=-ss-4*f[t] for ss,f in Fs[2:] for t in range(39)):continue
        C['signed']+=1
        onboard(G2,Fs,p,F,ig,ib);ib+=1
 return C
