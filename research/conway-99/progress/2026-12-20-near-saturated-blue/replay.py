"""Exact integer inequalities for the first near-saturated blue–cap components."""
def ceil_div(n, d):
    return -(-n//d)

def feasible(t, v, z, h):
    b = (4*v-t)//3
    kappa = int(t == 2)
    cross = 2*z-h
    bb = ceil_div(2*v-4*z+h-kappa, 3)
    zz = ceil_div(h, 2)
    for q in range(25):
        for p in range(25):
            T = b*q+z*p
            R = T % 9
            L = (8*v-4*z)*q*q + 8*z*p*q + 2*p*p*zz + 2*p*q*cross + 2*q*q*bb
            if 63*L > 189*(b*q*q+z*p*p)+7*T*T-11*R*(9-R):
                return False
    return True

if __name__ == "__main__":
    expected = {1: [(16, 10, 20)], 2: [(17, 11, h) for h in range(10, 23)]}
    for t, last in [(1, 16), (2, 17)]:
        survivors = [(v,z,h)
            for v in range(t, last+1, 3)
            for z in range(v%3, min(v,(v+t+6)//2)+1, 3)
            for h in range(max(0,4*z-2*v), 2*z+1)
            if feasible(t,v,z,h)]
        assert survivors == expected[t]
        print(t, survivors)
    # t=1 terminal chart (retaining the floor):
    b,z,v,h = 21,10,16,20
    assert 2*v-4*z+h == 12 and 4*z-2*h == 0 and 4*(v-z) == 24
    assert (189*31+7*31**2-11*(31%9)*(9-31%9))//63 == 196
