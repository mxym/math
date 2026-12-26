from itertools import product,combinations
Q=lambda a:sum(t*t for t in a)%7
inv=pow(6,-1,7)
# Products with an artificial fifth norm-six coordinate: enumerate them rather than postulating the fifth split.
R=[v+(h,) for v in product((0,2,5),repeat=4) for h in range(7) if Q(v+(h,))==1];B=set()
for a in R:
 t=sum(bool(z) for z in a[:4])
 if not t:assert a[-1] in(1,6);continue
 assert t in(1,2) and all(v in(0,2,5)for v in a)and sum(bool(z)for z in a)==2
 B.add(min(a,tuple(-v%7 for v in a)))
assert len(B)==20
for a,b in combinations(B,2):
 h=sum(bool(x)and bool(y)for x,y in zip(a,b));k=sum(x*y for x,y in zip(a,b))*inv%7
 if h==1:assert k in (3,4)
 if h==2:assert k==0
# Half-displacements at an 020 have doubled products producing integral companion costs; check all admissible alternatives.
S={0,1,2,3,4,5,6,7,8,10}
# Use the signed parallelogram companion lengths directly. Both 5+v and 5-v are actual signed products.
opts={tuple(sorted((26-2*v,26+2*v)))for v in range(14)if abs(5+v)in S and abs(5-v)in S}
assert opts=={(16,36),(20,32),(22,30),(24,28),(26,26)}
print('PASS 20 sign classes on ten supports; all 190 pairs, all actual 020 box costs')
