from fractions import Fraction as F
from itertools import combinations
S=range(4);C=range(4,8)
edges={tuple(sorted((i,j)))for r in S for i,j in ((r,(r+1)%4),(r,4+r),((r+1)%4,4+r))}
dot=lambda i,j:23 if i==j else 2-7*(tuple(sorted((i,j)))in edges)
d=lambda i,j:3*(i==j)-int(tuple(sorted((i,j)))in edges)
assert [sum(dot(i,j)for i in a for j in b)for a,b in ((S,S),(C,C),(S,C))]==[60,116,-24]
def quantity(n,e,a):
 co=[-a]*4+[-2]*4;old=n+sum(co)
 norm=21*n+2*n*n-14*e+2*sum(2*n*w for w in co)+sum(co[i]*co[j]*dot(i,j)for i in range(8)for j in range(8))
 sites=[-1+sum(w*d(i,v)for i,w in enumerate(co))for v in range(8)]
 return old+9,norm+22*old+99,sites
rows=[(19,20,4,4,46),(18,19,4,3,39),(17,19,3,6,58),(16,18,3,5,43)]
for n,e,a,q,cost in rows:
 k,l,s=quantity(n,e,a)
 assert (k,l)==(q,cost) and s==[3-a]*4+[2*a-7]*4
 assert cost<11*q+sum(y*(y+1)for y in s)
survivors=[]
for n in range(20):
 for e in range(n*(n-1)//2+1):
  if 2*e>3*n-F(n*n,23):continue
  if any((n,e)==(nr,er)for nr,er,*_ in rows):continue
  assert e<=19 and (e<19 or n==19) and (n>16 or e<=17)
  if e==19:survivors.append((n,e))
assert survivors==[(19,19)]
assert quantity(19,19,4)==(4,60,[-1]*4+[1]*4)
for c in (1,2):
 assert max((3*n-F((2,1)[c-1]*n*n,(19,5)[c-1]))//2 for n in range(20-3*c))==(10,5)[c-1]
assert 19*2079==39501 and 18*2079==37422
print('PASS all four strict integer obstructions; remaining nineteen-edge parameter pair',survivors)
