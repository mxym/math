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
P=[[4-int(i in row)for i in range(36)]for row in C]
def solve(b):
 a=[r[:]+[z]for r,z in zip(P,b)];u=0;piv=[]
 for j in range(36):
  g=next((k for k in range(u,N)if a[k][j]%7),None)
  if g is None:continue
  a[u],a[g]=a[g],a[u];f=pow(a[u][j],-1,7);a[u]=[z*f%7 for z in a[u]]
  for k in range(N):
   if k!=u:
    s=a[k][j];a[k]=[(x-s*y)%7 for x,y in zip(a[k],a[u])]
  piv.append(j);u+=1
  if u==N:break
 assert u==N;v=[0]*36
 for i,j in enumerate(piv):v[j]=a[i][-1]
 assert all(sum(x*y for x,y in zip(r,v))%7==b[i]%7 for i,r in enumerate(P));return v
D=lambda u,v:(u[0]*v[0]+u[1]*v[1]+form*u[2]*v[2])%7
rad=next(v for v in I.product(range(7),repeat=3)if any(v) and not D(v,v));case=int(sys.argv[4])
center=[(0,0,0),(1,0,0),tuple(3*t%7 for t in rad),next(v for v in I.product(range(7),repeat=3)if D(rad,v) and not D(v,v)),next(v for v in I.product(range(7),repeat=3)if not D(rad,v) and D(v,v))][rootmode]
rr=[center]+[tuple(rg.randrange(7) for _ in range(3)) for _ in range(7)]
rr.append(tuple((3*center[k]-sum(p[k]for p in rr[1:]))%7 for k in range(3)))
def e(i,j):return (i!=j and (min(i,j)==0 or(min(i,j)-1>=d and((i-1)^(j-1))==1)))
raw=struct.pack('<I',N)+bytes(int(j in w)for w in W for j in range(36))
for i,row in enumerate(C):
 gi=[(4-int(e(i,j)) if i!=j else 0)-D(rr[i],rr[j])for j in range(N)];v=solve(gi);raw+=bytes(row+v+[4*sum(v)%7,D(rr[i],rr[i])])
raw+=struct.pack('<qi',1,form)+struct.pack('<'+'q'*(38*N),*sum(([0]*37+[3]for _ in range(N)),[]))
raw+=bytes(D(rad,v)if case else 0 for v in rr)
sys.stdout.buffer.write(raw)
