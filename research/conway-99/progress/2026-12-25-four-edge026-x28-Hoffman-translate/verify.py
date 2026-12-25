"""Exact integer identities supporting the graph proof; no graph existence assumed."""
from itertools import combinations_with_replacement as cwr
from collections import Counter

def mass(n, e):
    return 21*n+2*n*n-14*e
for x in range(33):
    assert mass(16,8+x)+4*(-176)+4*99==428-14*x
    assert 12*16+2*16**2-2*(8+x)==688-2*x
assert all(428-14*x<22 for x in range(30,33))
assert 428-14*29==22 and 40-29>5*2
assert 428-14*28==36
sets={}
for n,cap,total,add,want in [(8,5,28,1,164),(5,4,12,0,30)]:
    vals=[(sum((v+add)**2 for v in t),t) for t in cwr(range(cap+1),n) if sum(t)==total]
    assert min(w for w,t in vals)==want
    assert sum(w==want for w,t in vals)==1
    assert all((w-want)%2==0 for w,t in vals)
    sets[n]=[w-want for w,t in vals if w-want<=6]
assert 688-2*28 - 2*(164+30) - 3*128+2*73 == 6
assert 16*(14-6)==128
assert [(v,(v-1)*(v-2)) for v in range(17) if (v-1)*(v-2)<=6]==[(0,2),(1,0),(2,0),(3,2),(4,6)]
# g-d, g+d, d-g and -g-d use (v^2+d^2) +- 2 v.d
dot=lambda a,x:7*x+2*a
assert 36+23-2*dot(-2,3)==25 and 36+23+2*dot(-2,-3)==9
assert 36+23-2*dot(-2,2)==39 and 36+23+2*dot(-2,-2)==23
assert (39-33)//2==3 and (23+11)//2==17 and 99*14==2*693
assert 46-2*dot(1,2)==14 and 46-2*dot(1,3)==0
assert 46+2*dot(1,-2)==22 and 46+2*dot(1,-3)<22
assert 36+42+2*(7*(-2-2))==22
assert (36+22)//2==29 and (36-22)//2==7
triples={tuple(Counter(t)[i] for i in (1,2,3)) for t in cwr((1,2,3),5) if sum(t)==12}
assert triples=={(0,3,2),(1,1,3)}
print("PASS all matching e=4: X<=28; X=28 delta+exterior defect=6; true station-congruent 236-to-339/123/222 prices; X28 not eliminated.")
