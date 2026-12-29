"""Independent standard-library verification of the exceptional eight-pin, six-population leaf."""
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement,permutations,product
from collections import Counter
from functools import reduce
from math import gcd,lcm
from pathlib import Path
import json,sys
def inv(A):
 x=[[F(v)for v in a]+[F(i==j)for j in range(len(A))]for i,a in enumerate(A)]
 for i in range(len(A)):
  j=next((j for j in range(i,len(A))if x[j][i]),-1)
  if j<0:return
  x[i],x[j]=x[j],x[i];d=x[i][i];x[i]=[v/d for v in x[i]]
  for j,r in enumerate(x):
   if j!=i and r[i]:x[j]=[v-r[i]*w for v,w in zip(r,x[i])]
 return [v[len(A):]for v in x]
def idxmask(t):return sum(1<<x for x in t)
def bit(b,i):return (b>>i)&1
def reduceQ(A):
 d=reduce(lcm,[x.denominator for r in A for x in r],1);return d,[[int(d*x)for x in r]for r in A]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
# The sign ordering fixes labels only and need not be an automorphism of a graph.
signs=[10,6,9,5,14,8,4,13,3,12,1,7,11,2]
assert set(signs)==set(range(1,15))
pres=[7,6,5,4]
pins=[0]*8
for j,v in enumerate(signs):
 for g in range(4):pins[pres[g] if bit(v,g) else 7-pres[g]]|=1<<j
