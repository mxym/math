from fractions import Fraction as F
from itertools import combinations,permutations
from functools import lru_cache
from math import lcm
def inverse(M):
 n=len(M);A=[[F(t)for t in r]+[F(i==j)for j in range(n)]for i,r in enumerate(M)]
 for i in range(n):
  p=A[i][i];assert p>0
  w=[x/p for x in A[i]];A[i]=w
  for j in range(n):
   if i!=j and A[j][i]:
    h=A[j][i];A[j]=[x-h*y for x,y in zip(A[j],w)]
 H=[r[n:]for r in A];d=lcm(*(x.denominator for r in H for x in r));U=[[int(d*x)for x in r]for r in H]
 assert all(sum(M[i][k]*U[k][j]for k in range(n))==d*(i==j)for i in range(n)for j in range(n))
 return d,U
def reps(book):
 _,AR,C=book.phys(book.central()); assert len(AR)==576;ro={tuple(a):rn for rn,a in enumerate(AR)}
 I=range(14);idx=sorted(t-1 for t in book.f0);gs=[];V=range(1,8)
 for a,b,c in permutations(V,3):
  d=[(a if i&1 else 0)^(b if i&2 else 0)^(c if i&4 else 0)for i in V]
  if len(set(d))!=7:continue
  s=[next(x for x in V if all(((x&j).bit_count()-(v&i).bit_count())%2==0 for i,j in enumerate(d,1)))for v in V]
  for rev in (0,7):
   p=[(h-1+rev)%14 for h in d]+[(h+6+rev)%14 for h in s]
   if {p[x]for x in idx}==set(idx):gs.append(p)
 maps=[p[:]+[book.hi[q[i-1]+1]for i in book.xx]for p in gs for q in gs if all(p[x]==q[x]for x in idx)]
 assert all(len(set(v))==24 for v in maps)
 done=set();reps=[]
 for rn,g in enumerate(AR):
  if rn in done:continue
  orbit=set()
  for p in maps:
   v=[0]*24
   for i,k in enumerate(p):v[k]=sum(1<<p[j]for j in range(24)if g[i]>>j&1)
   orbit.add(ro[tuple(v)])
  assert rn in orbit and not orbit&done;done.update(orbit);reps.append((rn,len(orbit)))
 assert len(done)==576 and len(reps)==37
 return AR,reps

from itertools import product
from pathlib import Path
from collections import Counter
I=range(5);E=range(7);H=range(7,14);I14=range(14)
def bits(vals):return sum(1<<i for i in vals)
def init(bk):
 global book,S,B,Bsign,allGL,AR,replist,shape0,ed
 book=bk;AR,replist=reps(book);allGL=[]
 for a,b,c in permutations(range(1,8),3):
  d=[(a if i&1 else 0)^(b if i&2 else 0)^(c if i&4 else 0)for i in range(1,8)]
  if len(set(d))!=7:continue
  v=[next(x for x in range(1,8) if all(((x&h).bit_count()-(j&i).bit_count())%2==0 for i,h in enumerate(d,1)))for j in range(1,8)]
  allGL.append(tuple(t-1 for t in d)+tuple(t+6 for t in v))
 assert len(allGL)==168
 S=list(map(frozenset,((0,1,9,13),(0,2,7,11),(1,2,8,12),(3,4,10,12),(5,6,8,10))))
 sq=[frozenset(t-1 for t in q)for q in book.sq];pack={frozenset(q)for q in combinations(sq,5)if all(len(y&v)<=1 for y,v in combinations(q,2))}
 images={frozenset(frozenset(p[i]for i in q)for q in S)for p in allGL};assert images==pack and len(pack)==21
 B=[]
 for X in S:
  U=[frozenset((i,j))for i,j in product(E,H)if not ({i,j}&X) and not any(book.bb(a+1,b+1)for a,b in product((i,j),X|{i,j}))]
  assert len(U)==1;B.append(U[0])
 Bsign={}
 for i,j in permutations(I,2):
  z={1 if v<7 else -1 for v in S[i]&(S[j]|B[j])};assert len(z)==1;Bsign[i,j]=z.pop()
 shape0=frozenset(v-1 for v in book.f0);ed=[{j-1 for j in r}for r in book.edges]
 # The actual positive-shore stabilizer already realizes every allowed blue placement.
 dis=[(i,j)for i,j in combinations(I,2)if not S[i]&S[j]];expected={frozenset((e,))for e in dis}|{frozenset((e,t))for e,t in combinations(dis,2)if set(e).isdisjoint(t)}
 outs=set()
 for p in allGL:
  u=[frozenset(p[i]for i in q)for q in S]
  if set(u)!=set(S):continue
  a=[S.index(q)for q in u]
  for es in [((0,3),),((0,3),(1,4))]:outs.add(frozenset(tuple(sorted((a[i],a[j])))for i,j in es))
 assert len(expected)==6 and outs==expected
def legal(g,B):
 for t,x in enumerate(B):
  while x:
   h=x&-x;i=h.bit_length()-1;x^=h
   if any((g[i]&u).bit_count()>v for u,v in zip(B,book.cap[t])):return False
   if t<2 and any(g[i]&g[j]&~B[1-t]for j in range(24)if x>>j&1):return False
 return True
