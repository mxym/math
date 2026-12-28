from __future__ import annotations
from itertools import product,permutations,combinations,combinations_with_replacement as rep
from collections import Counter
from functools import lru_cache
import itertools
def initialize(h):
 global A,zz,ids,R,pop,fp,P,Z,FP
 A=h['A']; zz=h['zz']; ids=h['ids']; R=h['row']; pop=h['pop'];fp=h['res'];P=pop;Z=zz;FP=fp
def extended(b):
 p=b.index(0);q=b.index(1);dp=b.index(7);dn=b.index(8);f=[1]*8+[-1]*8;ds=lambda i,k:3 if i==k else -int(A[i]>>k&1)
 oldy=[(zz[b[i]]+ds(i,p)-ds(i,q))//2-f[i]for i in range(16)]
 # Dark cycle is K(3,3) minus a matching. Fix the positive named dark as first.
 plus=[dp,16,17];minus=[dn,18,19];bb=b+[7,7,8,8];Y=oldy+[1,1,-1,-1]
 def allowed(H):
  for i,h in enumerate(H):
   if (h>>i)&1 or h.bit_count()>14:return False
   if bb[i]!=9:
    ct=Counter(bb[v]for v in ids(h))
    if any(n>R[bb[i]][r]for r,n in ct.items()):return False
   for j in range(i):
    if (h&H[j]).bit_count()>2-((h>>j)&1):return False
  if any(sum(j<i and Y[i]==Y[j]==s for i,h in enumerate(H)for j in ids(h))>1 for s in (-1,1)):return False
  return True
 for per in permutations(range(3)):
  if int(per[0]!=0)!=((A[dp]>>dn)&1):continue
  HH=[*A,0,0,0,0]
  for i,y in enumerate(plus):
   for j,x in enumerate(minus):
    if j!=per[i]:HH[y]|=1<<x;HH[x]|=1<<y
  if not allowed(HH):continue
  opts=[];km=(1<<dp)|(1<<dn)
  for q0 in range(16,20):
   t=bb[q0];vals=[]
   for m in fp:
    if m&km!=HH[q0]&km:continue
    if any(R[t][bb[i]]==0 for i in ids(m)):continue
    C=Counter(bb[i]for i in ids(m))
    if any(C[i]>R[t][i]for i in range(10)):continue
    H=HH.copy();H[q0]|=m
    for i in ids(m):H[i]|=1<<q0
    if allowed(H):vals.append(m)
   opts.append(vals)
  def rec(i,H):
   if i==4:
    # All six darks are now named. Through-wing vertices must see their one required dark.
    dark=sum(1<<k for k in plus+minus)
    if any( bb[k] in (3,4,5,6)and(H[k]&dark).bit_count()!=1 for k in range(16)):return
    yield tuple(H);return
   v=16+i
   for m in opts[i]:
    h=H.copy();h[v]|=m
    for k in ids(m):h[k]|=1<<v
    if allowed(h):yield from rec(i+1,h)
  yield from rec(0,HH)
def canon(H):
 o=[]
 for u in ((16,17),(17,16)):
  for v in ((18,19),(19,18)):
   perm=tuple(range(16))+u+v
   o.append(tuple(sum(1<<perm[j]for j in ids(H[i]))for i in perm))
 return min(o)
def model20(b,H,labels=False):
 n=len(H);p=b.index(0);q=b.index(1);b=b+[7,7,8,8]+([2]if n>=21 else []);B=Counter(b)
 f=[1]*8+[-1]*8+[0]*(n-16);Y=[(Z[t]+(3 if i==p else -((H[i]>>p)&1))-(3 if i==q else -((H[i]>>q)&1)))//2-f[i] for i,t in enumerate(b)]
 assert Y.count(-1)<=9 and Y.count(1)<=9 and max(map(abs,Y))<=1
 pe=list(itertools.combinations(range(n),2));rs=[2-((H[i]>>j)&1)-(H[i]&H[j]).bit_count()for i,j in pe]
 M={ij:k for k,ij in enumerate(pe)};neq=len(rs)
 if min(rs)<0:return None
 ih=[Counter(b[j]for j in ids(h))for h in H];es={v:sum(i<j and Y[i]==Y[j]==v for i,h in enumerate(H)for j in ids(h))for v in (-1,1)}
 lm=[sum(1<<j for j,t in enumerate(b)if t==r)for r in range(10)]
 yp=sum(1<<i for i,s in enumerate(Y)if s==1);yn=sum(1<<i for i,s in enumerate(Y)if s==-1)
 on=[set()for i in range(n)];jfeat={}
 for i in range(n):
  for k in range(10):
   if b[i]!=9 and ih[i][k]>=R[b[i]][k]:on[i].add(k)
 W=[];tar=[]
 for i,t in enumerate(b):
  T=([(tuple(int(k==u) for k in range(10)),R[t][u]) for u in range(10)] if t!=9 else
      [(tuple(Z),0),((0,0,1,1,1,0,0,0,0,0),2),((0,0,1,0,0,1,1,0,0,0),2)])
  for w,v in T:
   W.append((i,w));tar.append(v-sum(w[b[j]]for j in ids(H[i])))
 targets=rs+[P[k]-B[k]for k in range(10)]+tar+[14-z.bit_count()for z in H]+[9-Y.count(1),9-Y.count(-1)]+[-4*s-sum(Y[j]for j in ids(H[i]))for i,s in enumerate(Y)]+[1-es[1],1-es[-1]]
 if any(x<0 for x in rs+[P[k]-B[k]for k in range(10)]+targets[-2:]):return None
 obs=[];cols=[];zero=[0]*len(targets);lw=len(W)
 for mk in FP:
  for sm in range(1<<(n-16)):
   m=mk+(sm<<16);vtx=list(ids(m));hs=[(m&v).bit_count()for v in lm]
   pairs=[M[i,j] for i,j in itertools.combinations(vtx,2)]
   if any(rs[k]<=0 for k in pairs):continue
   # SRG edges inside the candidate's neighbor set cannot give an old neighbor >=2 edges there.
   if any((H[i]&m).bit_count()>1 for i in vtx):continue
   s1=(m&yp).bit_count();s2=(m&yn).bit_count()
   for t in range(2,10):
    if B[t]>=P[t] or any(t in on[i] for i in vtx):continue
    if t!=9:
     if any(v>w for v,w in zip(hs,R[t])) or any(hs[z]!=R[t][z] for z in ((0,1,2,7,8) if n>=21 else (0,1,7,8))):continue
    elif hs[0]+hs[1] or hs[2]+hs[3]+hs[4]>2 or hs[2]+hs[5]+hs[6]>2:continue
    y=(Z[t]-hs[0]+hs[1])//2
    if abs(y)>1 or (y and Y.count(y)==9):continue
    if y and ((s1 if y>0 else s2)+es[y]>1 or (s2 if y>0 else s1)>5):continue
    if not y and max(s1,s2)>3:continue
    c=zero.copy()
    for i in pairs:c[i]=1
    c[neq+t]=1
    for k,(i,w)in enumerate(W):
     if (m>>i)&1:c[neq+10+k]=w[t]
    off=neq+10+lw
    for i in vtx:c[off+i]=1;c[off+n+2+i]=y
    c[off+n]=int(y==1);c[off+n+1]=int(y==-1)
    c[-2]=s1*int(y==1);c[-1]=s2*int(y==-1)
    cols.append(c);obs.append((m,t,y))
 for i in (1,2):c=zero.copy();c[-i]=1;cols.append(c)
 return (obs,Y)if labels else (neq,targets,cols)
def cap21(b,H):
 bb=b+[7,7,8,8];p=b.index(0);q=b.index(1)
 for m in FP:
  if not(m>>p&1 and m>>q&1)or any(bb[i] not in (0,1,9)for i in ids(m)):continue
  h=[x+(int(m>>i&1)<<20)for i,x in enumerate(H)]+[m]
  if any((h[i]&h[j]).bit_count()>2-((h[i]>>j)&1)for i in range(21)for j in range(i)):continue
  yield h
def collect(b,H):
 r=model20(b,H,True)
 if not r:return
 obs,Y=r;opt={s:sorted(m for m,t,y in obs if y==s)for s in (-1,1)}
 assert all(t==5 if y==1 else t==4 for m,t,y in obs if y)
 bb=b+[7,7,8,8,2];n=len(H);res=tuple(-4*y-sum(Y[j]for j in ids(H[i]))for i,y in enumerate(Y))
 def add(a):return tuple(sum(m>>i&1 for m in a)for i in range(n))
 pos={}
 for co in rep(opt[1],3):pos.setdefault(add(co),[]).append(co)
 U=sum(1<<i for i,x in enumerate(bb)if x==4);V=sum(1<<i for i,x in enumerate(bb)if x==5)
 for neg in rep(opt[-1],3):
  tar=tuple(x+y for x,y in zip(add(neg),res))
  for plus in pos.get(tar,[]):
   ms=neg+plus;yy=[*Y,-1,-1,-1,1,1,1]
   h=H.copy()+list(ms)
   for k,m in enumerate(ms,n):
    for i in ids(m):h[i]|=1<<k
   if any((h[i]&h[j]).bit_count()>2-(h[i]>>j&1)for i in range(n+6)for j in range(i)):continue
   if any(sum(yy[i]==yy[j]==sg and j<i for i in range(n+6)for j in ids(h[i]))>1 for sg in (-1,1)):continue
   newU=[i for i in range(3)if not(neg[i]&V)];newV=[i for i in range(3)if not(plus[i]&U)]
   if len(newU)!=len(newV):continue
   for vv in permutations(newV):
    ext=h.copy()
    for ii,jj in zip(newU,vv):ext[n+ii]|=1<<(n+3+jj);ext[n+3+jj]|=1<<(n+ii)
    if any(sum(yy[j]for j in ids(ext[i]))!=-4*y for i,y in enumerate(yy)):continue
    if any((ext[i]&ext[j]).bit_count()>2-(ext[i]>>j&1) for i in range(n+6)for j in range(i)):continue
    yield tuple(ext)
def model27(b,H):
 n=27;pre=H[:21];pre=[h&((1<<21)-1)for h in pre];obs,Y=model20(b,pre,True)
 Y=Y+[-1]*3+[1]*3;B=b+[7,7,8,8,2,4,4,4,5,5,5];S=range(27);assert Y.count(1)==Y.count(-1)==9
 N=Counter(B);oldct=[Counter(B[j]for j in ids(h))for h in H]
 # Columns of type 3,6,9 only remain; triangular cap, both endpoints, six darks, and wing classes 4,5 exhausted.
 assert set(t for t in range(10)if P[t]>N[t])=={3,6,9} and all(Y[i]==0 for i,t in enumerate(B) if t in (3,6))
 pt=list(combinations(S,2));kv={x:k for k,x in enumerate(pt)}
 rr=[2-(H[i]>>j&1)-(H[i]&H[j]).bit_count()for i,j in pt];offset=len(rr)
 if min(rr)<0:return None
 dd=[];rhs=rr+[P[t]-N[t]for t in (3,6,9)]
 for i,t in enumerate(B):
  features=[([int(r==q)for r in range(10)],v)for q,v in enumerate(R[t])]if t!=9 else [(Z,0),((0,0,1,1,1,0,0,0,0,0),2),((0,0,1,0,0,1,1,0,0,0),2)]
  for vals,lhs in features:
   k=lhs-sum(vals[B[j]]for j in ids(H[i]))
   if k<0 and min(vals)>=0:return None
   if not any(vals[r]for r in (3,6,9)):
    if k:return None
   else:dd.append((i,vals));rhs.append(k)
 rhs +=[14-h.bit_count()for h in H]
 if min(rhs[-27:])<0:return None
 capmax=[sum(1<<i for i in S if B[i]!=9 and oldct[i][t]>=R[B[i]][t])for t in range(10)]
 lm=[sum(1<<i for i in S if B[i]==t)for t in range(10)];pp=sum(1<<i for i in S if Y[i]==1);nn=sum(1<<i for i in S if Y[i]==-1)
 bn={3:0,6:1,9:2};out=[]
 for m0,t,y in obs:
  if y or t not in bn:continue
  for u in range(64):
   m=m0+(u<<21)
   if m&capmax[t]:continue
   if (m&pp).bit_count()!=(m&nn).bit_count()or(m&pp).bit_count()>3:continue
   if t!=9:
    if any((m&lm[q]).bit_count()!=R[t][q]for q in range(10)if N[q]==P[q]):continue
   elif (m&lm[2]).bit_count()+(m&(lm[3]|lm[4])).bit_count()>2 or (m&lm[2]).bit_count()+(m&(lm[5]|lm[6])).bit_count()>2:continue
   vv=list(ids(m));ps=[kv[i,j]for i,j in combinations(vv,2)]
   if any(rr[k]<=0 for k in ps)or any((m&H[i]).bit_count()>1 for i in vv):continue
   c=[0]*len(rhs)
   for k in ps:c[k]=1
   c[offset+bn[t]]=1
   for k,(i,v)in enumerate(dd):
    if m>>i&1:c[offset+3+k]=v[t]
   for i in vv:c[-27+i]=1
   out.append((m,t,c))
 return offset,rhs,out
def wings(B,H,obs,t):
 mate=4 if t==3 else 5
 slots=[i for i,b in enumerate(B)if b==mate]
 want=[((R[b][t]-sum(B[j]==t for j in ids(h)))if b!=9 else (2-sum(B[j]in ((2,3,4)if t==3 else (2,5,6))for j in ids(h))))for i,(b,h)in enumerate(zip(B,H))]
 assert len(slots)==6
 dic={s:[]for s in slots}
 for m,typ,_ in obs:
  if typ!=t:continue
  hit=[s for s in slots if m>>s&1]
  assert len(hit)==1;dic[hit[0]].append(m)
 rr=sorted(slots,key=lambda s:len(dic[s]));row=[0]*6
 def rec(k):
  if k==6:
   if not any(want):yield tuple(row)
   return
  s=rr[k]
  for m in dic[s]:
   hit=list(ids(m))
   if any(want[i]<=0 for i in hit):continue
   for i in hit:want[i]-=1
   row[slots.index(s)]=m
   if max(want)<=5-k:yield from rec(k+1)
   for i in hit:want[i]+=1
 if min(want)>=0:yield from rec(0)
def allgr(B,H,obs):
 n=27
 U=list(wings(B,H,obs,3));V=list(wings(B,H,obs,6))
 for u in U:
  for v in V:
   H0=H.copy()+list(u+v)
   for i,m in enumerate(u+v,n):
    for k in ids(m):H0[k]|=1<<i
   if any((H0[i]&H0[j]).bit_count()>2-(H0[i]>>j&1)for i in range(39)for j in range(i)):continue
   for vr in permutations(range(6)):
    h=H0.copy();good=True
    for i,j in enumerate(vr):
     x=27+i;y=33+j
     if (h[x]&h[y]).bit_count()>1:good=False;break
     h[x]|=1<<y;h[y]|=1<<x
    if not good:continue
    if any((h[i]&h[j]).bit_count()>2-(h[i]>>j&1)for i in range(27,39)for j in range(i)):continue
    yield tuple(h)
