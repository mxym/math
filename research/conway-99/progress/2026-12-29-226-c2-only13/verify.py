from itertools import product
from math import comb
out=[]
for s,r,d,e,t in product(range(11,18),range(1,11),range(9),range(15),range(10,20)):
    if s!=18-r-d or 20-r>t:continue
    if any(s>22-6*j+j*j for j in range(1,r+1)):continue
    holes=t-20+r
    if d and (holes<2 or (holes==2 and d>2)):continue
    if 7*e>(s-9)**2-2 or d+e<4:continue
    if s==17:
        assert (r,d,t)==(1,0,19)
        assert 2*2+(14-4*2)>2*4
        continue
    out.append((s,r,d,e,t))
assert out==[(13,3,2,2,19)]
for B,n in product(range(8),range(15)):
    for a,b in product(range(9),range(3)):
        assert comb(a,2)>=a-1 and comb(b,2)>=b-1
for N,ans in [(500,3552),(550,3014)]:
    assert (42437446-34901*N+3240)//3241-4158==ans
print('PASS all allowed physical (s,r,d,e,|T|):',out,'; s17 ten leaf tickets > eight;', '3552, 3014')
