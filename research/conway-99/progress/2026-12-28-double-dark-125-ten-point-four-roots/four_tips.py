import runpy,itertools,json,sys,hashlib
from collections import Counter
from pathlib import Path
def init(g0):
 global g,R,A,Z,ids,pop
 g=g0;R=g['row'];A=g['A'];Z=g['zz'];ids=g['ids'];pop=g['pop']
def scores(b,H):
 X=b.index(8);Y=b.index(7);p=b.index(0);q=b.index(1);ss=[]
 for i,t in enumerate(b):
  m=H[i];f=1 if i<8 else -1 if i<16 else 0;a=4 if i==p else -4 if i==q else (-(t in(3,4))+(t in(5,6)))
  assert (a+Z[t])%2==0;F=(a+Z[t])//2-f;T=(a-Z[t])//2-f;D=T-(3 if i==X else -(m>>X&1));E=-T-(3 if i==Y else -(m>>Y&1));ss.append((F,D,E))
 return tuple(ss)
def target(t,z,X,Y):
 F=(Z[t]-(t in(3,4))+(t in(5,6)))//2;T=(-Z[t]-(t in(3,4))+(t in(5,6)))//2
 return F,T+(z>>X&1),-T+(z>>Y&1)
def pools(k,H):
 b=tuple(map(int,k))+(7,7,8,8);p,q,X,Y=[b.index(j)for j in(0,1,8,7)]; # note used dark x,y are within ordinary nucleus
 msk=[sum(1<<i for i,s in enumerate(b)if s==t)for t in range(10)];bad=[sum(1<<j for j,z in enumerate(H)if i!=j and (z&H[i]).bit_count()==2-(z>>i&1))for i in range(20)]
 sc=scores(b,H);F=[sum(1<<i for i,ab in enumerate(sc)if ab[v]==s)for v,s in itertools.product(range(3),(1,-1))];assert all(max(abs(v)for v in x)<=1 for x in sc);E=[sum((H[i]&m).bit_count()for i in ids(m))//2 for m in F]
 assert F[3].bit_count()==F[5].bit_count()==5
 def pool(t):
  pa=[];s=(0,-1,1)if t==3 else(0,1,-1)
  for old,u in g['model'](list(map(int,k)))[2]:
   if u!=t or old&(1<<X|1<<Y):continue
   for j in range(16,20):
    if b[j]!=(8 if t==3 else 7):continue
    z=old|1<<j;assert target(t,z,X,Y)==s;cn=[(z&v).bit_count()for v in msk];ds=[(m&z).bit_count()for m in F]
    if any(ca>ca0 for ca,ca0 in zip(cn,R[t])):continue
    if any(s!=9 and z>>i&1 and (H[i]&msk[t]).bit_count()>=R[s][t]for i,s in enumerate(b)):continue
    if any(z&bad[i]for i in ids(z))or any((h&z).bit_count()>2-(z>>i&1)for i,h in enumerate(H)):continue
    if ds[0]>5 or ds[1]>5:continue
    if any(ds[2*v+(a<0)]>(2 if a==1 else 1) for v,a in enumerate(s)if v and a):continue
    pa.append(z)
  outs=[]
  for m,n in itertools.combinations_with_replacement(pa,2):
   if (m&n).bit_count()>2:continue
   if any((H[i]&H[j]).bit_count()+2>2-(H[i]>>j&1)for i,j in itertools.combinations(ids(m&n),2)):continue
   if any(E[2*v+1]+((F[2*v+1]&m).bit_count()+(F[2*v+1]&n).bit_count())>2 for v,a in enumerate(s)if a==-1):continue
   outs.append((m,n))
  return pa,outs
 a,aa=pool(3);z,zz=pool(6);return (b,F,sc),(len(a),len(z)),(aa,zz)
def one(k,H):
 (b,F,sc),ns,(aa,zz)=pools(k,H);bt=b+(3,3,6,6);D=range(24);mks=[sum(1<<i for i,v in enumerate(bt)if v==t)for t in range(10)];out=[]
 for P,Q in itertools.product(aa,zz):
  H0=list(H)+list(P+Q)
  for i,m in enumerate(P+Q,20):
   for j in ids(m):H0[j]|=1<<i
  for matched in ((),((0,0),),((0,1),),((1,0),),((1,1),),((0,0),(1,1)),((0,1),(1,0))):
   h=H0.copy()
   for i,j in matched:i+=20;j+=22;h[i]|=1<<j;h[j]|=1<<i
   if any((a&bb).bit_count()>2-(a>>j&1)for i,a in enumerate(h)for j,bb in enumerate(h)if i<j):continue
   if any((z&mks[t]).bit_count()>R[s][t]for i,(s,z)in enumerate(zip(bt,h))if s!=9 for t in range(10)):continue
   V=scores(bt,h)
   if any(V[i]!=sc[i]for i in range(20)):continue
   S=[sum(1<<i for i,v in enumerate(V)if v[j]==s)for j,s in itertools.product(range(3),(1,-1))];assert all(S[j].bit_count()==7 for j in(3,5))
   # Every minority vertex of BOTH normalized charged fields is now on the known union.
   valid=True
   for c in(1,2):
    pos,neg=S[2*c:2*c+2];ed=sum((h[i]&neg).bit_count()for i in ids(neg))//2
    if ed>2:valid=False;break
    for i,hr in enumerate(h):
     ne=(hr&neg).bit_count();pe=(hr&pos).bit_count();val=V[i][c]
     if ne>(1 if val==-1 else 4 if val else 3)or ne+2-4*val<pe:valid=False;break
   if valid:out.append(tuple(h))
 return ns,(len(aa),len(zz)),out
