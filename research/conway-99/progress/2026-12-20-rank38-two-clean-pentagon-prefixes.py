"""Conway(99,14,1,2): two rooted three-row extensions at Seidel rank 38.
Python >=3.8 standard library; integer and rational arithmetic only.
Masks in little-endian vertex order, fixed labels. These are individual
conditional branches, not a complete census of the four pentagon types."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from functools import reduce
from collections import Counter
def lcm(a,b):return a*b//gcd(a,b)
def bits(w):return [i for i in range(w.bit_length()) if w>>i&1]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def intmat(adj,scale,diag,unit):
 return [[diag*(i==j)+scale*(adj[i]>>j&1)+unit for j in range(len(adj))] for i in range(len(adj))]
def inv(A):
 n=len(A);t=[[F(v) for v in row]+[F(j==i) for j in range(n)] for i,row in enumerate(A)]
 for i in range(n):
  j=next(j for j in range(i,n) if t[j][i]);t[j],t[i]=t[i],t[j]
  h=t[i][i];t[i]=[a/h for a in t[i]]; r=t[i]
  for j in range(n):
   if j!=i and t[j][i]:
    v=t[j][i];t[j]=[x-v*y for x,y in zip(t[j],r)]
 den=reduce(lcm,(a.denominator for r in t for a in r[n:]),1)
 return den,[[int(a*den) for a in r[n:]] for r in t]
def posdef(A):
 A=[r.copy() for r in A];p=1
 for i in range(len(A)):
  z=A[i][i]
  if z<=0:return False
  for j in range(i+1,len(A)):
   for k in range(j,len(A)):
    a=z*A[j][k]-A[j][i]*A[i][k];assert a%p==0
    A[j][k]=A[k][j]=a//p
  p=z
 return True
def p7(A):
 t=[[x%7 for x in r] for r in A];p=[];d=1;n=len(A)
 for j in range(len(t[0])):
  k=len(p);rs=[i for i in range(k,n) if t[i][j]]
  if not rs:continue
  i=rs[0];t[i],t[k]=t[k],t[i];d=d*(1 if i==k else -1)*t[k][j]%7
  z=pow(t[k][j],-1,7);t[k]=[a*z%7 for a in t[k]]
  for i in range(n):
   if i!=k and t[i][j]:z=t[i][j];t[i]=[(a-z*b)%7 for a,b in zip(t[i],t[k])]
  p.append(j)
  if len(p)==n:break
 return p,d,t
def cut(A,p):return [[A[i][j] for j in p] for i in p]
def gramrank(A):
 p,_,_=p7(A);_,disc,_=p7(cut(A,p));return len(p),disc
def form(A):
 # Removing the three closed centers works over the rationals, not
 # necessarily mod seven. Verify all three are in the span explicitly.
 n=len(A);p=list(range(3,n));sub=cut(A,p);assert posdef(sub)
 den,J=inv(sub)
 def proj(u):
  up=[u[i] for i in p];r=[dot(row,up) for row in J]
  if any(dot([A[i][j] for j in p],r)!=den*u[i] for i in range(3)):return None
  return up,r
 for i in range(n):assert proj(A[i]) is not None
 return den,proj
def dots(v,n):return [(v>>i)&1 for i in range(n)]
def budgets(adj):
 n=len(adj)
 return [[(14 if i==j else 2)-(adj[i]>>j&1)-(adj[i]&adj[j]).bit_count() for j in range(n)] for i in range(n)]
def eligible(adj):
 n=len(adj);return all(not(adj[i]>>i&1) and all((adj[i]>>j&1)==(adj[j]>>i&1) for j in range(i)) for i in range(n)) and min(min(r) for r in budgets(adj))>=0
def augment(adj,vs,es):
 n=len(adj);t=adj.copy()+list(vs)
 for j,v in enumerate(vs):
  for i in bits(v):t[i]|=1<<(n+j)
 for (i,j),e in zip(combinations(range(len(vs)),2),es):
  if e:t[n+i]|=1<<(n+j);t[n+j]|=1<<(n+i)
 return t
EXAMPLES={
1:([8356338,2139098661,547608343114,21652,26889,4099,2147516421,17188323337,71940702225,262150,8421386,68736253970,65580,4304404500,275972620312,8589935681,137455734913,309305016321,17180000769,38689308673,275012657153,73287073793,146567872513,9346,34359822338,8657567746,17213554690,137708437506,2283798530,5372903426,275414794498,268435780,539500548,17217650692,8657305732,68736909316,34361837828,275016384516,138513891332],[1600,2096,104]),
2:([8356338,2139098661,547608343114,21652,26889,8195,2147516421,2684420105,172872433681,2097158,8421386,68736253970,18087948,4294967348,274907267096,68719477825,154635600001,43084152833,275146477569,279241031681,17188786177,8594129409,73050112001,274878972930,88066,2218786818,8624013314,137707520002,17314349058,35433480322,4831838466,33554628,1078468612,17249206276,8859484164,69256478980,34363967492,275012190468,137448144900],[2568,2368,1096])}
MARGINALS={1:[(0, 1), (1, 3), (1089, 1), (4225, 1), (513, 1), (8193, 1), (16385, 1), (2, 5), (9346, 1), (16642, 1), (18434, 1), (4, 3), (324, 1), (132, 1), (2308, 1), (8196, 1), (16388, 1), (8, 4), (104, 1), (2184, 1), (1288, 1), (520, 1), (16, 2), (2096, 1), (4176, 1), (528, 2), (1040, 1), (8208, 1), (32, 1), (160, 1), (288, 1), (544, 1), (9248, 1), (4128, 1), (8224, 1), (16416, 2), (64, 2), (192, 1), (1600, 1), (2112, 1), (10304, 1), (16448, 2), (128, 2), (896, 1), (17024, 1), (2176, 1), (8320, 1), (256, 1), (768, 1), (1280, 1), (4352, 2), (8448, 1), (2560, 1), (4608, 1), (25088, 1), (1024, 2), (3072, 1), (5120, 1), (17408, 1), (2048, 1), (6144, 2), (12288, 1), (20480, 1), (8192, 1)],
2:[(0, 3), (1, 2), (1089, 1), (129, 1), (513, 1), (4097, 2), (16385, 1), (2, 4), (130, 1), (258, 1), (17410, 1), (22530, 1), (4, 2), (196, 1), (260, 2), (2052, 1), (8196, 1), (16388, 1), (8, 2), (40, 2), (1096, 1), (136, 1), (264, 1), (2568, 1), (16, 3), (80, 1), (528, 1), (1552, 1), (2064, 1), (12304, 1), (96, 1), (2208, 1), (1312, 1), (544, 1), (4128, 2), (8224, 1), (16416, 2), (2368, 1), (576, 1), (2112, 1), (4160, 1), (8256, 1), (16448, 2), (128, 1), (384, 1), (4736, 1), (17024, 1), (3200, 1), (8320, 2), (768, 1), (17152, 1), (9472, 1), (4352, 2), (512, 1), (8704, 1), (1024, 3), (5120, 1), (9216, 1), (2048, 2), (6144, 1), (10240, 1), (24576, 1), (16384, 1)]}
def check_marg(k,adj,keys):
 # 84 outside C+Q, including the 24 further sites already used in the prefix.
 a=[u%32768 for u in adj[:15]];t=[u for u,c in MARGINALS[k] for _ in range(c)]
 assert len(t)==84 and all((m&31).bit_count()<=1 for m in t)
 assert all(sum(1 for m in t if m>>i&1 and m>>j&1)==v for i,row in enumerate(budgets(a)) for j,v in enumerate(row))
 give=Counter(t);use=Counter(m%32768 for m in adj[15:]);use.update(keys)
 assert not (use-give)
def run(k):
 adj,keys=EXAMPLES[k];n=39;assert eligible(adj);check_marg(k,adj,keys)
 pairs=list(combinations(range(5),2))
 for i in range(5):
  c=adj[i]&32767
  assert c==sum(1<<j for j in range(5) if (i-j)%5 in (1,4))+sum(1<<(5+j) for j,q in enumerate(pairs) if i in q)
 for i in range(3):
  assert adj[i]>>15==255<<(8*i)
  assert adj[i].bit_count()==14
 assert [(i,j) for i,j in combinations(range(5,15),2) if adj[i]>>j&1]==([(5,12)] if k==1 else [(5,13)])
 # The ordering of the singleton Q indices above is checked against the
 # actual chart; compare label pairs not diagram names if adapting.
 m=intmat(adj,-9,27,1);p=intmat(adj,11,44,-2)
 X=form(m);Y=form(p);G=intmat(adj,-1,3,4);r,d=gramrank(G);assert r==36
 def data(v):
  t=dots(v,n);u1=[1-9*z for z in t];u2=[11*z-2 for z in t];x=X[1](u1);y=Y[1](u2)
  if x is None or y is None:return None
  f=28*X[0]-dot(*x);h=42*Y[0]-dot(*y)
  if min(f,h)<0:return None
  return (v,x,y,f,h)
 menus=[]
 for key in keys:
  parts=[]
  for i in range(3):
   d=2-(key>>i&1)-(adj[i]&key).bit_count();assert 0<=d<=2
   parts.append([sum(1<<j for j in s) for s in combinations(range(15+8*i,23+8*i),d)])
  L=[]
  for a,b,c in product(*parts):
   v=key|a|b|c
   if not eligible(augment(adj,[v],[])):continue
   rec=data(v)
   if rec is not None:L.append(rec)
  menus.append(L)
 def sem3(ds,off):
  a,b,c=ds;p,q,r=off
  return a*b>=p*p and a*c>=q*q and b*c>=r*r and a*b*c+2*p*q*r>=a*r*r+b*q*q+c*p*p
 counts=Counter();leaves=[]
 for triple in product(*menus):
  vs=[v[0] for v in triple]
  for es in product(range(2),repeat=3):
   aug=augment(adj,vs,es)
   if not eligible(aug):continue
   counts['pair']+=1; x=[];y=[]
   for (a,b),e in zip(combinations(triple,2),es):
    x.append((1-9*e)*X[0]-dot(a[1][0],b[1][1]))
    y.append((11*e-2)*Y[0]-dot(a[2][0],b[2][1]))
   if not sem3([a[3] for a in triple],x) or not sem3([a[4] for a in triple],y):continue
   counts['real']+=1;R,D=gramrank(intmat(aug,-1,3,4))
   if R<38 or (R==38 and D in (1,2,4)):counts['rank38']+=1
   leaves.append((vs,es,R,D))
 print(k,'num_single_rows',list(map(len,menus)),'pair/real/rank38',*[counts[j] for j in ['pair','real','rank38']]);print(' real leaves',leaves)
 assert counts['real']==2 and counts['rank38']==0
 return leaves
if __name__=='__main__':
 for k in EXAMPLES:run(k)
