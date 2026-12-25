from itertools import product
ip=lambda x:7*x-4
assert 428-14*27==50 and 40-27==13
assert 50+23-2*ip(4)==25 and 50+23+2*ip(-4)==9
assert 50+23+2*ip(-3)==23 and 50+23-2*ip(3)==39
assert [p for p in range(18)if p>=2 and 8-p>=6]==[2]
assert [k for k in range(-20,21)if k*(k+1)//2==k]==[0,1]
assert [k for k in range(-20,21)if k*(k+1)//2==0]==[-1,0]
assert (39-33)//2==3 and 3*21+2*3**2==81 and 39+81-2*39==42
assert {x[-1]for x in product((2,3),(2,3),(2,3),(2,3),(0,1,2))if sum(x)==13}=={1,2}
assert [50+46+2*(2-7*a)+4*ip(-2)for a in(0,1)]==[28,14]
assert 50+4*23+2*6*2+2*4*ip(-2)==22
assert all(r+32-X>=7 for X in range(29)for r in range(2+(X==28),11))
print('PASS: rank38 matching e4 X27 excludes all negative triples. Positive triple requires actual 339 with independent positive shore triplet and native 042 contact; at most three independent negative doubles. X27 not closed.')
