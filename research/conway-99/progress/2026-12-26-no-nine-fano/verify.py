import collections
"""Exact exclusion of the last coherent nine-ordinary-Fano host. Python standard library."""
from itertools import combinations,permutations
from functools import lru_cache
from collections import Counter
import sys, json, zlib, base64
I=range(6)
e={(0,4),(0,5),(1,3),(1,5),(2,3),(2,4)}
pair=list(combinations(I,2)); target=[1+int(x in e)for x in pair]
def h(i,j):return tuple(sorted((i,j)))in e
bits=lambda a:tuple(i for i in I if a>>i&1)
perms=[q for q in permutations(I)if all(h(q[i],q[j])for i,j in e)]
assert len(perms)==12
permasks=[tuple(sum(1<<q[i]for i in bits(a))for a in range(64))for q in perms]
hm=[sum(1<<j for j in I if h(i,j))for i in I]
ZM=[v for v in range(64)if all(not(v&hm[i])for i in bits(v))]

def shores():
 W=[m for m in range(64)if m.bit_count()>=2 and all(h(i,j) or not((hm[i]&hm[j])&~m)for i,j in combinations(bits(m),2))]
 inc={m:tuple(t for t,(i,j)in enumerate(pair)if (m>>i)&(m>>j)&1)for m in W};seen=set();out=set()
 def gen(R,d,v):
  if v in seen:return
  seen.add(v)
  if not any(R):out.add(tuple(sorted(list(v)+[1<<i for i in I for _ in range(7-d[i])])));return
  j=next(i for i,q in enumerate(R)if q)
  for m in W:
   ix=inc[m]
   if j in ix and all(R[t]for t in ix)and all(d[i]<7 for i in bits(m)):gen(tuple(R[t]-int(t in ix)for t in range(15)),tuple(d[i]+(m>>i&1)for i in I),tuple(sorted((*v,m))))
 gen(tuple(target),tuple([0]*6),());return sorted(out)
@lru_cache(None)
def six():
 A=shores();out=set();mp=lambda pi,x:tuple(sorted(pi[t]for t in x))
 for i,p in enumerate(A):
  for q in A[:i+1]:
   # use exhaustive between physical shore histograms, no positive-only edge assumption here 
   cc=min(tuple(sorted((mp(pi,p),mp(pi,q))))for pi in permasks)
   out.add(cc)
 return sorted(out)

from itertools import product
def covers(sh):
 X=tuple(set(sh))
 def rec(v):
  if not v:yield ();return
  for t in X:
   if t&(v&-v)and t&v==t:
    for w in rec(v^t):yield (t,)+w
 out=[]
 for S in rec(63):
  u=list(sh);Y=[]
  for m in S:u.remove(m);Y.append(m|64)
  out.append(tuple(sorted(u+Y+[64]*(7-len(S)))))
 return out
def quick(P,Q):
 def heavy(i,j):return (min(i,j),max(i,j))in e
 def bad3(v):return any(not any(heavy(i,j)for i,j in combinations(T,2))for T in combinations([i for i in range(7)if v>>i&1],3))
 mat=[[int((p&q).bit_count()>=2)for q in Q]for p in P]
 if any(f and bad3(p&q)for p,row in zip(P,mat)for q,f in zip(Q,row)):return False
 for X,Y,A in [(P,Q,mat),(Q,P,list(zip(*mat)))]:
  for x,row in zip(X,A):
   if sum(row)>14 or any(sum(v for q,v in zip(Y,row)if q>>i&1)>(4 if x>>i&1 else 1)for i in range(7)):return False
  if any(sum(s*t for s,t in zip(a,b))>2 for a,b in combinations(A,2)):return False
 return True
def seven26():
 p,q=six()[26];out=set()
 for a,b in product(covers(p),covers(q)):
  k=min(tuple(sorted(tuple(sorted(pi[v&63]|(v&64)for v in x))for x in (a,b)))for pi in permasks)
  if k not in out and quick(*k):out.add(k)
 return sorted(out)
