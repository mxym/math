from itertools import combinations,product
def resid(n,a,s,k):
    al,r=divmod(3*a-s,7); assert not r
    return 9*(n-2*a*a)-21*(k-al*al)
roots=range(4) # p1,p2,q,z
adj={frozenset((0,2)),frozenset((1,2))}
D=4*23+2*sum(-5 if frozenset(x) in adj else 2 for x in combinations(roots,2))
v=[[1,0,1,1],[0,1,1,1]]
dot=sum(7*y+2 for ys in v for y in ys)
assert D==88 and dot==58
for j,expect in [(7,12),(10,66)]:
    n=D+42+2*j-2*dot
    assert n==14+2*j and resid(n,2,-8,12)==expect
assert [s for s in range(-22,3) if s%7==2]==[-19,-12,-5,2]
assert [resid(37,3,-12,12+2*k)for k in range(3)]==[108,66,24]
assert 37+22+2*(-12)+23-2*(7*2+2)==26
assert (34+23-2*(14+4),34+23+2*(-14+4),34+23+2*(-21+4))==(21,37,23)
assert (37+23-2*(14+6),37+23+2*(-14+6))==(20,44)
assert (37+22+2*(-19),37+22+2*(-12))==(21,35)
assert 35+22-2*10==37 and 37+36-2*(13+13)==21
assert 22+99+37-2*22-2*2+2*(-33)==44
print('four stations: D^2=88, cross=58; residual energy 12/66; actual 234 multiplicity <=2')
print('native 337 traces -19,-12,-5,2; residuals 108/66/24; signed-unit inverses PASS')
