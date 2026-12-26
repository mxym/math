def kd(d,l):return max(0,-((46900592004-120000000*d-105000000*l)//83289468))
for d,prior,expect in [(388,range(3,9),[(3,0),(4,1),(5,3)]),(389,range(7),[(0,0),(1,0),(2,0),(3,2),(4,3)]),(390,range(5),[(0,0),(1,1),(2,2),(3,3)])]:
    got=[(l,kd(d,l))for l in prior if kd(d,l)<=3]
    assert got==expect
    print('PASS N4 high-D',d,got)
assert 4+4*(4+2)>26