def choose(s,v,sgn,m):
 # v positive root; m bits of wing fields outside it
 target=tuple((4 if sgn<0 else 0) if (v>>i)&1 else (m>>i)&1 for i in I)
 u=collections.Counter(s);ks=sorted(u,key=lambda x:-k(x));bt={x:[i for i in I if x>>i&1]for x in ks}
 out=[]
 def rec(j,r,sel):
  if j==len(ks):
   if not any(r):out.append(tuple(sorted(sel)))
   return
  x=ks[j];G=bt[x];lo=u[x]if sgn<0 and k(x&v)>=2 else 0
  for z in range(lo,min(u[x],min(r[i]for i in G))+1):
   t=list(r)
   for i in G:t[i]-=z
   rec(j+1,t,sel+(x,)*z)
 rec(0,list(target),());return out
def tips(P,Q,p):
 out=[]
 for m in range(64):
  if p&m:continue
  A=choose(P,p,1,m);B=choose(Q,p,-1,m)
  for a,b in product(A,B):
   if len(a)+len(b)>14:continue
   out.append((m,a,b))
 return out
def adjps(P,Q,p,typ):
 m,a,b=typ;return tuple([*a,*[-x for x in b],*([0]*(14-len(a)-len(b)))])

def anchors(P,Q,ps,tt,cap=100000):
 s=len(ps);ii=range(s);pairs=list(combinations(ii,2));cm=[ps[i]&ps[j]for i,j in pairs]
 if min(cm)<1:return []
 S=collections.Counter(P)+collections.Counter(-k for k in Q);S[0]=99-len(P)-len(Q)
 for p in ps:S[p]-=1
 TT=[collections.Counter(a)+collections.Counter(-x for x in b)+collections.Counter({0:14-len(a)-len(b)})for m,a,b in tt]
 balls=[]
 for v,total in S.items():
  cnt=[t[v]for t in TT];wanted=[j for j,c in enumerate(cnt)if c]
  if not wanted:
   if total:balls.append([([(v,0,total)],(0,)*len(cm))])
   continue
  opts=[];pats=[h0 for h0 in range(1,1<<s)if all(cnt[j]for j in ii if h0>>j&1)]
  for (i,j),u in zip(pairs,cm):
   if v>=0 or (-v)&u!=u:pats=[h for h in pats if (h>>i&h>>j&1)==0]
   elif k(u)>=2:pats=[h for h in pats if (h>>i&1)==(h>>j&1)]
  def rec(z,li,used,R):
   if not any(R):
    if used<=total:
     L=li+([(v,0,total-used)]if used<total else[])
     X=tuple(sum(m for _,h,m in L if h>>i&h>>j&1)for i,j in pairs)
     opts.append((L,X))
    return
   if z==len(pats):return
   h=pats[z];members=[i for i in ii if h>>i&1]
   for n in range(min(total-used,min(R[i]for i in members))+1):
    rec(z+1,li+([(v,h,n)]if n else []),used+n,[x-n*(h>>i&1)for i,x in enumerate(R)])
  rec(0,[],0,cnt);balls.append(opts)
  if not opts:return []
 out=[];A=[(p,1<<(i+s),1)for i,p in enumerate(ps)]
 def combine(j,res,U):
  if j==len(balls):
   if all(u==2 for u in U):out.append(res+A)
   return
  for a,c in balls[j]:
   V=tuple(x+y for x,y in zip(U,c))
   if max(V)<=2:combine(j+1,res+a,V)
  if len(out)>cap:raise RuntimeError('too many')
 combine(0,[],(0,)*len(cm));return out
