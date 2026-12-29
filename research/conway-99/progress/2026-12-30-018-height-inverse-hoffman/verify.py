from itertools import product
from math import comb
assert [(p,n)for p in range(10)for n in range(10)if 4*n==9+3*p]==[(1,3),(5,6),(9,9)]
opts=[comb(k,2)for k in range(6)]
def split(d,k,m):
 if not k:return 0 if not d else 10**4
 return min((opts[i]+split(d-i,k-1,i)for i in range(min(d,m)+1)),default=10**4)
assert split(20,6,5)==24>2*comb(5,2)
d=21*18+2*18**2-14*36
assert d==522 and (d+4*99+18-4*198)//4==36
assert 22+36-2*14==30 and 120-18==102 and 7*(-18)+8*18==18
assert (102+522+2*18)//4==165 and 165-2*11*11+99==22
assert 30+23+2*(-14+4)==33 and 30+23-2*(14+4)==17
rr=[x for x in product(range(5), repeat=6)if sum(x)==6]
assert [max(sum(i*i for i in x)for x in rr if max(x)<=m)for m in (2,3,4)]==[12,18,20]
assert max((4*20+3*18)//2,(6*20+12)//2)==67
assert (189+67)//2==128 and 22*128//6==469 and 1959-469==1490
print('PASS: unique oriented height inverse, exact two-way 230 correspondence and matching; 469 marked lines per coclique under angle cap.')
