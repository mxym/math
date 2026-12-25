"""Exact covering generator. Bit i in an adjacency row denotes vertex i."""
from itertools import permutations,combinations,product
PERM=list(permutations(range(4)));I=tuple(range(4));BASE=(1,2,3,0)
def cycle(v):
 a=v[0];n=1
 while a!=0:a=v[a];n+=1
 return n==4
def admiss(A):
 return all(i==j or (A[i]&A[j]).bit_count()<=2-(r>>j&1)for i,r in enumerate(A)for j in range(i))
def make(s,p,m):
 A=[0]*24
 def edge(i,j):A[i]|=1<<j;A[j]|=1<<i
 for k,a in enumerate((I,BASE,s)):
  for i,j in product(range(4),repeat=2):
   if a[i]!=j:edge(8*k+i,8*k+4+j)
 for i in range(8):edge(i,8+i);edge(i,16+i)
 for j in range(4):edge(8+j,16+p[j]);edge(12+j,20+m[j])
 return A
def maps(A,R):
 target=[]
 for i in range(24):
  k=i//8
  target.append([next(x for x in range(8*j+(4 if j==k else(i%8//4)*4),8*j+(4 if j==k else(i%8//4)*4)+4)if bool(A[i]>>x&1)!=(k==j))if (j!=k or i%8<4)else None for j in range(3)])
 for u,v,w in permutations(range(3)):
  for o in PERM:
   a=[8*u+j for j in o];b=[target[i][u]for i in a]
   p=a+b+[target[i][v]for i in a+b]+[target[i][w]for i in a+b]
   br=tuple(sum((A[i]>>h&1)<<(23-j)for j,h in enumerate(p))for i in p)
   yield (br,tuple(i in R for i in p)),p
def normalized():
 known={}
 for s,p,m in product(PERM,repeat=3):
  if not cycle(s):continue
  t=[0]*4
  for j in range(4):t[p[j]]=s.index(m[BASE[j]])
  if not cycle(t):continue
  A=make(s,p,m)
  if not admiss(A):continue
  for a in combinations(range(4),2):
   z=sorted(set(range(4))-set(a))
   if any(p[i]in z for i in z):continue
   R=[*a,*[8+i for i in z],*[16+i for i in z]];key,p0=min(maps(A,R),key=lambda t:t[0])
   if key in known:continue
   B=[sum((A[i]>>h&1)<<j for j,h in enumerate(p0))for i in p0];rr=[i for i in range(24)if p0[i]in R]
   aut=[p for kk,p in maps(B,rr)if kk==key];assert list(range(24))in aut
   known[key]=(B,rr,aut)
 return list(known.values())
def pin(A,x):
 n=len(A);return [g|((x>>i&1)<<n)for i,g in enumerate(A)]+[x]
def tagged(y):
 return sum((y>>i&1)<<(23-i)for i in range(24))
def moved(x,p):
 return sum((x>>h&1)<<j for j,h in enumerate(p))
def paired():
 out=[]
 for B,R,aut in normalized():
  seen=set();lists={}
  for ch in product((0,1),repeat=3):
   pos=sum(1<<R[2*i+a]for i,a in enumerate(ch));lst=[]
   for nn in [()]+list(product(range(4,8),range(12,16),range(20,24))):
    v=pos+sum(1<<j for j in nn)
    if admiss(pin(B,v)):lst.append(v)
   lists[ch]=lst
  for ch,a in lists.items():
   if ch[0]:continue
   for v,w in product(a,lists[tuple(1-i for i in ch)]):
    for e in (0,1):
     board=pin(pin(B,v),w|(e<<24))
     if not admiss(board):continue
     ky=min((e,*sorted([tagged(moved(x,p))for x in(v,w)]))for p in aut)
     if ky in seen:continue
     seen.add(ky);out.append((board,R))
 return out
if __name__=='__main__':print(len(normalized()),len(paired()))