def base_rows(band,ps,tt,nf):
 r=len(ps);ng=len(band);G=[(v,t)for v,t,c in band];num=[c for v,t,c in band];gt=range(ng);I=range(nf)
 def has(x,k):return (x>>k)&1
 F=[[False]*ng for _ in gt];NG=[[False]*ng for _ in gt]
 for i,(v,t)in enumerate(G):
  for j,(w,u)in enumerate(G):
   if t>>r:
    b=(t>>r).bit_length()-1;F[i][j]=bool(has(u,b));NG[i][j]=not F[i][j]
   if u>>r:
    b=(u>>r).bit_length()-1;F[i][j]|=bool(has(t,b));NG[i][j]|=not bool(has(t,b))
   if v*w<0 and (abs(v)&abs(w)).bit_count()>=2:F[i][j]=True
   if v*w>0 and abs(v)&abs(w):NG[i][j]=True
 groupsP=[[i for i,(v,t)in enumerate(G)if v>0 and has(v,j)]for j in I]
 groupsQ=[[i for i,(v,t)in enumerate(G)if v<0 and has(-v,j)]for j in I]
 def heavy(i,j):return tuple(sorted((i,j)))in e
 wing=[[False]*nf for _ in gt]
 for i,(v,t)in enumerate(G):
  for j in I:
   wing[i][j]=any(heavy(j,k)and has(abs(v),k)for k in I)or any(has(t,a)and has(p,j)for a,p in enumerate(ps))
   if t>>r:
    a=(t>>r).bit_length()-1;wing[i][j]|=bool(has(tt[a][0],j))
 for i in gt:
  for j in range(i+1):
   if i==j and num[i]==1:continue
   c=sum(num[k]for k in gt if F[i][k]and F[j][k])
   if c>2:return None
   if c==2:NG[i][j]=NG[j][i]=True
 if any(F[i][j]and NG[i][j]for i in gt for j in gt):return None
 keys=[(i,j)for i in gt for j in range(i+1)if (i!=j or num[i]>1)and not NG[i][j]]
 edge={x:k for k,x in enumerate(keys)};hard=[F[i][j]for i,j in keys]
 def ix(i,j):return edge.get((max(i,j),min(i,j)))
 def D(i,js):
  return [(x,num[j]-int(i==j))for j in js if (x:=ix(i,j))is not None]
 def raw():
  for i,(v,t)in enumerate(G):
   yield (0,i),False,14,D(i,gt)
   for j in I:
    p=D(i,groupsP[j]);q=D(i,groupsQ[j])
    if has(abs(v),j):
     yield (1,i,j),False,4*int(v<0),p
     yield (2,i,j),False,4*int(v>0),q
    else:
     yield (3,i,j),False,0,p+[(l,-u)for l,u in q]
     yield (4,i,j),not wing[i][j],1,p
   for a in range(r):
    yield (5,i,a),False,2-has(t,a)+12*has(t,r+a),D(i,[j for j,(_,u)in enumerate(G)if has(u,a)])
   for j in gt:
    if j==i:continue
    ns=D(i,[z for z in gt if F[j][z]]);x=ix(i,j)
    yield (6,i,j),True,2,ns+([]if x is None else [(x,1)])
  for i,j in combinations(I,2):
   for s,C in enumerate((groupsP,groupsQ)):
    v=[(x,n*num[k])for k in C[i]for x,n in D(k,C[j])]
    yield (7,i,j,s),False,5,v
  for i in I:
   for j in I:
    if i==j:continue
    for s,C in enumerate((groupsP,groupsQ)):
     Js=[k for k in C[j]if not has(abs(G[k][0]),i)]
     v=[(x,n*num[k])for k in Js for x,n in D(k,groupsP[i])]
     yield (8,i,j,s),False,sum(num[k]for k in Js)-int(not heavy(i,j)),v
 return hard,raw
def lower(prices,spec):
 hard,raw=spec;n=len(hard);R=[0]*n;T=0;found=set()
 for lab,le,b,ls in raw():
  if lab not in prices:continue
  v=prices[lab];found.add(lab)
  assert not le or v>=0
  T+=v*b
  for j,c in ls:R[j]+=v*c
 assert found==set(prices)
 return sum(a for a,f in zip(R,hard)if f or a<0)-T