Ia=range(5);I14=range(14);Jj=range(4)
codes=['aadbabbaaa','aadbabdaaa'];P0=list(combinations(Ia,2))
def sign(l,i,j):return dict(a=1,b=-1,c=2,d=-2)[codes[l][P0.index(tuple(sorted((i,j))))]]
def boxes(l):
 classes={}
 for p in allGL:
  xx=[frozenset(p[v]for v in s)for s in S];w=[frozenset(p[v]for v in s)for s in B]
  if shape0 not in xx:continue
  c=xx.index(shape0);id0={s:i for i,s in enumerate(sorted(xx,key=lambda q:tuple(sorted(q))))}
  blue=frozenset(frozenset((xx[i],xx[j])) for i,j in P0 if abs(sign(l,i,j))==2)
  key=frozenset(xx),blue
  if key not in classes:classes[key]=(l,c,xx,w)
 return list(classes.values())
@lru_cache(None)
def allr(X,W,X0,W0,k,d,sw):
 # both x,q on f0; root positive and negative labels same on shared square.
 U=tuple(int(v>=7)if v in X else 2 if v in W else 3 for v in I14)
 roots=ed if abs(k)==2 else [{i}for i in I14 if (i<7)==(d==1)]
 opts=[]
 for e in roots:
  ws=(map(set,combinations((i for i in I14 if i not in e and (i<7)==(d==1)),3)) if abs(k)==1 else
   ({i,j}for i,j in product(E,H)if not({i,j}&e)and not any(book.bb(a+1,b+1)for a,b in product({i,j},e|{i,j}))))
  for w in ws:
   V=tuple((int(i>=7)^(k<0))if i in e else 2 if i in w else 3 for i in I14)
   if any(U[t]!=V[t]for t in shape0):continue
   a,b=(V,U)if sw else (U,V);q=a+tuple(b[i-1]for i in book.xx)
   opts.append(tuple(bits(i for i,t in enumerate(q)if t==h)for h in Jj))
 return tuple(opts)
def configs():
 global raw,shapes
 shapes=boxes(0)+boxes(1);assert list(map(lambda c:len(boxes(c)),(0,1)))==[20,10]
 raw=[[],[]]
 for sw in range(2):
  for l,c,x,w in shapes:
   js=[i for i in Ia if i!=c];vs=[allr(x[j],w[j],x[c],w[c],sign(l,c,j),Bsign[c,j],sw)for j in js]
   raw[sw].append((l,c,vs))
def check(r):
 mat=AR[r];U={row for d in raw for l,c,vs in d for pool in vs for row in pool}
 rowmap={x:g for g,x in enumerate(x for x in sorted(U)if legal(mat,x))}
 rshape=[[(l,c,[[rowmap[x]for x in cell if x in rowmap]for cell in vs])for l,c,vs in d]for d in raw]
 return rowmap,rshape

def write_room(rn,dst):
 mat=AR[rn];U,SS=check(rn);n=range(24);M=[[27*(i==j)+1-9*(mat[i]>>j&1)for j in n]for i in n];H=[[396*(i==j)-18+99*(mat[i]>>j&1)for j in n]for i in n];dp,K=inverse(M)
 I=[j for j in n if j not in(13,23)];dq,Q=inverse([[H[i][j]for j in I]for i in I]);H=[[0]*24 for _ in n]
 for i,v in enumerate(I):
  for j,w in enumerate(I):H[v][w]=Q[i][j]
 with dst.open('w')as o:
  def out(X):print(*X,file=o)
  out(mat)
  for z in [1,-1,2,-2]:
   for sg in (0,1):out([v for row in book.pop(z,sg)for v in row])
  out((dp,dq))
  for row in K+H:out(row)
  out([len(U)])
  for row in U:out(row)
  for by in SS:
   out([len(by)])
   for l,c,vs in by:out([l,c]+[h for v in vs for h in (len(v),*v)])
def write_axes(fin,p):
 I0=list(combinations(range(8),2))
 with p.open('w')as o:
  for l,c,r,d in product(range(2),Ia,range(2),Ia):
   t=''.join(map(str,(l,c+1,r,d+1)));rev=t not in fin
   p=fin[t[2:]+t[:2]]if rev else fin[t];ii=[i for i in Ia if i!=c]+[i for i in Ia if i!=d]
   print(l,c,r,d,len(p),file=o)
   for sn,s in enumerate(p):
    v0={'1':1,'6':-1,'2':2,'5':-2};w=[v0[s[4*j+i if rev else 4*i+j]]for i in Jj for j in Jj];g=[sign(l,ii[i],ii[j])if j<4 else sign(r,ii[i],ii[j])if i>=4 else w[4*i+j-4]for i,j in I0]
    a=[Bsign[ii[i],ii[j]]if (j<4 or i>=4)and abs(z)==1 else 0 for (i,j),z in zip(I0,g)]
    print(*g,*a,file=o)
