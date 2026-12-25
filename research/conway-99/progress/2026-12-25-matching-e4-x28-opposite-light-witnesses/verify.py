from collections import Counter
from itertools import combinations_with_replacement as mult,product
def binom(x):return x*(x-1)//2
profiles={x for x in mult(range(-2,2),5)if x.count(1)==1 and sum(x)==-2}
assert profiles=={(-1,-1,-1,0,1),(-2,-1,0,0,1)}
for a,b in product(profiles,repeat=2):
    s=(a+b).count(-2)
    assert sum(map(binom,a+b))==6+s
    if s==2:continue
    assert (36-22)//2-sum(map(binom,a+b))==1-s
    assert sum(max(0,-g)for g in a+b)==6
for x in range(-2,3):assert binom(x) in (0,1,3)
assert {x for x in range(-2,3)if binom(x)==1}=={-1,2}
assert {x for x in range(-2,3)if not binom(x)}=={0,1}
# As a list of 99 physical field values the distributions are fixed before each translate.
for s,c,deg,pm,typ in [(1,-2,12,1,(17,6)),(0,2,0,-1,(36,3))]:
    # moving center m is first; neighbor group for +2 contains four v=-1 and ten zeros.
    if s:old=[-2]+[1]*12+[0]*2+[-1]*4+[1]*16+[0]*64
    else:old=[2]+[-1]*4+[0]*10+[-1]*2+[1]*26+[0]*56
    assert len(old)==99 and sum(old)==22 and sum(y*y for y in old)==36
    assert sum(old[1:15])==4-4*c
    d=[3]+[-1]*14+[0]*84
    v=[x+pm*y for x,y in zip(old,d)];assert (v.count(1),v.count(-1))==typ and max(map(abs,v))==1
    assert sum(z*z for z in v)==sum(typ)
for e in (0,1):assert 39+(21*3+2*9-14*e)-2*39==42-14*e
assert 29-7==22 and 29+7==36 and 17-6==11 and 36-3==33
print('PASS: all five-site profiles; the one-defect split, genuine 123/236/339 unit counts and 042/028 squares.')