def high11(band,ps,tt,charges):
 from itertools import permutations
 I=range(6);g=len(band);a=len(ps);G=[(v,h)for v,h,n in band];num=[n for v,h,n in band];gi=range(g);lim=(1<<a)-1
 def bit(x,i):return x>>i&1
 def near(k,l):return tuple(sorted((k,l)))in e
 F=[[False]*g for i in gi];NG=[[False]*g for i in gi]
 for i,(v,t)in enumerate(G):
  for j,(w,u)in enumerate(G):
   if t>>a:
    k=(t>>a).bit_length()-1;F[i][j]|=bool(bit(u,k));NG[i][j]|=not bool(bit(u,k))
   if u>>a:
    k=(u>>a).bit_length()-1;F[i][j]|=bool(bit(t,k));NG[i][j]|=not bool(bit(t,k))
   if v*w<0 and (abs(v)&abs(w)).bit_count()>=2:F[i][j]=True
   if v*w>0 and abs(v)&abs(w):NG[i][j]=True
 for i in gi:
  for j in gi:
   if i!=j or num[i]>1:
    c=sum(num[k]for k in gi if F[i][k]and F[j][k]);assert c<=2
    if c==2:NG[i][j]=True
 assert not any(F[i][j]and NG[i][j]for i in gi for j in gi)
 assert all((ps[i]|tt[i][0])==63 for i in range(a)) # all three high anchors are wings on every unsigned external root
 ZM=[z for z in range(64)if not any(bit(z,i)&bit(z,j)for i,j in e)]
 states=[]
 for i,(v,t)in enumerate(G):
  for z in ZM:
   if z&abs(v)or any((bit(z,k)&bit(abs(v),j))or(bit(z,j)&bit(abs(v),k))for k,j in e):continue
   if t>>a and z or any(F[i][j]and z&abs(G[j][0])for j in gi):continue
   states.append((i,z))
 N=len(states);inc=[[]for _ in states];end=[];edge={}
 for i,(g1,z)in enumerate(states):
  v=G[g1][0]
  for j in range(i+1):
   g2,w=states[j];u=G[g2][0]
   if NG[g1][g2]or (g1==g2 and num[g1]==1)or z&(abs(u)|w)or abs(v)&w:continue
   eid=N+len(end);end.append((i,j));edge[i,j]=eid;inc[i].append((j,eid))
   if j!=i:edge[j,i]=eid;inc[j].append((i,eid))
 W=[0]*(N+len(end));bs=0;S=[(G[i][0],z,G[i][1])for i,z in states]
 for lab,c in charges:
  mode,*args=lab;row=[];rhs=0;le=False
  if mode==0:
   j,=args;rhs=num[j];row=[(i,1)for i,(g1,z)in enumerate(states)if g1==j]
  elif mode==1:
   i,j,l=args;L=int(not near(i,j));rhs=2*L if l==0 else L
   for k,(v,z,t)in enumerate(S):
    P=v if v>0 else 0;Q=-v if v<0 else 0
    u,w0=((z,z),(z,P),(z,Q),(P,z),(Q,z))[l]
    if bit(u,i)&bit(w0,j):row.append((k,1))
  elif mode==3:
   t,l=args
   def feat(v,z,h):return [1]+[int(v>0)*bit(abs(v),j)for j in I]+[int(v<0)*bit(abs(v),j)for j in I]+[bit(z,j)for j in I]+[bit(h,j)for j in range(a)]
   v,z,h=S[t];wing=[1-bit(abs(v)|z,j)for j in I]
   tar=[14]+[4*int(v<0)*bit(abs(v),j)+wing[j]for j in I]+[4*int(v>0)*bit(abs(v),j)+wing[j]for j in I]+[3*x for x in wing]+[2-bit(h,j)+12*bit(h,a+j)for j in range(a)]
   row=[(ee,feat(*S[k])[l])for k,ee in inc[t]]+[(t,-tar[l])]
  elif mode==4:
   t,j=args;i=states[t][0];cap=num[j]-int(i==j);le=not F[i][j]
   row=[(ee,1)for k,ee in inc[t]if states[k][0]==j]+[(t,-cap)]
  elif mode==5:
   t,j=args;i=states[t][0];assert i!=j;cap=num[j];le=True
   row=[(ee,cap*F[j][states[k][0]]+(states[k][0]==j))for k,ee in inc[t]]+[(t,-2*cap)]
  else:raise ValueError('unexpected row')
  assert not le or c>=0
  bs+=c*rhs
  for j,v in row:W[j]+=v*c
 def tr(x,v):return sum(1<<v[i]for i in range(len(v))if bit(x,i))
 stateid={t:i for i,t in enumerate(states)};gid={v:i for i,v in enumerate(G)};trans=[];ds=list(range(len(W)))
 def find(x):
  while x!=ds[x]:ds[x]=ds[ds[x]];x=ds[x]
  return x
 def join(x,y):
  i,j=find(x),find(y)
  if i!=j:ds[max(i,j)]=min(i,j)
 for pi in permutations(I):
  if not all(near(pi[i],pi[j])for i,j in e):continue
  xx=[tr(p,pi)for p in ps]
  if set(xx)!=set(ps):continue
  hp=[ps.index(p)for p in xx];sg=[gid.get(((1 if v>=0 else -1)*tr(abs(v),pi),tr(t&lim,hp)|(tr(t>>a,hp)<<a)),-1)for v,t in G]
  if -1 in sg or any(num[i]!=num[j]for i,j in enumerate(sg)):continue
  st=[stateid.get((sg[i],tr(z,pi)),-1)for i,z in states]
  if -1 in st:continue
  trans.append(pi)
  for i,j in enumerate(st):join(i,j)
  for m,(i,j)in enumerate(end):join(N+m,edge[st[i],st[j]])
 rr={}
 for i,v in enumerate(W):
  ix=find(i);rr[ix]=rr.get(ix,0)+v
 assert len(trans)==6 and len(W)==6094 and len(rr)==1058
 gap=-bs+1485*min(0,min(rr.values()));assert gap>0,(bs,min(rr.values()),gap)
 return gap,len(charges)
