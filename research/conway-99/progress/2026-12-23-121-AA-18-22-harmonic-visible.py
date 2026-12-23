from itertools import combinations,permutations,product
from collections import Counter
def bit(x):return tuple(i for i in range(x.bit_length())if x>>i&1)
def mm(it):return sum(1<<i for i in it)

def K18(t):
 PP=list(permutations(range(3))); mt=0;sc=[]
 for q,r in product(PP,repeat=2):
  for z in permutations(range(6)):
   if sum(z[i]>=3 for i in range(3))!=t:continue
   S=[0]*18
   def link(i,k):S[i]|=1<<k;S[k]|=1<<i
   for i in range(3):link(i,3+i);link(i+6,9+q[i]);link(i+12,15+r[i])
   for i in range(6):link(i,6+i);link(i,12+i);link(6+i,12+z[i])
   h=1
   while 1:
    old=h
    for i in bit(h):h|=S[i]
    if h==old:break
   if len(bit(h))!=18:continue
   if any((S[i]&S[k]).bit_count()+(S[i]>>k&1)+(i//6==k//6)>2 for i,k in combinations(range(18),2)):continue
   mt+=1
   # permitted sym: root permutation among active wings not necessary
   def cod(pm,flip):
    p=[pm[i%3]+3*(i//3^flip)for i in range(6)];pin=list(map(p.index,range(6)))
    zn=tuple(p[z[pin[j]]]for j in range(6))
    def mate(ll):
     tr=list(ll)
     if flip:tr=list(map(tr.index,range(3)))
     return tuple(pm[tr[pm.index(j)]]for j in range(3))
    return (mate(q),mate(r),zn)
   if (q,r,z)==min(cod(pp,f)for pp in PP for f in range(2)):sc.append((S,q,r,z))
 return mt,sc


def harmonic(S):
 a=[[3*int(i==j)-(S[i]>>j&1)for j in range(18)]for i in range(18)]+[[1]*18]
 pivot={};k=0
 for j in range(18):
  q=next((v for v in range(k,len(a))if a[v][j]%7),None)
  if q is None:continue
  a[k],a[q]=a[q],a[k];a[k]=[v*pow(a[k][j]%7,-1,7)%7 for v in a[k]]
  for i in range(len(a)):
   if i!=k and a[i][j]:a[i]=[(u-a[i][j]*v)%7 for u,v in zip(a[i],a[k])]
  pivot[j]=k;k+=1
 free=[j for j in range(18)if j not in pivot]
 for vs in product(range(7),repeat=len(free)):
  if next((x for x in vs if x),0)!=1:continue
  r=[0]*18
  for j,x in zip(free,vs):r[j]=x
  for j,k in pivot.items():r[j]=(-sum(a[k][h]*r[h]for h in free))%7
  yield tuple(r)
def checkword(S,rr):
 met={(i,j):2-(S[i]>>j&1)-(S[i]&S[j]).bit_count()-(i//6==j//6)for i,j in combinations(range(18),2)}
 cnt=Counter()
 for t in combinations(range(18),3):
  P=list(combinations(t,2))
  if sum(rr[i]for i in t)%7 or any(not met[p]for p in P)or any(S[v]&mm(t) and ((S[v]&mm(t)).bit_count()+(v in t)>2)for v in range(18)):continue
  cnt.update(P)
 return min(cnt[p]-v for p,v in met.items()if v)

if __name__=='__main__':
 nr,sc=K18(2);h=Counter();d=Counter()
 for S,_q,_r,_z in sc:
  rs=list(harmonic(S));d[len(rs)]+=1
  for r in rs:h[checkword(S,r)]+=1
 print('labelled/orbits',nr,len(sc),'0/1/2-dimensional',dict(d),'shortfalls',dict(h))
 assert(nr,len(sc))==(5046,476) and d=={0:393,1:64,8:19} and h=={-2:212,-1:4}
