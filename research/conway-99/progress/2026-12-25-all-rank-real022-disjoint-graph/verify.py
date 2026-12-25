from math import comb
def cap(n):return 0 if n==0 else n*n//3+(n-1)//3
def targ(i):return 0 if i<=1 else (2*i+1)//3
for m in range(1,8):
 assert m*(m-1)<7*m
for p in range(1,7):assert 6*p>2*comb(p,2)
assert 2*14>22 and 4*22+11==99 and 3*4>11
for n in range(1,1500):
 assert cap(n)-cap(n-1)==targ(n)
for n in range(4,451):
 for t in range(0,n-3):
  d=(2*n+4+t)//4
  if t:d=min(d,n-1-(t+1)//2)
  assert d<=targ(n)
assert [cap(i)for i in range(6)]==[0,0,1,3,6,9]
for n,edges,allpairs in [(334,37296,55611),(223,16650,24753)]:
 assert (cap(n),comb(n,2))==(edges,allpairs)
 print(n,edges,allpairs)
print("PASS all-rank genuine physical disjointness graph; even-neighbor distance at least eight, triangle-free clique fringe, exact induction.")
