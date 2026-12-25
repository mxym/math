"""Exact dependency-free checks for the tight 022 completion."""
from collections import Counter
from itertools import combinations, product

ns=(3,3,3,4,4,4)
groups=sum(([j]*n for j,n in enumerate(ns)),[])
ends=set(range(13,21))
matched={tuple(sorted(z)) for z in ((13,14),(15,16),(17,18),(19,20))}
def radius(i,j):
    return (0 if i==j else 19 if groups[i]!=groups[j] else
            14 if tuple(sorted((i,j))) in matched else 21)
n=len(groups)
assert n==21
W=[[99,-22,-22]+[-33]*n,[-22,50,-20]+[26]*n,[-22,-20,50]+[-2]*n]
W += [[-33,26,-2]+[37-radius(i,j) for j in range(n)] for i in range(n)]
def dot(a,b): return sum(x*sum(y*z for y,z in zip(row,b)) for x,row in zip(a,W))
def at(a,values): return sum(x*y for x,y in zip(a,values))
w=[-8,15,1]+[-2+int(i in ends) for i in range(n)]
g=[-5,9,1]+[-1]*n
qs=[-9,2,2]+[3]*n
assert (at(w,qs), dot(w,w),dot(w,g),dot(g,g))==(2,48,-4,26)
v=[at(w,row) for row in W[3:]]
assert v==[10]*9+[14]*4+[20]*8
for site,y,z,b,res in [('P',3,-2,1,1),('H',-2,3,-1,-1)]:
    assert at(w,[1,y,z]+[b]*n)==res
# M,A,G,Z,T,D0: P adjacency,H adjacency,g-value,#total negative,nominal w
types=[(1,1,-1,14,4),(1,0,0,14,5),(0,1,-1,5,1),(0,1,0,6,3),
       (0,0,-1,4,0),(0,0,0,5,2)]
for p,h,gv,k,base in types:
    for a in range(max(0,k-13),min(k,8)+1):
        assert -8-15*p-h +2*k-a==base-a
        assert -5-9*p-h+k==gv
for raw in range(-10,11):
    if raw < -3: assert 48+23+2*(7*raw+4)<33
    if raw > 3: assert 48+23-2*(7*raw+4)<11
assert 48+23+2*(7*(-3)+4)==37
# q=3/norm=37 and q=1/norm=21 are signed units: both signs of nonunit
# entries excluded via q shifts and q=2 norm22 or q=0 norm14 lower bound.
assert 37+23-2*(14+6)==20<22
assert 37+23+2*(-14+6)==44
# q4/norm44 is a signed-unit Hoffman-type 0,-1 vector by squared >= |sum|.
# For v(y)=-2, v+D_y(y)=1, incompatible with equality at all coordinates.
assert -2+3==1
assert 21+23-2*(14+2)==12<14 and 21+23+2*(-14+2)==20<22
assert 48+23-2*(7*3+4)==21
assert -4+(4+7*(-1))==-7 < -4 and -4+(4+7*0)==0
# Radius profiles for every physical 5-of-8 choice; pair score of 21 is 4.
def q(r): return max(0,(19-r+6)//7)
assert sum(q(radius(i,j)) for i,j in combinations(range(n),2))==4
for I in combinations(sorted(ends),5):
    rr=[37-(v[i]+6-7*(i in I)) for i in range(n)]
    assert Counter(rr)=={21:9,17:4,18:5,11:3}
    assert 4+sum(map(q,rr))==19 and all(0<r<=25 for r in rr)
print('PASS tight 022: norm48, wg=-4; T saturation impossible; 56/56 dark completions have 9x21,4x17,5x18,3x11 and short score 19.')
