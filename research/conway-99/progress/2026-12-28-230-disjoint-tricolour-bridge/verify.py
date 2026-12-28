"""Exact Gram checks. The no-tricolour theorem is an external geometric input."""
from itertools import product

F = ((1,1,-1,0),(1,1,0,-1),(-1,0,1,1),(0,-1,1,1))
def check(t):
    G = [[0]*8 for _ in range(8)]
    C = ((16,2,t,-3-t),(2,16,-3-t,t),(t,-3-t,16,2),(-3-t,t,2,16))
    for i,j in product(range(4),repeat=2):
        G[i][j] = 23 if i==j else 2
        G[4+i][4+j] = C[i][j]
        G[i][4+j] = G[4+j][i] = 7*F[j][i]
    def ip(x,y):
        return sum(x[i]*y[j]*G[i][j] for i,j in product(range(8),repeat=2))
    def entry(x,i):
        return 3*x[i]+sum(x[4+j]*F[j][i] for j in range(4))
    w = [1,0,-1,0,-1,0,1,0]
    q = [0,1,-1,0,-1,0,0,1]
    rel = [1,1,-1,-1,-1,-1,1,1]
    assert all(sum(rel[i]*G[i][j] for i in range(8))==0 for j in range(8))
    assert tuple(entry(w,i) for i in range(4)) == (1,-1,-1,1)
    assert tuple(entry(q,i) for i in range(4)) == (-1,1,-1,1)
    assert ip(w,w)==18-2*t and ip(q,q)==18-2*(-3-t)
    assert ip(w,q)==0
    if t==1:
        f = [0,0,0,0,1,0,0,0]
        nh = [0,0,0,0,0,0,-1,0]
        assert (ip(f,nh),ip(f,w),ip(nh,w)) == (-1,-1,-1)
        assert [x+y+z for x,y,z in zip(f,nh,w)] == [1,0,-1,0,0,0,0,0]
    return ip(w,w),ip(q,q)
assert check(1)==(16,26)
assert check(-1)==(20,22)
print('PASS: (16,26) gives forbidden 016 tricolour; (20,22) gives perpendicular axes')
