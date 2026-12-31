def bits(m):
 while m:
  b=m&-m; yield b.bit_length()-1; m^=b
def viable(A):return all((r&s).bit_count()+int(bool(r&(1<<j)))<=2 for i,r in enumerate(A)for j,s in enumerate(A[:i]))
from itertools import product
from collections import Counter
import sys
M=(1<<24)-1;C=63|(63<<12)
def opts(A,u,p,n):
 for k in range(24,28):
  if A[k]&M==u:yield k,A[k]
 fp=p|3<<26;fn=(n<<12)|3<<24
 for j in range(16):
  w=u|(j<<24);a=(fp&w).bit_count();b=(fn&w).bit_count()
  if a!=b or a>1:continue
  if any(((v&w).bit_count()+((w>>i)&1)>2)for i,v in enumerate(A)):continue
  yield -1,w
def extend(A,L,adj):
 A=A[:];l=[]
 for i,(k,w) in enumerate(L):
  if k>=0:
   if k in l:return
  else:
   k=len(A);A.append(w)
   for u in bits(w):A[u]|=1<<k
  for j,v in enumerate(l):
   if k<28 or v<28:
    if (A[v]>>k)&1!=adj[i][j]:return
   elif adj[i][j]:A[v]|=1<<k;A[k]|=1<<v
  l.append(k)
 if viable(A):return A,l
def run(file,L,H):
 st=Counter()
 for i,l in enumerate(open(file)):
  if i<L:continue
  if i>=H:break
  s=l.split();typ,p,n=map(int,s[1:4]);A=[int(x,16)for x in s[4:32]];ends=[int(x,16)for x in s[32:]]
  for u in ends:
   opts3=[list(opts(A,v,p,n)) for v in (u,C^u,0)]
   for z in product(*opts3):
    r=extend(A,z,[[0,1,1],[1,0,1],[1,1,0]])
    if not r:continue
    B,inds=r;st[typ,'root']+=1
    print(i,*inds,p,n,' '.join('%x'%w for w in B))
  st[typ,'boards']+=1
 print(st,file=sys.stderr)
if __name__=='__main__':run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))

