import itertools as I, random,sys,struct
d=int(sys.argv[1]);form=int(sys.argv[2]);rootmode=int(sys.argv[3])if len(sys.argv)>3 else 0
assert d in (0,2,4,6) and form in(1,3)
rg=random.Random(731+d); Cx=[0,12,24,2,14,26]; Cxsorted=sorted(Cx); X=set(Cx); Y=[set()for _ in range(8)]
# Intended matched open pairs: (d,d+1), ... . Three edge-disjoint 2-factors
# of K8 minus the four fixed pairs supply shared physical sites.
rot=[[tuple(sorted((7,k)))]+[tuple(sorted(((k-j)%7,(k+j)%7)))for j in range(1,4)]for k in range(7)]
lab={a:i for i,a in enumerate(sum((list(e)for e in rot[0]),[]))};factors=[[(lab[a],lab[b])for a,b in r]for r in rot]
for j in range(d):Y[j].add(Cx[j])
solo=[]
for s in range(3):
 sits=sorted(set(range(12*s,12*s+12))-X);need=[2-len(set(Y[j])&set(range(12*s,12*s+12)))for j in range(8)]
 edges=factors[2*s+1]+factors[2*s+2];extra=sum(2-j for j in need)
 for delset in I.combinations(range(8),2+extra):
  shared=[e for k,e in enumerate(edges)if k not in delset];c=need[:]
  for a,b in shared:c[a]-=1;c[b]-=1
  if min(c)>=0:break
 else:raise AssertionError
 tags=shared+[(j,)for j,b in enumerate(c)for _ in range(b)]
 for it in range(10000):
  rg.shuffle(sits);tmp=[set(z)for z in Y]
  for w,tt in zip(sits,tags):
   for j in tt:tmp[j].add(w)
  if all(not any((u^1)in row for u in row)for row in tmp):break
 else:raise AssertionError
 Y=tmp;solo.extend((w,tt[0])for w,tt in zip(sits,tags)if len(tt)==1)
assert all(len(y)==6 for y in Y)
W=[set()for _ in range(36)]
def edge(a,b):W[a].add(b);W[b].add(a)
for j in range(d,6,2):edge(Cx[j],Cx[j+1])
for it in range(100000):
 rg.shuffle(solo);z=0;ok=True
 for j,w in enumerate(Cx):
  q=3-(j>=d);ys=[a[1]for a in solo[z:z+q]];z+=q
  if len(set(ys))!=q or(j<d and j in ys):ok=False;break
 if ok:break
else:raise AssertionError
z=0
for j,w in enumerate(Cx):
 q=3-(j>=d)
 for u,v in solo[z:z+q]:edge(w,u)
 z+=q
for i in range(36):assert 2-int(i in X)-len(W[i]&X)==sum(i in y for y in Y)
for y in Y:
 assert all(int(i in y)+len(W[i]&y)<2 for i in X)
for i,y in enumerate(Y):
 for j,z in enumerate(Y[:i]):
  e=(i>=d and j==(i^1));assert len(y&z)<=1-e
C=[Cxsorted]+[sorted(y)for y in Y];N=len(C)

# Build nine old-pairing equations plus the hypothetical all-off-pivot
# footprint; choose a row basis avoiding enough points of C_x.
P=[[4-int(i in row)for i in range(36)]for row in C];P.append([4]*36)
def inverse(mat):
 n=len(mat);a=[r[:]+[int(i==j)for j in range(n)]for i,r in enumerate(mat)]
 for j in range(n):
  i=next((i for i in range(j,n)if a[i][j]%7),None)
  if i==None:return None
  a[i],a[j]=a[j],a[i];iv=pow(a[j][j],-1,7);a[j]=[v*iv%7 for v in a[j]]
  for i in range(n):
   if i==j:continue
   t=a[i][j];a[i]=[(x-t*y)%7 for x,y in zip(a[i],a[j])]
 return [r[n:]for r in a]
def pivots(p,order=None):
 a=[r[:]for r in p];u=0;I=[]
 for j in (range(36)if order is None else order):
  i=next((i for i in range(u,len(a))if a[i][j]%7),None)
  if i is None:continue
  a[u],a[i]=a[i],a[u];t=pow(a[u][j],-1,7);a[u]=[(v*t)%7 for v in a[u]]
  for i in range(u+1,len(a)):
   t=a[i][j];a[i]=[(x-t*y)%7 for x,y in zip(a[i],a[u])]
  I.append(j);u+=1
  if u==len(p):return I
 raise AssertionError
def solve(p,indices,b):
 inv=inverse([[r[i]for i in indices]for r in p]);assert inv;v=[0]*36
 for i,row in zip(indices,inv):v[i]=sum(x*y for x,y in zip(row,b))%7
 assert all(sum(x*y for x,y in zip(row,v))%7==a%7 for row,a in zip(p,b));return v
order=list(range(36));M=['unused']
for tr in range(100):
 rg.shuffle(order);J=pivots(P,order);avoid=set(J); cand=[]
 p=[[(i,j)for i,j in I.combinations(set(range(k,k+12))-avoid,2)if i^1!=j]for k in [0,12,24]]
 for ta,tb,tc in I.product(*p):
  row=tuple(sorted(ta+tb+tc));z=set(row)
  if len(z&X)!=2 or any(len(z&y)>2 for y in Y):continue
  newP=P[:-1]+[[4-int(i in z)for i in range(36)]]
  try:j=pivots(newP)
  except AssertionError:continue
  cand.append((row,solve(newP,j,[4]*9+[0])))
  if len(cand)==51:break
 if len(cand)==51:break
else:raise AssertionError
def ed(i,j):return i!=j and (min(i,j)==0 or(min(i,j)-1>=d and ((i-1)^(j-1))==1))
# Residual zero for every planted row. Pairings of all 51 next rows to the
# same nine-point star are fixed to 4 (nonedge), with old diagonal zero.
num=int(sys.argv[4]);assert num in (50,51)
raw=struct.pack('<I',9+num)+bytes(int(j in w)for w in W for j in range(36));y0=[]
for i,row in enumerate(C):
 rhs=[4-int(ed(i,j))if i!=j else 0 for j in range(9)]+[4]
 v=solve(P,J,rhs);raw+=bytes(row+v+[4*sum(v)%7,0]);y0.append(v)
for z,v in cand[:num]:
 assert all((4*sum(t)-sum(t[i]for i in z))%7==4 for t in y0)
 raw+=bytes(list(z)+v+[4*sum(v)%7,0])
raw+=struct.pack('<qi',1,form)+struct.pack('<'+'q'*(38*(9+num)),*sum(([0]*37+[3]for _ in range(9+num)),[]))
sys.stdout.buffer.write(raw)
