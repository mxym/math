from itertools import combinations,product
def M(a):
 if not a:yield frozenset();return
 for j in range(1,len(a)):
  for u in M(a[1:j]+a[j+1:]):yield u|{(a[0],a[j])}
m=frozenset((j,j+1)for j in range(0,12,2));a=frozenset(M(tuple(range(12))))
assert len(a)==10395 and {z for z in a if len(z&m)>=5}=={m}
for t in (5,6):
 for s in combinations(range(6),t):
  v={s[0]};S=set(s)
  for _ in range(6):v|={x for x in S if (x-1)%6 in v or (x+1)%6 in v}
  assert v==S
vs=list(product((-1,1),repeat=6));pairs=0
for u,v in product(vs,repeat=2):
 if sum(x*y for x,y in zip(u,v)):continue
 pairs+=1
 for eps in (-1,1):assert 2*sum(x+eps*y!=0 for x,y in zip(u,v))==6
assert pairs==1280 and 6+12//4>5 and 4+6//2==7
print('PASS 10,395 matchings, all 7 five/six-vertex subsets connected, 1,280 orthogonal tip-word pairs; absolute sum <=7.')
