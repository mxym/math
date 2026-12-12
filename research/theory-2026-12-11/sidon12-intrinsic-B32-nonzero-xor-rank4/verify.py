from itertools import product
assert __debug__
N=2048
sg=lambda a,b:1-2*((a&b).bit_count()&1)
def rows(kind,ell,K,S0,Z0):
 r,b0=2,0
 assert kind=='E' and ell in (0,1)
 B=1<<r;l0=B if kind=='R' else 0;l1=0 if ell==0 else B if ell==1 else 2*B
 d=max(r,l0.bit_length(),l1.bit_length())+1;S=1<<d;hb=S>>1;n=N//S
 def q(x):
  a=sum((x>>i&1)*(x>>(i+1)&1) for i in range(0,r,2))
  if kind=='E':a+=(x>>(r-2)&1)+(x>>(r-1)&1)
  return (a+bool(x&l0)+bool(x&hb)*(b0+bool(x&l1)))%2
 def classify(x):return x//B,(0 if not x&(B-1) else 1+q(x&(B-1)))
 O={z:[i for i in range(S) if classify(i)==z] for z in sorted(set(map(classify,range(S))))}
 G=list(O);rep={k:O[k][0] for k in G}
 T={k:[sum(sg(rep[k],j) for j in O[l]) for l in G] for k in G}
 V=[]
 for k in G:
  x=rep[k]
  for b in (([0,8,-8] if not q(x) else [4,-4,12,-12]) if not (x&hb) else ([6,-2,-10] if not q(x) else [-6,2,10])):
   V.append((k,b))
 J=len(V)+4*len(G);L=len(V);D=len(G)
 zero=[0]*J
 def ind(k,g):return L+g*D+G.index(k)
 m=[];rhs=[]
 def ub(a,b):m.append(a);rhs.append(b)
 def eq(a,b):ub(a,b);ub([-v for v in a],-b)
 for k in G:
  f=rep[k];eq([int(z==k) for z,b in V]+[0]*(4*D),n-int(f==0))
  for power in range(1,5):
   a=[b**power if z==k else 0 for z,b in V]+[0]*(4*D)
   for j,b in zip(G,T[k]):
    if power==1:a[ind(j,0)]=-n*b
    if power==2:a[ind(j,1)]=-2*n*b
    if power==3:a[ind(j,0)]=-94*n*b;a[ind(j,2)]=-6*n*b
    if power==4:a[ind(j,1)]=-368*n*b;a[ind(j,3)]=-24*n*b
   cons=32 if power==2 else 3008 if power==4 else 0
   eq(a,n*cons-(32**power if f==0 else 0))
 for k in G:
  z=rep[k]
  a=zero[:];a[ind(k,0)]=10;a[ind(k,2)]=1;ub(a,10)
  a=zero[:];a[ind(k,1)]=60;a[ind(k,3)]=6;ub(a,496)
  for t in (0,1):
   a=zero[:];a[ind(k,t)]=1;ub(a,0 if z==0 and t==1 else 1)
  if z==0:
   a=zero[:];a[ind(k,3)]=1;ub(a,0)

 # Translate an actual g-pair to {0,g}; the rank normalization fixes both.
 zg=classify(hb);zo=classify(0)
 for k,g0 in ((zo,0),(zg,0),(zg,1)):
  a=zero[:];a[ind(k,g0)]=1;eq(a,1)
 for k in G:
  if k in (zo,zg):continue
  gk=classify(rep[k]^hb)
  assert len(O[gk])==len(O[k])
  a=zero[:];a[ind(k,0)]=a[ind(gk,0)]=1;ub(a,1)
  for t in (k,gk):
   a=zero[:];a[ind(k,0)]=a[ind(gk,0)]=1;a[ind(t,1)]=-1;ub(a,0)

 k_o=[sum((1-2*q(u))*sg(u,x) for u in range(hb,S)) for x in range(S)]
 assert set(k_o)<={-hb//2,0,hb//2}
 assert k_o.count(-hb//2)==k_o.count(hb//2)==4
 W=[x for x in range(S) if (x&(hb-1))<B]
 a=zero[:]
 for o in G:
  x=rep[o]; assert all((y in W)==(x in W) for y in O[o])
  if x in W and x not in (0,hb):a[ind(o,1)]=len(O[o])
 eq(a,K)
 for sign in (-1,1):
  a=zero[:]
  for o in G:
   x=rep[o];assert len({k_o[y] for y in O[o]})==1
   if x not in (0,hb) and k_o[x]==sign*(hb//2):a[ind(o,0)]=len(O[o])
  eq(a,(S0+sign*Z0)//2)
 a=zero[:];a[ind(zg,3)]=1;eq(a,20-2*K)
 return m,rhs,J


CERT={tuple(k):v for k,v in [[[0,0,1,-1],[933888,[[4,448],[9,7],[11,48384],[14,3360],[19,21],[21,4080],[23,1408],[24,360],[26,16],[29,3],[31,720],[33,768],[34,504],[36,48],[39,9],[40,98304],[60,983040],[71,294912],[76,98304]]]],[[0,1,0,0],[1474560,[[4,640],[9,10],[11,69120],[14,4800],[19,30],[21,3600],[23,960],[24,440],[29,5],[31,10800],[32,2880],[34,1320],[39,15],[40,49152],[60,491520],[70,491520],[71,491520],[76,122880]]]],[[0,1,2,0],[36175872,[[2,59392],[4,9152],[7,928],[9,143],[11,988416],[14,68640],[19,429],[20,42240],[22,24064],[24,384],[27,640],[29,48],[33,17280],[34,7488],[36,864],[39,144],[60,14254080],[70,5947392],[71,7569408],[74,21823488],[76,2334720]]]],[[0,2,2,-2],[5210112,[[2,1024],[4,1920],[7,16],[9,30],[11,207360],[14,14400],[19,90],[21,19920],[23,7072],[24,1672],[26,88],[29,13],[31,2160],[33,3744],[34,2136],[36,216],[39,39],[40,442368],[60,4669440],[65,2949120],[70,983040],[76,417792]]]],[[1,0,1,-1],[147456,[[4,128],[9,2],[11,13824],[14,960],[19,6],[24,128],[29,2],[31,13824],[34,960],[39,6],[41,720],[43,192],[44,88],[49,1],[51,2160],[52,576],[54,264],[59,3],[61,720],[62,192],[64,88],[69,1],[71,2160],[73,576],[74,264],[79,3],[139,98304],[144,24576]]]],[[1,1,0,0],[196608,[[4,128],[9,2],[11,13824],[14,960],[19,6],[24,128],[29,2],[31,13824],[34,960],[39,6],[41,720],[43,192],[44,88],[49,1],[51,2160],[52,576],[54,264],[59,3],[61,720],[62,192],[64,88],[69,1],[71,2160],[73,576],[74,264],[79,3],[139,98304],[144,24576]]]],[[1,1,2,0],[294912,[[4,128],[9,2],[11,13824],[14,960],[19,6],[24,128],[29,2],[31,13824],[34,960],[39,6],[41,720],[43,192],[44,88],[49,1],[51,2160],[52,576],[54,264],[59,3],[61,720],[62,192],[64,88],[69,1],[71,2160],[73,576],[74,264],[79,3],[138,98304],[139,98304],[142,98304],[144,24576]]]],[[1,2,2,-2],[147456,[[4,128],[9,2],[11,13824],[14,960],[19,6],[24,128],[29,2],[31,13824],[34,960],[39,6],[41,720],[43,192],[44,88],[49,1],[51,2160],[52,576],[54,264],[59,3],[61,720],[62,192],[64,88],[69,1],[71,2160],[73,576],[74,264],[79,3],[138,98304],[139,98304],[144,24576]]]]]}

def support_counts():
 R=[]
 for k in range(4):
  for s in range(5):
   if s*(s-1)//2>k:continue
   for z in range(-s,s+1,2):
    if (z-2-k)%3==0 and 110-8*k>=90+2*s+4*z:R.append((k,s,z))
 assert R==[(0,1,-1),(1,0,0),(1,2,0),(2,2,-2)]
 return R
def check_orbits(ell):
 S=1<<(3+ell);Q=lambda u:int(bool(u&3))
 G=[];P=[]
 for a,b in product(range(1,4),repeat=2):
  if a==b:continue
  F=[0,a,b,a^b]
  g=tuple((u&~3)|F[u&3] for u in range(S))
  p=tuple(next(v for v in range(S) if all(sg(v,g[1<<j])==sg(u,1<<j) for j in range(3+ell))) for u in range(S))
  assert all(sg(p[y],g[x])==sg(y,x) for x in range(S) for y in range(S))
  assert all(Q(g[x])==Q(x)==Q(p[x]) and (g[x]&~3)==x&~3==(p[x]&~3) for x in range(S))
  G.append(g);P.append(p)
 assert len(set(G))==len(set(P))==6
 for H in (G,P):
  for x in range(S):
   assert {g[x] for g in H}=={y for y in range(S) if x>>2==y>>2 and Q(x)==Q(y)}
if __name__=='__main__':
 C=support_counts()
 assert set(CERT)=={(ell,*q) for ell in (0,1) for q in C}
 for ell in (0,1):
  check_orbits(ell)
  for k,s,z in C:
   a,b,n=rows('E',ell,k,s,z)
   gap,w=CERT[ell,k,s,z]
   assert gap>0 and len({j for j,w in w})==len(w)
   col=[0]*n;bound=0
   for i,m in w:
    assert type(i) is type(m) is int and 0<=i<len(b) and m>0
    bound+=b[i]*m
    for j,x in enumerate(a[i]):col[j]+=m*x
   assert min(col)>=0 and bound==-gap
   print("INTRINSIC_B32_RANK2_E_EPS1",ell,k,s,z,len(b),n,len(w),gap,flush=True)
 print("INTRINSIC_B32_RANK2_E_EPS1_COMPLETE",len(CERT),flush=True)
