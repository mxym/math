#!/usr/bin/env python3
"""Complete finite pivot-link relaxation on all 371 physical tight-board representatives."""
from collections import Counter
from itertools import combinations,product
import sys,json,hashlib

def pop(s):
 while s:
  b=s&-s;s-=b;yield b.bit_length()-1

def allm(A):
 conflict=[0]*25
 for i,j in combinations(range(25),2):
  if (A[i]&A[j]).bit_count()==2-(A[i]>>j&1):
   conflict[i]|=1<<j;conflict[j]|=1<<i
 def visit(m,o,k):
  if k==0:
   if all((r&m).bit_count()+(m>>j&1)<=2 for j,r in enumerate(A)):yield m
   return
  while o:
   b=o&-o;o-=b
   yield from visit(m|b,o&~conflict[b.bit_length()-1],k-1)
 out=[]
 for p in range(128):
  if p.bit_count()>3:continue
  ban=0
  for s in pop(p):ban|=conflict[s]
  if ban&p:continue
  out.extend(visit(p,((1<<25)-128)&~ban,p.bit_count()+2))
 return sorted(out)



AB=json.loads([s for s in sys.stdin if s.startswith('[[')][-1])
assert len(AB)==371
def capsets(tt):
 index,*uv=tt;A=AB[index];e=sum(1<<a for a in uv);YY=sum(1<<i for i in range(7))
 Z=[3*(e>>u&1)-(e&A[u]).bit_count()-(1 if u<7 else -1)for u in range(25)]
 pp=list(i for i in range(25)if Z[i]==1);N=[i for i,v in enumerate(Z)if v==-1]
 pm=sum(1<<u for u in pp);ix={x:i for i,x in enumerate(pp)};pivs=[ix[u]for u in uv]
 pack=lambda m:sum((m>>u&1)<<i for u,i in ix.items())
 Q={tuple(sorted((i,j))):2-(A[a]>>b&1)-(A[a]&A[b]).bit_count()for (i,a),(j,b)in combinations(enumerate(pp),2)}
 kn=[pack(A[u]&pm)for u in N]
 a2=sum(A[x]>>z&1 for x,z in combinations(pp,2))
 oldr=sum((r&pm).bit_count()*((r&pm).bit_count()-1)//2 for z,r in zip(Z,A)if z==0)
 initialh=sum((A[v]&pm).bit_count()==4 for v in N)
 aa=sum(A[u]>>w&1 for u,w in combinations(range(7),2))
 choices=[(m,pack(m&pm)) for m in allm(A)if (m&e).bit_count()==1 and (m&127).bit_count()<=(2 if aa==2 else 3) and 2<=(m&pm).bit_count()<=4 and (m&sum(1<<u for u in N)).bit_count()<=(m&pm).bit_count()-2]
 def gen(uu):
  v=uv[uu];C=sorted((m,mask)for m,mask in choices if m>>v&1)
  req=[2-(A[v]>>w&1)-(A[v]&A[w]).bit_count()if w!=v else 6 for w in range(25)]
  bits=[sum(1<<i for i,(m,mask)in enumerate(C)if m>>w&1)for w in range(25)]
  cap=[(m&A[v]).bit_count()for m,_ in C];assert max(cap,default=0)<=1
  compat=[sum(1<<i for i,(a,x)in enumerate(C)if (a&m).bit_count()<=2)for m,_ in C]
  d=list(req);o=(1<<len(C))-1;bag=[];out={};nc=0
  def pp(z):
   while z:b=z&-z;yield b.bit_length()-1;z-=b
  def perfect(S):
   if not S:return True
   k=S[0]
   return any((C[k][0]&C[g][0]).bit_count()==1 and perfect([j for j in S if j not in (k,g)])for g in S[1:])
  def pick(av):
   nonlocal nc
   if len(bag)==6:
    if any(d)or not perfect([p for p in bag if not cap[p]]):return
    nc+=1;out.setdefault(tuple(sorted(C[k][1]for k in bag)),set()).add(tuple(sorted(C[k][0]for k in bag)));return
   if not av:return
   sel=-1;nt=10**9
   for w in range(25):
    if w==v:continue
    cw=d[w]
    if cw:
     n=(av&bits[w]).bit_count()
     if cw>n:return
     score=n if cw==1 else n*(n-1)//2
     if score<nt:sel=w;nt=score
   if sel<0:return
   need=d[sel];opts=list(pp(av&bits[sel]));pv=av&~bits[sel]
   for ss in combinations(opts,need):
    if need==2 and not(compat[ss[0]]>>ss[1]&1):continue
    good=True;ds=[];av2=pv
    for k in ss:
     av2&=compat[k]
     for q in pp(C[k][0]):
      ds.append(q);d[q]-=1
      if d[q]<0:good=False
      if not d[q]:av2&=~bits[q]
    if good:
     bag.extend(ss);pick(av2);del bag[-need:]
    for q in ds:d[q]+=1
  pick(o)
  return out
 L,R=gen(0),gen(1);dist=Counter();cm=[]
 rm0={s:1-bool(A[pp[s[0]]]>>pp[s[1]]&1) for s in Q}
 for a,b in product(L,R):
  bags=a+b
  rr=dict(Q);u=0
  for c in bags:
   for t in combinations(pop(c),2):rr[t]-=1
  if min(rr.values())<0:continue
  h=initialh+sum(c.bit_count()==4 for c in bags)
  if h not in (0,1,2)or sum(rr.values())+h+oldr!=12-5*a2:continue
  B=[]
  for i,j in combinations(range(7),2):
   sig=[w for w in list(kn)+list(bags)if w>>i&w>>j&1]
   if len(sig)==2 and min(w.bit_count()for w in sig)==2:B.append((i,j))
  if len(B)<2+2*h+(h if a2==1 else 0):continue
  dist[h,len(B)]+=1
  if h==0 and len(B)==2:cm.append((L[a],R[b]))

 return cm



def isos(U,V):
 g,c,s=U;f,b,t=V
 cls=sorted(set(c))
 sig=lambda row,colors:(tuple(sum(1 for j,v in enumerate(colors)if v==k and(row>>j&1))for k in cls))
 b=[v[::-1]for v in b];cc=[(k,sig(row,c))for k,row in zip(c,g)];bc=[(k,sig(row,b))for k,row in zip(b,f)]
 if Counter(cc)!=Counter(bc):return
 pos=[tuple(k for k,d in enumerate(bc)if d==e)for e in cc]
 o=sorted(range(len(c)),key=lambda i:len(pos[i]));tup=[]
 def rec(k,m):
  if k==len(o):
   yield tuple((s[a],t[u]) for a,u in zip(o,tup));return
  i=o[k]
  for j in pos[i]:
   if m>>j&1 or any((g[i]>>a&1)!=(f[j]>>u&1)for a,u in zip(o,tup)):continue
   tup.append(j);yield from rec(k+1,m|1<<j);tup.pop()
 yield from rec(0,0)


def merge(I,J,iso):
 A=AB[I[0]];B=AB[J[0]];ix={b:a for a,b in iso};off=25
 for j in range(25):
  if j not in ix:ix[j]=off;off+=1
 F=list(A)+[0]*(off-25)
 for j in range(25):
  for k in pop(B[j]):F[ix[j]]|=1<<ix[k]
 return F,ix

tb={}
for ix,A in enumerate(AB):
 for x,y in combinations(range(7),2):
  if not(A[x]>>y&1):continue
  e=1<<x|1<<y; col=[1 if i<7 else -1 for i in range(25)]
  r=[3*(e>>i&1)-(A[i]&e).bit_count()-col[i] for i in range(25)]
  assert set(r)<={-1,0,1}
  ps=[u for u,v in enumerate(r)if v==1]; assert len(ps)==7

  S=[u for u,v in enumerate(r)if v];assert len(S)==13
  G=[sum((A[u]>>v&1)<<q for q,v in enumerate(S))for u in S]
  tb[ix,x,y]=(G,[(col[u],r[u])for u in S],S)
def sew(I,J,iso):
 A=AB[I[0]];B=AB[J[0]]
 ix={j:i for i,j in iso};priv=[k for k in range(25)if k not in ix];ix.update({k:25+i for i,k in enumerate(priv)})
 t=[k for k in range(25)if k not in dict(iso)]
 F=list(A)+[0]*12
 for i in range(25):
  for j in pop(B[i]):F[ix[i]]|=1<<ix[j]
 S=tuple(I[1:]);assert all((F[u]).bit_count()==14 for u in S)
 def debit(x,v):
  return 2-((F[v]>>x)&1)-(F[x]&F[v]).bit_count()
 l=list(t);r=list(range(25,37))
 l0=[[x for x in l if (F[u]>>x)&1]for u in S];r0=[[x for x in r if(F[u]>>x)&1]for u in S]
 need={(lkey,rkey): ([debit(x,S[rkey])for x in l0[lkey]],[debit(y,S[lkey])for y in r0[rkey]])for lkey,rkey in product(range(2),repeat=2)}
 return F,ix,l0,r0,need

def variants(I,J,iso,limit=-1):
 F,ix,ls,rs,need=sew(I,J,iso); stats=Counter()
 def room(x,y):
  if (F[x]&F[y]).bit_count()>1:return False
  if any((F[v]&F[y]).bit_count()+(F[v]>>y&1)>=2 for v in pop(F[x])):return False
  if any((F[v]&F[x]).bit_count()+(F[v]>>x&1)>=2 for v in pop(F[y])):return False
  return True
 def push(x,y):
  F[x]^=1<<y;F[y]^=1<<x
 bins=[]
 for a,b in sorted(need):
  ln,rn=need[a,b]
  if min(ln+rn)<0:return
  assert max(ln+rn)<=1
  if sum(ln)!=sum(rn):return
  l=[i for i,k in zip(ls[a],ln)if k];r=set(i for i,k in zip(rs[b],rn)if k);bins.extend((i,r,a,b)for i in l)
 used=set()
 # A partially filled pair can never lose a common neighbour.
 def rec(todo):
  if not todo:
   stats['complete']+=1;yield tuple(F);return
  dom=[]
  for i,r,a,b in todo:
   d=[j for j in r if(j,a,b)not in used and room(i,j)]
   if not d:return
   dom.append(d)
  t=min(range(len(todo)),key=lambda k:len(dom[k]));i,_,a,b=todo[t];to=todo[:t]+todo[t+1:]
  for j in dom[t]:
   push(i,j);used.add((j,a,b));yield from rec(to);used.remove((j,a,b));push(i,j)
   if limit>=0 and stats['complete']>=limit:return
 if all((F[i]&F[j]).bit_count()+(F[i]>>j&1)<=2 for i,j in combinations(range(37),2)):yield from rec(bins)



from pathlib import Path
raw=next(k.strip()for k in reversed(Path(sys.argv[1]).read_text().splitlines())if k.startswith('[['));assert hashlib.sha256(raw.encode()).hexdigest()=='213bccede89d4a7b2be5980a221711f6e873dea861d6ec19a998476fba4c634a'
allow=[e for e in json.loads(raw) if all(k[0] not in (101,160,211) for k in e)]
assert len(allow)==663
inc={tuple(k)for e in allow for k in e}
eligible=sorted(i for i in range(len(AB))if sum(k[0]==i for k in inc)==2)
assert eligible==[76,87,97,98,123,125,130,154,155,274,275,284,285,297,298,303,304,316,317,345,351,352]

def matchingcode(S,F):
 edge=[];R=set(S)
 for i in S:
  d=[j for j in S if F[i]>>j&1]
  if len(d)>1:return None
  if d and i<d[0]:edge.append((i,d[0]));R.discard(i);R.discard(d[0])
 return R,edge
def neighbor_frames(i):
 A=AB[i[0]];U=sum(1<<u for u in tb[i][2]);z=set();receipt=set()
 for I,J in allow:
  if i==tuple(I):j=tuple(J)
  elif i==tuple(J):j=tuple(I)
  else:continue
  for iso in isos(tb[i],tb[j]):
   F,ix=merge(i,j,iso)
   if any((F[u]&F[v]).bit_count()+(F[u]>>v&1)>2 for u,v in combinations(range(37),2)):continue
   if next(variants(i,j,iso,1),None) is None:continue
   pr=list(range(25,37));cc=matchingcode(pr,F);assert cc is not None
   R,D=cc;receipt.add((tuple(sorted(F[v]&U for v in R)), tuple(sorted(tuple(sorted((F[x]&U,F[y]&U)))for x,y in D))))
   S=tuple(i[1:]);z.add(tuple(tuple(sorted(F[v]&U for v in range(25,37)if F[v]>>p&1))for p in S))
 return U,z,receipt
def run(i):
 A=AB[i];ens=[(u,v) for u,v in combinations(range(7),2)if A[u]>>v&1];assert len(ens)==2
 blocks=[capsets((i,*e))for e in ens]


 new=[];allrec={}
 for ee,stack in zip(ens,blocks):
  U,keys,hints=neighbor_frames((i,*ee));allrec[tuple(ee)]=(U,hints); out=[]
  for L,R in stack:
   by=[]
   for T in (L,R):
    vv={}
    for ss in T:vv.setdefault(tuple(sorted(m&U for m in ss)),[]).append(ss)
    by.append(vv)
   for l,r in keys:
    if l in by[0] and r in by[1]:out.append((by[0][l],by[1][r]))
  new.append(out)
 blocks=new;nm=[[tuple(map(len,(L,R)))for L,R in t]for t in blocks]
 qp=list(combinations(range(25),2));tp=list(combinations(range(25),3))
 qmap={pair:1<<j for j,pair in enumerate(qp)};tmap={tr:1<<j for j,tr in enumerate(tp)}
 low=sum(1<<j for j,(u,v)in enumerate(qp)if 2-(A[u]>>v&1)-(A[u]&A[v]).bit_count()==1)
 def sign(S):
  U=V=T=0
  for m in S:
   p=list(pop(m));q0=sum(qmap[t]for t in combinations(p,2));t0=sum(tmap[t]for t in combinations(p,3))
   if (V&q0)or(U&q0&low)or(T&t0):return None
   V|=U&q0;U|=q0;T|=t0
  return S,U,V,T
 allsite=(1<<25)-1; native=sum(1<<p for e in ens for p in e)
 from functools import lru_cache
 import numpy as np
 centers_masks=sorted({m for slot in blocks for L,R in slot for T in (L,R) for ss in T for m in ss})
 mid={m:j for j,m in enumerate(centers_masks)}
 Q0=np.array([[27*(u==v)+1-9*(A[u]>>v&1)for v in range(25)]for u in range(25)],float)
 W=np.array([[1-9*(m>>v&1)for v in range(25)]for m in centers_masks],float)
 vv,VV=np.linalg.eigh(Q0);pos=vv>1e-8;Gcomp=((W@VV[:,pos])/vv[pos])@(W@VV[:,pos]).T;Qinv=np.linalg.inv(Q0)
 GG=np.rint(Q0).astype(np.int64);WW=W.astype(np.int64);strict=Counter()
 def psd_granted(G,idx,adj):
  v,u=np.linalg.eigh(G)
  if v[0]>=-1e-8:return True
  r=u[:,0];p=-(Qinv@(W[idx].T@r));x=np.r_[p,r]
  # A floating value by itself never rejects: test a literal integer vector in the actual 31/37 station Gram matrix.
  C=np.ones((len(idx),len(idx)),np.int64)+27*np.eye(len(idx),dtype=np.int64)
  for a,b in adj:C[a,b]-=9;C[b,a]-=9
  full=np.block([[GG,WW[idx].T],[WW[idx],C]])
  for bound in (2**12,2**19):
   z=np.rint(x*(bound/np.max(np.abs(x)))).astype(np.int64)
   assert max(abs(z))<=bound and len(z)**2*28*bound**2<2**62
   if int(z@full@z)<0:strict[len(idx)]+=1;return False
  return True

 @lru_cache(None)
 def inner(S):
  v=(S[0]&native).bit_length()-1;uu=[t for t,m in enumerate(S)if not(A[v]&m)]
  def pairs(U):
   if not U:yield [];return
   a=U[0]
   for j in range(1,len(U)):
    b=U[j]
    if (S[a]&S[b]).bit_count()>1:continue
    for z in pairs(U[1:j]+U[j+1:]):yield [(a,b)]+z
  idx=[mid[m]for m in S];R=27*np.eye(6)+1-Gcomp[np.ix_(idx,idx)];ans=[]
  for z in pairs(uu):
   M=R.copy()
   for a,b in z:M[a,b]-=9;M[b,a]-=9
   if psd_granted(M,idx,z):ans.append((M,tuple(z)))
  return ans
 @lru_cache(None)
 def links(S,T):
  sp=(S[0]&native).bit_length()-1;tp=(T[0]&native).bit_length()-1
  assert sp!=tp and all(m&native==1<<sp for m in S)and all(m&native==1<<tp for m in T)
  L=[2-(m&A[tp]).bit_count()for m in S];R=[2-(m&A[sp]).bit_count()for m in T]
  if min(L+R)<0 or sum(L)!=sum(R):return False
  def edge(m,n):
   if (m&n).bit_count()>=2:return False
   return all((A[v]&m).bit_count()+(m>>v&1)<2 for v in pop(n))and all((A[v]&n).bit_count()+(n>>v&1)<2 for v in pop(m))
  d=[sum(1<<j for j,n in enumerate(T)if edge(m,n))for m in S]

  ix1=[mid[m]for m in S];ix2=[mid[m]for m in T];X=1-Gcomp[np.ix_(ix1,ix2)]
  modes1=inner(S);modes2=inner(T)
  if not modes1 or not modes2:return False 
  options=[]
  def go(dom,rr,edges):
   if not dom:
    if any(rr):return False
    C=X.copy()
    for j,k in edges:C[j,k]-=9
    for P,pv in modes1:
     for Q,qv in modes2:

      allE=list(pv)+[(6+a,6+b)for a,b in qv]+[(a,6+b)for a,b in edges]
      m0=S+T;fext=list(m0)
      for a,b in allE:fext[a]|=1<<(25+b);fext[b]|=1<<(25+a)
      if any((fext[a]&fext[b]).bit_count()+((fext[a]>>(25+b))&1)>2 for a,b in combinations(range(12),2)):continue
      for a,rr in enumerate(fext):
       if any(((rr&A[w]).bit_count()+sum((m0[j]>>w)&1 for j in pop(rr>>25))+((rr>>w)&1))>2 for w in range(25)):break
      else:
       ep=tuple(sorted((sp,tp)))
       if ep in allrec:
        U,hints=allrec[ep];pair=[(x,y) for x,y in allE];unt=set(range(12))
        if any(sum(x==j or y==j for x,y in pair)>1 for j in unt):continue
        for x,y in pair:unt.discard(x);unt.discard(y)
        rr=(tuple(sorted(m0[u]&U for u in unt)),tuple(sorted(tuple(sorted((m0[x]&U,m0[y]&U)))for x,y in pair)))
        if rr not in hints:continue
       if psd_granted(np.block([[P,C],[C.T,Q]]),ix1+ix2,allE):options.append((pv,qv,tuple(edges)))
    return False
   avail=sum(1<<j for j,t in enumerate(rr)if t);opts=[]
   for i in dom:
    m=d[i]&avail;k=L[i]
    if m.bit_count()<k:return False
    z=list(combinations(pop(m),k));opts.append((len(z),i,z))
   _,i,ls=min(opts)
   for js in ls:
    r2=rr.copy()
    for j in js:r2[j]-=1
    if go([k for k in dom if k!=i],r2,edges+[(i,j)for j in js]):return True
   return False
  go([i for i,k in enumerate(L)if k],R,[])
  return options

 @lru_cache(40000)
 def check_group(y,st,cross):
   m=len(y);oo=tuple(v for g in y for v in g);n=len(oo); F=list(A)+list(oo);cross=dict(cross)
   for r,g in enumerate(F[:25]):F[r]=g|sum(1<<(25+j)for j,z in enumerate(oo)if z>>r&1)
   E=[(6*j+a,6*j+b)for j in range(m)for a,b in st[j]]+[(6*u+a,6*v+b)for (u,v),es in cross.items()for a,b in es]
   for u,v in E:F[25+u]|=1<<(25+v);F[25+v]|=1<<(25+u)
   if any((F[u]&F[v]).bit_count()+(F[u]>>v&1)>2 for u,v in combinations(range(25+n),2)):return False
   ix=[mid[z]for z in oo];S=27*np.eye(n)+1-Gcomp[np.ix_(ix,ix)]
   for u,v in E:S[u,v]-=9;S[v,u]-=9
   if not psd_granted(S,ix,E):return False
   G=np.array([[3*(u==v)+4-(F[u]>>v&1)for v in range(25+n)]for u in range(25+n)],dtype=np.int16)%7
   rk=0
   for j in range(len(G)):
    sel=np.nonzero(G[rk:,j])[0]
    if not len(sel):continue
    t=rk+sel[0];G[[rk,t]]=G[[t,rk]]
    h=G[rk]*pow(int(G[rk,j]),-1,7)%7
    G[rk+1:]=(G[rk+1:] - G[rk+1:,j,None]*h)%7;rk+=1
    if rk>38:return False
   return True

 @lru_cache(25000)
 def tri(a,b,c):
  ab=links(a,b);ac=links(a,c);bc=links(b,c)
  out=[];combs=Counter()
  if not ab or not ac or not bc:return out
  for p,q,h in ab:
   for u,r,j in ac:
    if p!=u:continue
    for v,r1,k in bc:
     if q!=v or r!=r1:continue
     ep=(((0,1),h),((0,2),j),((1,2),k))
     if check_group((a,b,c),(p,q,r),ep):out.append(((p,q,r),ep))
  return out
 def combo(y):
  a,b,c,d=y;choices=tri(a,b,c)
  if not choices:return False
  ad=links(a,d);bd=links(b,d);cd=links(c,d)
  for (p,q,r),ep in choices:
   for p2,s,h in ad:
    if p!=p2:continue
    for q2,s2,j in bd:
     if q!=q2 or s!=s2:continue
     for r2,s3,k in cd:
      if r!=r2 or s!=s3:continue
      if check_group(y,(p,q,r,s),ep+(((0,3),h),((1,3),j),((2,3),k))):return True
  return False
 def joint(dom,j,U=0,V=0,T=0,y=()):
  if j==3 and not tri(*y):return
  if j==4:
   count['two']+=1
   if combo(y):yield y
   return
  for S,B,W,F in dom[j]:
   if (U&W)or(V&B)or(U&B&low)or(T&F)or any(not links(T0,S)for T0 in y):continue
   yield from joint(dom,j+1,U|B,V|W|(U&B),T|F,y+(S,))
 count=Counter();first=None
 for ab,cd in product(*blocks):
  ds=ab+cd;f=[[r for S in D if (r:=sign(S))]for D in ds];f.sort(key=len)
  for y in joint(f,0):
   count['found']+=1
   if first is None:first=y
   break
 print('SEG',i,nm,dict(count),first and [len(x)for x in first],dict(strict),flush=True)
 assert first is None, 'Unresolved four-star joint candidate!'
if __name__=='__main__':
 selected=list(map(int,sys.argv[2:])) or eligible
 assert all(i in eligible for i in selected)
 for i in selected:run(i)
