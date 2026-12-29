"""Literal 40 odd-site star enumeration. No optimization and no symmetry quotient."""
from itertools import combinations,combinations_with_replacement,product,permutations
from collections import Counter
from functools import lru_cache
PROFILES=('01212102210211212111022102212111','10121211121120121220111211121220')
T,B,Z,W=32,33,34,35;P=tuple(range(36,41));I=tuple(range(5))
def corners(s):return tuple(1-2*((s>>i)&1)for i in I)
def word(s):return 31 if s==W else s
class Domain:
 def __init__(self,ntext):
  n=self.n=list(map(int,ntext))+[3,6,45,1,1,1,1,1,1]
  O=self.O=tuple(i for i in range(32)if n[i])+(W,)
  D=self.D=O+(T,B,Z)+P
  x=self.x={s:(corners(word(s)) if s in O else tuple(2*(s==36+i)for i in I)) for s in D}
  z=self.z={s:(1 if s==W else 2 if s==T else -2 if s==B else -1 if s<32 else 0)for s in D}
  self.F=[];self.G=[]
  for j in I:
   for g in range(32):
    if g>>j&1:continue
    val={v:sum(corners(g)[i]*x[v][i]for i in I if i!=j)//2 for v in D}
    S=tuple(v for v in O if val[v]==2)
    if sum(n[v]for v in S)==3:self.F.append((S,val))
  for s in O:
   if s!=W and n[s]==2:
    self.G.append((s,{v:(z[v]-sum(a*b for a,b in zip(x[v],x[s])))//2 for v in D}))
  def nn(i,j):
   return i==j==T or {i,j}=={W,T} or (i in O and j in O and (word(i)^word(j)).bit_count()<=1) or any(f[i]+f[j]>=3 for _,f in self.F)
  mate=self.mate=set(); edge=self.edge=set()
  for row in combinations_with_replacement(D,3):
   if any(m>n[v]for v,m in Counter(row).items()) or any(nn(a,b)for a,b in combinations(row,2)):continue
   h=[sum(x[v][i]for v in row)for i in I];u=sum(z[v]for v in row)
   if any(abs(a)+abs(b)>2 for a,b in combinations(h,2)) or any(u+abs(a)>2 or u-abs(a)<-4 for a in h):continue
   for a,b,c in permutations(row):mate.add((a,b,c));edge.add((a,b))
 def stars(self,v):
  n,x,z,O=self.n,self.x,self.z,self.O;vword=word(v)
  # Lists of actually present odd types admissible as neighbors with each agreement subset.
  roles={}
  for A in range(32):
   roles[A]=tuple(u for u in O if word(u)==(vword^31^A)and (v,u)in self.edge)
  lim={A:sum(n[j]for j in roles[A])for A in roles}
  pair={A:sum(1<<k for k,(i,j)in enumerate(combinations(I,2))if (A>>i)&(A>>j)&1)for A in range(32)}
  H=[A for A in range(32)if lim[A] and A.bit_count()>=2];assert all(A.bit_count()<=3 for A in H)
  def big(l,mask,used,hit,counts):
   if l==len(H):yield used,hit,counts;return
   A=H[l]
   yield from big(l+1,mask,used,hit,counts)
   if not (mask&pair[A]):
    yield from big(l+1,mask|pair[A],used+1,tuple(k+(A>>i&1)for i,k in enumerate(hit)),counts+((A,1),))
  @lru_cache(None)
  def assign(A,m):
   return tuple(tuple(zip(roles[A],ks))for ks in product(*(range(n[u]+1)for u in roles[A]))if sum(ks)==m)
  def feasible(nei):
   # Literally pair all 14 neighbors. Duplicate role labels are distinct places.
   if len(nei)!=14:raise AssertionError
   nb=[sum(1<<k for k,vv in enumerate(nei)if h!=k and (v,w,vv)in self.mate)for h,w in enumerate(nei)]
   @lru_cache(None)
   def match(mask):
    if not mask:return True
    i=min((j for j in range(14)if 1<<j&mask),key=lambda j:(nb[j]&mask).bit_count())
    p=nb[i]&mask
    while p:
     b=p&-p;p^=b
     if match(mask^(1<<i)^b):return True
    return False
   return match(16383)
  for M in range(32):
   private=[36+i for i in I if M>>i&1]
   if any((v,u)not in self.edge for u in private):continue
   pos=M&~vword&31
   if pos.bit_count()>1:continue
   usedmask=sum(1<<k for k,(i,j)in enumerate(combinations(I,2))if (pos>>i|pos>>j)&1)
   for nh,hit,hh in big(0,usedmask,0,(0,)*5,()):
    for d in range(nh+(nh%2),15-len(private),2):
     one=tuple(d//2-2-x[v][i]*(M>>i&1)-hit[i]for i in I)
     if any(a<0 or a>lim[1<<i]for i,a in enumerate(one)):continue
     a0=d-nh-sum(one)
     if a0<0 or a0>lim[0]or(pos and not a0):continue
     pc=hh+tuple((1<<i,a)for i,a in enumerate(one)if a)+((0,a0),)
     for chosen in product(*(assign(A,m)for A,m in pc)):
      Hs={u:y for cell in chosen for u,y in cell if y}
      for rt in range(1 if v==W else 3):
       b=rt+Hs.get(W,0)+(6 if v==W else 2)-d//2
       zz=14-d-len(private)-rt-b
       if not 0<=b<=6 or not 0<=zz<=45:continue
       if any(k and (v,u)not in self.edge for k,u in((rt,T),(b,B),(zz,Z))):continue
       nei=[u for u,y in Hs.items()for _ in range(y)]+private+[T]*rt+[B]*b+[Z]*zz
       if feasible(nei):yield M,rt,b,zz,Hs
