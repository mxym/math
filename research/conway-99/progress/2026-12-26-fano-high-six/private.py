from itertools import combinations,permutations,product
from collections import Counter
V=range(14)
def edge(x,y):
 if x>y:x,y=y,x
 return int(x<7<=y and ((x+1)&(y-6)).bit_count()%2)
SQ=[]
for a,b in combinations(range(7),2):
 k=tuple(x for x in range(7,14)if edge(a,x) and edge(b,x));assert len(k)==2
 SQ.append((a,b,*k))
q0=SQ[0];ps=[x for x in range(14)if x not in q0]
rest=[q for q in SQ if not set(q)&set(q0)]
def permshore(W):
 return [(*p,*n)for p in permutations(W[:2])for n in permutations(W[2:])]
marked={sum(edge(x,y)<< (4*i+j) for i,x in enumerate(r)for j,y in enumerate(s)) for S in rest for r in permshore(q0)for s in permshore(S)}
def crossbit(x,y):return 1<<(10*ps.index(x)+ps.index(y))
B=[(x,y) for x in rest for y in rest]
rect=[sum(crossbit(i,j)for i in a for j in b)for a,b in B]
allow=[{sum(crossbit(x,y)for i,x in enumerate(a)for j,y in enumerate(b)if h&1<<(4*i+j)) for h in marked}for a,b in B]
import sys
mode=sys.argv[1]if len(sys.argv)>1 else 'mono'
assert mode in ('mono','full','rank38')
pairs={}
for i,(a,b)in enumerate(B):
 for j,(c,d)in enumerate(B[:i]):
  A=set(a)&set(c);C=set(b)&set(d)
  np,nn=[sum((x<7)==sign for x in A)+sum((y<7)==sign for y in C)for sign in (1,0)]
  if (np,nn)not in (((2,2),) if mode=="mono" else ((1,1),(2,2))):continue
  # all common supports must be exactly these four stations; they form a square
  if any(not edge(x,y)for S in (A,C)for x in S if x<7 for y in S if y>=7):continue
  need=sum(crossbit(x,y)for x in A for y in C if (x<7)!=(y<7))
  pairs[i,j]=need
degq=lambda x:sum(edge(x,y)for y in q0)
def rank7(a):
 a=[r[:] for r in a];n=0;det=1
 for c in range(len(a[0])):
  i=next((i for i in range(n,len(a))if a[i][c]%7),None)
  if i is None:continue
  if n!=i:det=-det
  a[n],a[i]=a[i],a[n]
  det=det*a[n][c]%7;d=pow(a[n][c]%7,-1,7);rr=[(x*d)%7 for x in a[n]]
  for i in range(n+1,len(a)):
   z=a[i][c];a[i]=[(x-y*z)%7 for x,y in zip(a[i],rr)]
  n+=1
 return n,det
from functools import lru_cache
@lru_cache(None)
def good(ids):
 A=[[14,-4]+[4]*len(ids),[-4,14]+[4]*len(ids)]
 for i in ids:
  x,y=B[i]
  a=[len(set(x)&set(B[j][0]))+len(set(y)&set(B[j][1]))for j in ids]
  A.append([4,4,*[14 if i==j else k if k else -1 for j,k in zip(ids,a)]])
 r,d=rank7(A)
 if r>6 or r==len(A)==6 and d not in (1,2,4):return False
 return True
def go(u2):
 x=[z for z in ps if z<7 and (not u2 or degq(z))]
 y=[z for z in ps if z>=7 and (not u2 or degq(z))]
 E=0
 if not u2:
  for sign in (0,1):
   (m,)=[z for z in ps if (z<7)==sign and not degq(z)];E|=crossbit(m,m)
 count=Counter();largest=0
 for k in permutations(y):
  pa=E+sum(crossbit(i,j)for i,j in zip(x,k))
  for v in permutations(x):
   eb=pa+sum(crossbit(i,j)for i,j in zip(y,v))
   cand=[i for i in range(64)if (eb&rect[i])in allow[i]]
   def rec(ids,rem):
    if mode=="rank38" and not good(tuple(ids)):return
    count[len(ids)]+=1
    for pos,i in enumerate(rem):
     rec(ids+[i],[j for j in rem[pos+1:] if (j,i)in pairs and (pairs[j,i]&eb)==pairs[j,i]])
   rec([],cand)
 expected={
  ('mono',True):[576,768,256],('mono',False):[14400,55296,11264,1408],
  ('full',True):[576,768,256],('full',False):[14400,55296,31104,7808,2416,1024,320,64,8],
  ('rank38',True):[576,768,256],('rank38',False):[14400,55296,31104,7808,272]}
 assert [count[i] for i in range(max(count)+1)]==expected[mode,u2]
 print('u2',u2,'typed patterns',len(marked),'all clique lengths',sorted(count.items()),flush=True)
if __name__=='__main__':go(True);go(False)