from collections import defaultdict
from functools import reduce
from operator import or_
import json,sys,zlib,base64
def sets(k):return (j for j in range(7)if k>>j&1)
def make_designs():
 planes={tuple(sorted(sum(1<<pi[i] for i in range(7) if (i-j)%7 in (0,1,2,4))for j in range(7)))for pi in permutations(range(7))}
 assert len(planes)==30
 tt=[p for d in sorted(planes)for p in permutations(d)];n=len(tt);assert n==151200
 pats=[k for k in range(128)if k.bit_count()==4]
 row=[{k:bytearray(n//8)for k in pats}for j in range(7)];col=[{k:bytearray(n//8)for k in pats}for j in range(7)]
 slots=[tuple(sets(v))for v in range(128)]
 for v,rs in enumerate(tt):
  rb=v>>3;bb=1<<(v%8);cs=[0]*7
  for i,k in enumerate(rs):
   row[i][k][rb]|=bb
   for j in slots[k]:cs[j]|=1<<i
  for j,k in enumerate(cs):col[j][k][rb]|=bb
 rr=[{k:int.from_bytes(x,'little')for k,x in r.items()}for r in row]
 cc=[{k:int.from_bytes(x,'little')for k,x in r.items()}for r in col]
 cell=[[reduce(or_,[b for k,b in rr[i].items()if k>>j&1],0)for j in range(7)]for i in range(7)]
 return tt,rr,cc,cell,(1<<n)-1
TT,ROW,COL,CELL,ALL=make_designs()
def propagate(P,Q):
 N=len(P);M=len(Q);A=[[0 if not x&y else 2 if (x&y).bit_count()>=2 else 1 for y in Q]for x in P]
 ds=[ALL]*7;pi=[[k for k,x in enumerate(P)if x>>i&1]for i in range(7)];qi=[[k for k,x in enumerate(Q)if x>>i&1]for i in range(7)]
 assert all(len(v)==7 for v in pi+qi)
 while True:
  old=[r[:]for r in A]
  for shore,(XX,YY)in enumerate([(P,Q),(Q,P)]):
   R=A if not shore else list(map(list,zip(*A)));nx=len(XX);ny=len(YY)
   fx=[{v for v,z in enumerate(row)if z==2}for row in R];bx=[{i for i in range(nx)if j in fx[i]}for j in range(ny)]
   ov=[[len(a&b)for b in fx]for a in fx]
   if any(ov[i][j]>2 for i in range(nx)for j in range(i)):return None
   for k,(x,fs) in enumerate(zip(XX,fx)):
    if len(fs)>14:return None
    used=[sum(YY[j]>>i&1 for j in fs)for i in range(7)];lims=[4 if x>>i&1 else 1 for i in range(7)]
    if any(a>b for a,b in zip(used,lims)):return None
    ban=sum(1<<i for i in range(7)if used[i]==lims[i])
    for j in range(ny):
     if R[k][j]==1 and (YY[j]&ban or any(ov[k][r]>=2 for r in bx[j])):R[k][j]=0
   if shore:A=list(map(list,zip(*R)))
  for i in range(7):
   r,c=pi[i],qi[i];b=ds[i]
   for ai,u in enumerate(r):
    for bi,v in enumerate(c):
     if A[u][v]!=1:b &= CELL[ai][bi] if A[u][v]==2 else ALL^CELL[ai][bi]
   if not b:return None
   for sh,(X,Y,rr,ss,rt)in enumerate([(P,Q,r,c,ROW),(Q,P,c,r,COL)]):
    for ai,u in enumerate(rr):
     o=[v for v in range(len(Y))if v not in ss and (A[v][u]if sh else A[u][v])==2]
     counts=[sum(Y[v]>>k&1 for v in o)for k in range(7)];lims=[(4 if X[u]>>k&1 else 1)-counts[k]for k in range(7)]
     dd=[sum(1<<j for j,v in enumerate(ss)if Y[v]>>k&1)for k in range(7)]
     for pat,bb in rt[ai].items():
      if any((pat&d).bit_count()>l for d,l in zip(dd,lims)):b &= ALL^bb
   if not b:return None
   ds[i]=b
   for ai,u in enumerate(r):
    for bi,v in enumerate(c):
     if A[u][v]==1:
      w=b&CELL[ai][bi]
      if not w:A[u][v]=0
      elif w==b:A[u][v]=2
  if old==A:return A,ds
def price(P,Q,pr,cert,extra=False):
 A,ds=pr
 x=P+Q; n=len(x); N=len(P); E={}; fixed=[set()for _ in x]
 for k in range(N):
  for l in range(len(Q)):
   if A[k][l]==2:fixed[k].add(l+N);fixed[l+N].add(k)
 bdst=[];idx=0
 for a in range(n):
  for b in range(a):
   isc=(a>=N)!=(b>=N);cap=1
   if isc:
    if x[a]&x[b] and not A[b][a-N]:cap=0
   elif x[a]&x[b]:cap=0
   if len(fixed[a]&fixed[b])>=2:cap=0
   if b in fixed[a]:
    if not cap:return False
    cap=2
   if cap:E[a,b]=E[b,a]=idx;idx+=1;bdst.append((1 if cap==2 else 0,1))
 ub=[];eq=[];bv=[];be=[]
 def new(row,sign,c):
  row=[(j,v) for j,v in row if j is not None and v]
  if sign:ub.append(row);bv.append(c)
  else:eq.append(row);be.append(c)
 for a in range(n):
  new([(E.get((a,b)),1)for b in range(n)],1,14)
  for i in range(7):
   Pk=[b for b in range(N)if x[b]>>i&1];Qk=[b for b in range(N,n)if x[b]>>i&1]
   s=(1 if a<N else -1) if x[a]>>i&1 else 0
   new([(E.get((a,b)),1)for b in Pk]+[(E.get((a,b)),-1)for b in Qk],0,-4*s)
   if not s:new([(E.get((a,b)),1)for b in Pk],1,1)
 for a in range(n):
  for b in range(a):
   if not fixed[a] and not fixed[b]:continue
   row=[(E.get((a,b)),1)]+[(E.get((b,w)),1)for w in fixed[a]]+[(E.get((a,w)),1)for w in fixed[b]-fixed[a]]
   new(row,1,2)
 for i in range(7):
  r=[k for k in range(N)if P[k]>>i&1];q=[k for k in range(len(Q))if Q[k]>>i&1]
  d=ds[i];num=[];weights=[]
  while d:lb=d&-d; d^=lb;num.append(lb.bit_length()-1);weights.append(idx);idx+=1;bdst.append((0,1))
  new([(j,1)for j in weights],0,1);m=[TT[q]for q in num]
  for ai,a in enumerate(r):
   for bi,b in enumerate(q):
    if A[a][b]!=1:continue
    new([(E.get((a,b+N)),-1)]+[(weights[j],1)for j in range(len(m))if m[j][ai]>>bi&1],0,0)
 if extra:
  for i,j in combinations(range(7),2):
   for V in [range(0,N),range(N,n)]:
    new([(E.get((a,b)),1)for a in V if x[a]>>i&1 for b in V if x[b]>>j&1],0,5)

 rows=ub+eq;rhs=bv+be;co=[0]*idx;total=0;gap,vs=cert
 assert gap>0 and len({j for j,k in vs})==len(vs)
 for j,k in vs:
  assert 0<=j<len(rows) and (j>=len(ub) or k>=0)
  total+=k*rhs[j]
  for v,a in rows[j]:co[v]+=k*a
 assert sum(v*bdst[j][0 if v>0 else 1]for j,v in enumerate(co))-total==gap
 return gap

k=lambda m:m.bit_count();E=e;I=range(6)
def read64(s):return json.loads(zlib.decompress(base64.b64decode(s)))
banks={"18":"eNp1z9EJgDAMRdGFnmBM0uosofuvYStVX0D/ekngpBERG8SxNizSEKEQG3WFzVjuKtjeUYFx+Ltn67NXoDv0mLWjU+MpbeSwS7KdbU92ZbuyXZMtbB/9ln/bkq1sa7KdbWfb2e4c2bV//cNuJ3RxWZc=","20":"eNptkVsOxSAIRDdEE3lo27WY7n8bFxQRk/vXU4Rhht57F6iAH8gH9o0lAb0J+DG4nASNsBlVIChaWoQ8cLzUJtgjjWiSYUfgBtVaDdE0Ekk5CDfpjGYTJzFIKDDg2GxVlPT/guGUA1Kl5SbCYYCcaEgtklybMWwgB/E10GEIXxwUu4tLYyRefUNNnLfUoLq7+N01HU4mixF/AsnQEqgUeWjVVi+++mP3CldGlIhmza8px8s674DztmRbpVA5bLKtmGBaWdmXfFh+c4q856mt2/JYceCeUV0Y/2Xz2LuVwB2VMI2HTTxsqrHvBy4iwv8=","21":"eNqN0msOxCAIRtEN0UQEC66FuP9tjM6j/UgmjT9vMZ5gGhFRiY3KoIMHRQhxWfUO/cbxq76+36Fp1K6RNDinfIWTUvnUykV7ohlpRroWuHKGphHQ5zZ9It1B7mlnx5097ewIK5yT/gQrwg6wJxg3maFpBHBF2J/gtrexIWwJNoRlGxaEDWBLMP42MwAWRut+mbburn/g8QIHba+u","23":"eNp9kgEKhDAMBD8UwSaN1bcU//+NS6JtttxxoOCwms1u7b13prJTuWmzO6iRDhLXeCHTBrSU6vtigoLUQBKlmnAgXP4UoD5hR+CEd5qTbSEFVhK70tesJqm/OIacJKSPWUyx0IfbzZhlmotLMPORJoU27KDGIIh2TjjJJoB3LA0JdEnQlgTyL4FgggsDQClGda5soLD/tSQTUJ5vhsSK584NUxtlam74F8DBH25c5LuRILZsSTpotIW/oPDSVl3a2n+2dX8Aw/i1DQ==","25":"eNqdkW0KxCAMRC+UgjHGj7NI73+NNV3tTqAU2X8+jW8G7b33RJnCSekkWzMDSDQ4FlWkdA2yGimF62gR59/kuERMPJ1G0ZF8yXBYC1aJABFLijw0ya7JJC4bTWa2e4aA2Qmz2b1Je8nW3WyZeYzhx6TYbB8o3YPjRxbUoQ+25FvJqGRUSkDloE1lA2NzHavrWFGYX4QVhNUJsxNmFOpfDYsTll1hAWFxQnVCRaE8Cs8PqsfTFQ==","26":"eNpFlEuOAzEIRO+SdUcCbD6eq7RyktHcfZyEKu+eKAxlTPfvQx4/95Drvmtd6q/rVtMvmBKqwWbDgOSQwhsSUo6GMkC3sBWAPq4egxSkdT0bF9yFGGlCTsGZlGRQUTL1ZJocVOh2DhkcpRtpUHb4yDiF4hzPE022zySta8iH6iQWfdQpVPSxjvlFvTiGkknKrl77wk3TSPBTM0nwUw4T5czzgJrslvBVXJhaTkJsiZCMNLhZ/q28aV+p8Sye+QkmMrlzOp306fd6XQ/VvchqsTfZRlxzvvWpDUGAlIgsAbQ0RAEd2QvEd4MfzeGgPdmmPUUQTqz95s/G96MDMe9VnE9hPrI79wBE8mBRx5ckKqAxmDjmQacepASFMHGPiGjU6Sjw6UsdQ3tJiXS06GidPwkNvZ+eGNSTVN8X/fsHgocLeg=="}
highcharges=[[[0,17],828402],[[0,42],11834],[[3,0,3],11834],[[3,0,6],11834],[[3,0,19],201183],[[3,1,21],213018],[[3,2,19],201183],[[3,3,21],213018],[[3,4,19],201183],[[3,5,21],213018],[[3,24,19],201183],[[3,24,20],106509],[[3,25,19],201183],[[3,25,20],213018],[[3,25,21],201183],[[3,45,4],11834],[[3,46,4],11834],[[3,47,2],11834],[[3,47,5],11834],[[3,47,10],213018],[[3,48,2],11834],[[3,48,5],11834],[[3,49,2],11834],[[3,49,5],11834],[[3,50,1],153846],[[3,50,10],213018],[[3,51,0],21302],[[3,51,1],132544],[[3,52,1],153846],[[3,53,1],153846],[[3,54,1],153846],[[3,85,0],106509],[[3,86,1],11834],[[3,86,6],153846],[[3,86,19],130178],[[3,114,1],11834],[[3,115,1],11834],[[3,115,4],11834],[[4,141,15],35503],[[4,141,21],35503],[[0,15],-177515],[[0,28],-366864],[[1,0,1,2],-213018],[[1,0,3,2],-213018],[[3,0,7],-153846],[[4,0,47],-23669],[[3,1,7],-153846],[[3,1,19],-11834],[[3,2,7],-153846],[[3,3,7],-153846],[[3,3,19],-11834],[[3,4,7],-153846],[[3,5,7],-153846],[[3,5,19],-11834],[[3,24,8],-153846],[[3,25,8],-153846],[[3,25,10],-153846],[[3,45,1],-47337],[[3,46,1],-47337],[[3,47,1],-59172],[[3,48,1],-59172],[[3,49,1],-59172],[[3,85,1],-47337],[[3,85,2],-213018],[[3,85,14],-213018],[[3,85,20],-213018],[[4,85,46],-23669],[[3,86,2],-59172],[[3,86,3],-47337],[[3,86,4],-47337],[[3,86,7],-213018],[[4,141,27],-35503],[[4,141,42],-11834],[[4,0,16],213018],[[4,1,15],213018],[[4,2,16],213018],[[4,3,15],213018],[[4,4,16],213018],[[4,5,15],213018],[[5,86,46],82840]]
pin={18:(0,(21,30,43)),20:(0,(21,30,43)),21:(0,(14,29,35)),23:(0,(14,29,42)),25:(0,(14,29,35))}
B=six();assert len(shores())==16 and len(B)==27;z=cnt=0;common=[];empty=[];hgap=None;smin=None
for n,(P,Q)in enumerate(B):
 if 63 in P or 63 in Q:common.append(n);continue
 if n==26:continue
 if n==11:
  ps=(29,46,51);ts=[tips(P,Q,p)for p in ps];assert [len(u)for u in ts]==[1,1,1]
  tt=tuple(u[0]for u in ts);L=anchors(P,Q,ps,tt);assert len(L)==1;hgap=high11(L[0],ps,tt,highcharges)
 elif n in pin:
  s,ps=pin[n];p,q=(P,Q)if not s else(Q,P);pr=iter(read64(banks[str(n)]));t=0
  for tt in product(*(tips(p,q,x)for x in ps)):
   for band in anchors(p,q,ps,tt):
    cash=next(pr);sysm=base_rows(band,ps,tt,6)
    if cash=='fixed':assert sysm is None
    else:
     ds={tuple(lab):v for lab,v in cash};gap=lower(ds,sysm);assert gap>0;smin=gap if smin is None else min(smin,gap)
    t+=1
  assert next(pr,None)is None and t=={18:3,20:3,21:6,23:6,25:9}[n];cnt+=t;print('named-root',n,t,flush=True)
 else:
  assert any(not tips(p,q,x)for p,q in ((P,Q),(Q,P))for x in sorted(set(p),key=lambda u:-u.bit_count())if x.bit_count()>=2)
  empty.append(n)
assert common==[0,1,2,3,4] and len(empty)==15 and hgap==(103541,80) and cnt==27
X=seven26();D=read64(banks['26']);assert len(X)==12
zz=0;gg=[]
for j,(p,q)in enumerate(X):
 t=propagate(p,q)
 if t is None:assert str(j)not in D;zz+=1
 else:gg.append(price(p,q,t,D[str(j)],True))
assert zz==10 and gg==[30,126]
print('PASS 16 shores / 27 paired six-cycle classes:',len(common),'previous common-root theorem,',len(empty),'empty single-root mask, five families with',cnt,'actual-edge certificates (minimum',smin,'), and high-root price',hgap)
print('PASS final six-cycle class plus one light external root:',len(X),'boards,',zz,'empty design banks, two strict prices',gg)
print('PASS rank38 no018/no026/no125: no coherent C6-heavy family with a seventh root light and coherent to all six. In particular the final nine-Fano host P3+C6 is excluded and L <= 8.')
