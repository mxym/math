from itertools import combinations,permutations,product
from collections import Counter
def bits(a):return (i for i in range(a.bit_length())if a>>i&1)
cols=(43,86,89,101,149,172,178,202)
G=[sum(1<<(8+j)for j,c in enumerate(cols)if c>>i&1)for i in range(8)]+list(cols)
S=[]
for a,b in product(range(256),repeat=2):
 if a.bit_count()!=4 or b.bit_count()!=4:continue
 q=a|b<<8
 if q>(q^65535):continue
 d=[(g&(q if q>>v&1 else q^65535)).bit_count()for v,g in enumerate(G)]
 if 4 not in d and sum(d[i]for i in bits(a))>=11:S.append((a^255)|b<<8)
assert len(S)==9
V=[[1-2*(s>>i&1)for i in range(16)]for s in S]
sg=[1]*8+[-1]*8
TT=[(sum(1<<j for j in range(16)if v[j]*s!=sg[j]),[x*s for x in v])for v in V for s in (1,-1)]
def pats():
 for i in range(8):
  for j in range(8,16):yield (1<<i|1<<j,0)
 for x,y in combinations(range(8),2):
  J=[j for j in range(8,16)if G[x]&G[y]>>0 &1<<j]
  for u,v in combinations(J,2):
   a=1<<x|1<<y|1<<u|1<<v
   for z in range(8):
    for h in range(8,16):
     b=1<<z|1<<h
     if not a&b and not (G[z]|G[h])&a:yield a,b
T=sorted(pats());S1=[(a,b)for a,b in T if not b];S2=[(a,b)for a,b in T if b];hmask=set(k for k,v in TT)
def test(ts):
 root=sg;fs=[sg]+[[s*(int(a>>i&1)-int(b>>i&1))for i,s in enumerate(sg)]for a,b in ts]
 su=[sum(col)for col in zip(*fs)]
 if any(q%2 for q in su):return False
 w=[[v//2-x-y for v,x,y in zip(su,fs[i],fs[j])]for i,j in combinations(range(5),2)]
 for v in w:
  if max(map(abs,v))>1:return False
  deg=[sum(x for i,x in enumerate(v)if nb>>i&1)for nb in G]
  for i,x in enumerate(v):
   pos=sum(v[k]==1 for k in bits(G[i]));neg=sum(v[k]==-1 for k in bits(G[i]))
   if (x==1 and (pos or neg>4))or(x==-1 and (neg or pos>4))or(x==0 and max(pos,neg)>3):return False
  z=sum(a*b for a,b in zip(v,sg))
  if abs(z)==8:
   loc=sum(1<<j for j,x in enumerate(v)if x)
   if loc not in hmask:return False
 return True

L=[]
for Epair in combinations(S2,2):
 am=sum((a|b).bit_count()for a,b in Epair); union=Epair[0][0]|Epair[0][1]|Epair[1][0]|Epair[1][1]
 if union.bit_count()!=am:continue
 for Spair in combinations([h for h in S1 if not (h[0]|h[1])&union],2):
  ts=Epair+Spair
  if (sum(((a|b).bit_count())for a,b in ts)!=16 or (ts[0][0]|ts[0][1]|ts[1][0]|ts[1][1]|ts[2][0]|ts[3][0])!=65535):continue
  L.append(ts)
assert len(L)==376
loc=[(0,ts)for ts in L if test(ts)]
print('uniform twofold-site root choices',len(L),'->',len(loc));assert len(loc)==4
E=lambda i,j:(abs(j-i)in(1,4))
def make():
 P=[]
 for i,j in combinations(range(5),2):
  e=E(i,j)
  for s in [1,-1]:
   v=[0]*5;v[i]=v[j]=s;P += [v.copy() for _ in range(1+int(e))];v[j]=-s
   if e:P.append(v.copy())
 return [tuple(v+[sum(v)//2-v[i]-v[j]for i,j in combinations(range(5),2)])for v in P]
P=make();n=len(P); assert n==40
def sub(M):return [i for i in range(n)if M>>i&1]
def bsum(q):return sum(1<<i for i in q)
ally=[bsum(i for i,v in enumerate(P)if any(a*b>0 for a,b in zip(v,w)))for w in P]

def boards(root):
 m=bsum(i for i,v in enumerate(P)if v[root]);seen=set()
 for tr,T in loc:
  if tr:continue
  for J in permutations([i for i in range(5)if i!=root]):
   if any(bool(b)!=E(root,j)for j,(_,b)in zip(J,T)):continue
   Z=[]
   for k,s in enumerate(sg):
    v=[0]*5;v[root]=s
    for j,(a,b)in zip(J,T):v[j]=s*((a>>k&1)-(b>>k&1))
    Z.append(tuple(v))
   def rec(j,used,I):
    if j==16:
     A=[0]*n
     for t,i in enumerate(I):
      A[i]=bsum(I[k]for k in bits(G[t]))
      if ally[i]&A[i]:return
     seen.add(tuple(A));return
    for i,v in enumerate(P):
     if v[:5]==Z[j] and not (used>>i&1):rec(j+1,used|1<<i,I+[i])
   rec(0,0,[])
 return m,sorted(seen)
S=[boards(j)for j in range(5)]
print('boards', [len(L)for _,L in S],flush=True)
def check(A,forb):
 for i in range(n):
  for j in range(i):
   if (A[i]&A[j]).bit_count()>2-(A[i]>>j&1):return False
 return True
count=Counter();full=[]
def visit(j,A,forb):
 count[j]+=1
 if j==len(S):
  full.append((tuple(A),tuple(forb)));return
 m,L=S[j]
 for B in L:
  if any(B[i]&forb[i]or A[i]&m&~B[i]for i in sub(m)):continue
  C=[a|b for a,b in zip(A,B)]
  if not check(C,forb):continue
  F=list(forb)
  for i in sub(m):F[i]|=m&~B[i]
  visit(j+1,C,F)
visit(0,[0]*n,ally)
print('states',count, 'survivors',len(full),flush=True)
assert not full and [count[j]for j in range(4)]==[1,32,1024,0] and [len(L)for m,L in S]==[32]*5

# The other possible overlap has two fourfold stations on roots 0123.
F=[[1,1,1,1,0],[-1,-1,-1,-1,0]]
for i,j in combinations(range(5),2):
 e=int(i<2) if j==4 else int((i,j)!=(0,1))
 for sign in (1,-1):
  a=[0]*5;a[i]=a[j]=sign;F += [a.copy() for _ in range(1+e-int(j<4))]
  a[j]=-sign
  if e:F.append(a)
def prof(a):return list(a)+[sum(a)//2-a[i]-a[j]for i,j in combinations(range(5),2)]
A=[prof(a)for a in F];Z=[b for b in A if all(c*d<=0 for c,d in zip(A[0],b))]
assert len(A)==38 and len(Z)==8
for root in (0,1):assert sum(v[root]==-1 for v in Z)==4
assert all(v[4]>=0 for v in Z)
assert any(v[4]==1 and v[0]==-1 for v in Z)
print('fourfold: 38 sites, eight possible nonzero neighbours; forced +1 in fifth root with no balancing -1')
print('PASS: no ordinary pentad / Petersen triangle exception.')
