from itertools import combinations
from math import comb

def energy(n,v):
    b,r=divmod(v,n)
    return n*b*b+r*(2*b+1)

assert comb(14,2)-7==84==15+30+12+15+12
assert 99*7*2**6==44352
for m,target,threshold in [(2,52,48),(3,105,40),(4,178,36),(5,277,34),(6,396,32)]:
    v=min(7*m*m+sum(energy(n,s) for n,s in zip((15,30,12,15,12),
        (x,6*m-2*x-z,z,x+z-6*m,-6*m-z)))
        for x in range(-15*m,15*m+1) for z in range(-12*m,12*m+1))
    assert v==target and (25*m*m-v)//(2*comb(m,2))*2==threshold
    print('m, lower energy, guaranteed even distance:',m,v,threshold)
for m in range(300):
    assert comb(m,2)-m*m//4>=m-2
for k in (3,4):
    assert 6*k-2*comb(k,2)==12
assert 25-4-12==9 and 25-3-12==10
assert 2*10+2*2==24 and 24+23-28==19<21
fa=[]
for a in range(8):
    for y in range(8-a):
        g=7-a-y;b=y+18-6*a
        if 0<=b<=15-y and b<=2*comb(g,2):fa.append((a,y))
assert sorted(set(y for a,y in fa))==[0,1,2]
print('Fano (exchanged positive count,blind positive count) necessary rows:',fa)
assert 5*4>16
for t,ev in [(8,5),(9,6)]:
    assert t-3==ev
    assert ev<=6 and comb(3,2)+(ev-1)>6
    ncommon=18-ev;inc=18-2*ev
    assert ncommon-inc==ev
assert 2*5>5 and 6+4>81-90+18
print('PASS: marked common keys <=3, triple-credit differences genuine 016/018/020 only; rank-free weighted bank 2P[1,40]+Q.')