def adj(i,j):return int(i!=j and i+j==7)
def projection():
 M=[[22 if i==j else -5 if (s^t).bit_count()==3 else 4 for j,t in enumerate(signs)]for i,s in enumerate(signs)]
 D,X=reduceQ(inv([r[:11]for r in M[:11]]))
 for i,j in product(range(14),repeat=2):assert dot([dot(r,M[i][:11])for r in X],M[j][:11])==D*M[i][j]
 # From all 2^11 basis memberships, not a native-rank census.
 mr=[]
 for b in range(1<<11):
  w=[9*bit(b,i)-2 for i in range(11)];y=[dot(r,w)for r in X];sg=[dot(y,M[j][:11])+2*D for j in range(11,14)];en=dot(w,y)
  if en>28*D or any(x not in (0,9*D)for x in sg):continue
  b|=sum((x==9*D)<<(11+i)for i,x in enumerate(sg));cap=99 if en<=D else min(99,27*D//(en-D));mr.append((b,0,cap))
 caps={b:h for b,l,h in mr};assert len(caps)==440
 tags=[(1<<i)|(1<<j)for i,j in combinations(range(14),2)if M[i][j]==-5 and any(bit(b,i)*bit(b,j)for b in pins)]
 assert len(tags)==24
 w=lambda b:[9*bit(b,i)-2 for i in range(11)]
 # Project simultaneously into the 11 native and eight pin directions.
 G=[r[:11]+[w(b)[i]for b in pins]for i,r in enumerate(M[:11])]+[w(b)+[28 if i==j else 1-9*adj(i,j)for j in range(8)]for i,b in enumerate(pins)]
 I=[];U=[]
 for i in range(19):
  J=I+[i];v=inv([[G[q][h]for h in J]for q in J])
  if v is not None:I=J;U=v
 D,X=reduceQ(U);roles=[];cs=[];mat=[];Z=[]
 for b,l,h in mr:
  if any(b&t==t for t in tags):continue
  for a in range(255,-1,-1):
   if any((b & q)and bit(a,i)for i,q in enumerate(pins)):continue
   raw=w(b)+[1-9*bit(a,i)for i in range(8)];c=[raw[i]for i in I];t=[dot(z,c)for z in X]
   if any(dot(t,[G[i][j]for j in I])!=D*raw[i]for i in range(19)if i not in I):continue
   zz=28*D-dot(t,c)
   if zz<0:continue
   roles.append((b,a));cs.append(c);mat.append(t);Z.append(zz)
 assert len(roles)==367
 Em=[set()for _ in roles]
 for i,(b,a)in enumerate(roles):
  for j,(c,f)in enumerate(roles[:i+1]):
   if not (b&c)and (dot(mat[i],cs[j])+8*D)**2<=Z[i]*Z[j]:Em[i].add(j);Em[j].add(i)
 assert sum(map(len,Em))==102221
 return caps,M,roles,Em
def pop(caps,M,roles):
 available=set(b for b,a in roles);ms=[b for b in caps if b in available];ns=len(ms);assert ns==49
 eq=[0];rhs=[99]
 for i in range(11):
  eq.append(1<<i);rhs.append(22)
  for j in range(i):eq.append((1<<i)|(1<<j));rhs.append(1 if M[i][j]==-5 else 8)
 A=[[F(b&e==e)for b in ms]+[F(r-sum(b&e==e for b in pins))]for e,r in zip(eq,rhs)]
 piv=[];s=0
 for j in range(ns):
  k=next((i for i in range(s,len(A))if A[i][j]),None)
  if k is None:continue
  A[s],A[k]=A[k],A[s];d=A[s][j];A[s]=[v/d for v in A[s]]
  for h,r in enumerate(A):
   if h!=s and r[j]:A[h]=[v-r[j]*u for v,u in zip(r,A[s])]
  piv.append(j);s+=1
 assert s==40 and all(not any(r)for r in A[s:])
 free=[i for i in range(ns)if i not in piv];nc=len(free)
 V=[[F(i==j)for j in free]+[F(0)]for i in range(ns)]
 for i,q in enumerate(piv):V[q]=[-A[i][j]for j in free]+[A[i][-1]]
 den,V=reduceQ(V);bounds=[(0,caps[ms[q]]*den,row)for q,row in enumerate(V)]
 for tri in combinations(range(14),3):
  if not all(M[i][j]==4 for i,j in combinations(tri,2)):continue
  t=idxmask(tri);g=sum(b&t==t for b in pins);sub=[r for b,r in zip(ms,V)if b&t==t]
  Z=[sum(v)for v in zip(*sub)]if sub else [0]*(nc+1)
  bounds.append(((3-g)*den,(4-g)*den,Z))
 # Exact integer box propagation: subtract start and bound all other signed coefficients.
 lo=[0]*nc;hi=[caps[ms[q]]for q in free]
 def ceil(a,b):return -((-a)//b)
 def trim(lo,hi):
  for rep in range(20):
   change=False
   for l,h,vs in bounds:
    low=[min(a*x,a*y)for a,x,y in zip(vs,lo,hi)];upp=[max(a*x,a*y)for a,x,y in zip(vs,lo,hi)];sl=sum(low)+vs[-1];su=sum(upp)+vs[-1]
    if sl>h or su<l:return False
    for i,c in enumerate(vs[:-1]):
     if not c:continue
     l0=l-su+upp[i];h0=h-sl+low[i];a,b=(ceil(l0,c),h0//c)if c>0 else (ceil(h0,c),l0//c);x=max(a,lo[i]);y=min(b,hi[i])
     if x>y:return False
     if (x,y)!=(lo[i],hi[i]):change=True;lo[i]=x;hi[i]=y
   if not change:break
  return True
 out=[]
 def walk(lo,hi):
  if not trim(lo,hi):return
  pos=[(b-a,i)for i,(a,b)in enumerate(zip(lo,hi))if a!=b]
  if not pos:
   r=[z[-1]+dot(z[:-1],lo)for z in V]
   if all(x%den==0 for x in r):out.append(tuple(x//den for x in r))
   return
  _,i=min(pos)
  for t in range(lo[i],hi[i]+1):
   a=lo.copy();b=hi.copy();a[i]=b[i]=t;walk(a,b)
 walk(lo,hi);assert len(out)==6
 return ms,set(out)
def tri(ms,pop0,roles,Em,deep):
 mm=pins+[m for m,c in zip(ms,pop0)if c];ww=[1]*8+[c for c in pop0 if c]
 ix={m:i for i,m in enumerate(mm)};rg=[[j for j,(b,a)in enumerate(roles)if b==m]for m in mm]
 def allowed(i,j):
  if i==j and ww[i]<=1 or mm[i]&mm[j]:return False
  if i<8:
   if j<8:return adj(i,j)
   return any(bit(roles[r][1],i)for r in rg[j])
  if j<8:return allowed(j,i)
  return any(Em[r].intersection(rg[j]) for r in rg[i])
 n=len(mm);A=[[allowed(i,j)for j in range(n)]for i in range(n)];rt=[];qs={}
 def new(key,rr):qs[key]=len(rt);rt.append(rr)
 for i,m in enumerate(mm):
  new((i,-1),7*ww[i])
  for j in range(11):new((i,j),4*(1-bit(m,j))*ww[i])
 for i,j in combinations(range(8),2):
  if A[i][j]:new(('p',i,j),1)
 eq=len(rt)
 if deep:
  for i in range(n):
   for j in range(i,n):
    if not A[i][j]:continue
    a,b=ww[i],ww[j];u=a*b if i!=j else a*(a-1)//2
    if i!=j:
     for s,t in [(a,b),(b,a)]:
      def ok(h):q,r=divmod(h,t);return t*q*(q-1)//2+r*q<=s*(s-1)
      u=min(u,max(h for h in range(s*t+1)if ok(h)))
    new(('u',i,j),u)
 trip=[];cols=[]
 for t in combinations_with_replacement(range(n),3):
  if any(t.count(i)>ww[i]for i in t)or not all(A[i][j]for i,j in combinations(t,2)):continue
  i,j,l=t
  if j<8<=l and not any(bit(roles[z][1],i)*bit(roles[z][1],j)for z in rg[l]):continue
  trip.append(t);c=Counter()
  for a,i in enumerate(t):
   c[qs[i,-1]]+=1
   for d,j in enumerate(t):
    if a!=d:
     for k in range(11):
      if bit(mm[j],k):c[qs[i,k]]+=1
  for i,j in combinations(t,2):
   if i<8 and j<8:c[qs['p',i,j]]+=1
   if deep:c[qs['u',i,j]]+=1
  cols.append(c)
 return ww,rt,eq,trip,cols
def verify(dir):
 files=lambda t:(dir/t).read_text().splitlines()
 caps,M,roles,Em=projection();ms,out=pop(caps,M,roles);table=[tuple(map(int,ln.split()))for ln in files('populations.tsv')];assert tuple(ms)==table[0]and len(table)==7 and out==set(table[1:])
 closed=set()
 for fn in ['triangles.jsonl','walk-a.jsonl','walk-b.jsonl']:
  for line in files(fn):
   o=json.loads(line);iv=o[0];deep=o[1]if fn=='triangles.jsonl' else True;cnt=table[iv+1];ww,B,eq,tri0,cols=tri(ms,cnt,roles,Em,deep);raw=o[2]if fn=='triangles.jsonl' else o[1];Y=dict(raw);assert len(Y)==len(raw)and all(0<=i<len(B)and (i<eq or w>=0) for i,w in Y.items());cost=[sum(Y.get(i,0)*x for i,x in c.items())for c in cols];rhs=sum(B[i]*v for i,v in Y.items())
   if fn!='triangles.jsonl':
    for _,(a,h),v in o[2]:
     assert v>0 and len(a)==len(h)==len(ww);z=[2*x+1+s for x,s in zip(h,a)];rhs+=v*(2*dot(ww,a)**2+sum(w*(b*(b+1)+12*g*g)for w,b,g in zip(ww,h,a)))
     for j,t in enumerate(tri0):cost[j]+=v*sum(z[t[i]]*a[t[l]]for i,l in permutations(range(3),2))
   gap=231*min(cost)-rhs;assert iv not in closed and gap==o[-1]and gap>0;closed.add(iv);print('population',iv,len(tri0),gap)
 assert closed==set(range(6));print('PASS full eight-pin terminal, six exact integer populations')
if __name__=='__main__':verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent)
