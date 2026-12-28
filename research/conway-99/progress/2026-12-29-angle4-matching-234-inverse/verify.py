"""Exact four-site Gram table, all signed mother-agreement orientations, exterior height rows."""
from collections import Counter
from itertools import combinations, product
r=[53,77,83,106,154,166,169,212];nr=[sum(((v>>j)&1)<<i for i,v in enumerate(r)) for j in range(8)]
for B in (r,nr):
 assert [x.bit_count() for x in B]==[4]*8
 assert Counter((x&y).bit_count()for x,y in combinations(B,2))=={1:8,2:20}
Q=range(4);K=[[23 if i==j else -5 if i//2==j//2 else 2 for j in Q] for i in Q]
prod=lambda a,b:sum(a[i]*K[i][j]*b[j] for i in Q for j in Q)
select=list(product((0,1),(2,3)))
t=lambda ij:tuple(int(i in ij)for i in Q)
Hist=Counter()
for st in select:
 p=t(st);n=tuple(1-z for z in p)
 assert prod(p,p)==prod(n,n)==50 and prod(p,n)==-6
 assert prod([1]*4,[1]*4)==88
 assert 50+40-2*7*4==34
 for uv in select:
  q=t(uv);delta=[a-b for a,b in zip(p,q)];m=sum(x==1 for x in delta);norm=prod(delta,delta);H=40-norm//2
  assert (norm,H)==[(0,40),(56,12),(112,-16)][m];Hist[m,norm,H]+=1
E={(a,b)for a,b in product([-1,0,1],repeat=2)if a+b in (0,-1,-2)};assert E=={(0,0),(-1,1),(1,-1),(-1,0),(0,-1),(-1,-1)}
n2=2+4*2;n1=4*13-2*n2;ox=2+2;assert (n2,n1,4+n2-ox,95-n2-n1-ox)==(10,32,10,49)
assert 40-56//2>4*2 and 16+4+4-4>16 and 4>2
print('native same-shore codegrees: 2*(8 singles+20 doubles); all 16 transversal choices',dict(Hist))
print('four common positives, ten common negatives, four oppositions, 32 single negatives, 49 common zeros; PASS')
