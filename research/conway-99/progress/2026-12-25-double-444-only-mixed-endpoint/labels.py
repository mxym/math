from itertools import product,combinations,permutations
from collections import Counter
def frames():
 # i=0..3 are matched indices; W_i=i, M_i=i+4.
 # S contains W0,W1,M2,M3, S' their mates. The paired index matching is (0,1),(2,3).
 E=[(i,j)for i in (0,1)for j in (2,3)]
 ids=list(range(4));m=[i^1 for i in ids]
 V=[]
 for i,j in combinations(range(8),2):V.extend([(i,j)]*(1 if j==i+4 else 2))
 S={0,1,6,7};G=set(range(8))|{8+t for t,(i,j)in enumerate(V) if (i in S) != (j in S)}
 assert len(G)==36
 W=set(range(4))
 groups={k:[t+8 for t,v in enumerate(V)if v==k]for k in set(V)}
 outside_mixed=[(i,j)for i in ids for j in ids if i//2!=j//2]
 used=Counter()
 for aa,bb in product(product(range(3),repeat=4),repeat=2):
  a,b=sum(aa),sum(bb)
  if b!=a+6:continue
  A=[sum(v for e,v in zip(E,aa)if i in e)for i in ids]; B=[sum(v for e,v in zip(E,bb)if i in e)for i in ids]
  for C in product((0,1),repeat=4):
   w=[2-C[i]-A[i]for i in ids]
   if min(w)<0 or max(w)>2 or any(B[i]+C[i]+w[m[i]]!=5 for i in ids):continue
   # remaining mixed bins fill two independent 2-by-2 tables; nonnegative bin sizes 0..2
   row=[4-C[i]-A[i]-w[i]for i in ids]
   col=[7-C[i]-B[i]-w[m[i]]for i in ids]
   if not all(any(all(p[2*i]+p[2*i+1]==row[r[i]]for i in range(2))and
                  all(p[i]+p[i+2]==col[c[i]]for i in range(2))for p in product(range(3),repeat=4))for r,c in [((0,1),(2,3)),((2,3),(0,1))]):continue
   Hq=set(W)
   for i in ids:
    if C[i]:Hq.update(groups[i,i+4])
    Hq.update(groups[i,4+m[i]][:w[i]])
   for (i,j),a1,b1 in zip(E,aa,bb):
    Hq.update(groups[i,j][:a1])
    Hq.update(groups[i+4,j+4][:b1])
   g=[(1 if v in Hq else -1)if v in G else 0 for v in range(60)]
   F=[]
   for S1 in [S,set(range(8))-S]:
    x=[(1 if i in W else -1)if i in S1 else 0 for i in range(8)]
    dx=[3*x[i]-x[i^4]for i in range(8)]+[-x[i]-x[j]for i,j in V]
    f=[(u-v)//2 for u,v in zip(dx,g)]
    assert all((u-v)%2==0 for u,v in zip(dx,g)) and Counter(f)=={1:8,-1:8,0:44}
    F.append(f)
   used[(a,sum(C))]+=1
   yield V,g,F,(aa,bb,C,w)
if __name__=='__main__':
 A=Counter();n=0
 for V,g,F,(aa,bb,c,w)in frames():A[(sum(aa),sum(c))]+=1;n+=1
 print('frames',n,A)
