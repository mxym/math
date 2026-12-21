"""Integer enclosures for the floor event. No external packages."""

S = 10**12


def ceildiv(x, d):
    return -((-x)//d)


def delay(n, sign):
    # C_{sign*4/3}(t) on successive cells of length 1/n up to t=9.
    lo = [S]*n
    hi = [S]*n
    l = h = S
    for j in range(n, 9*n):
        v = 4*sign*lo[j-n]
        w = 4*sign*hi[j-n]
        p, q = min(v,w), max(v,w)
        lower = p//(3*(j+(p>=0)))
        upper = ceildiv(q, 3*(j+(q<0)))
        lo.append(l+min(0,lower))
        hi.append(h+max(0,upper))
        l += lower
        h += upper
    return lo, hi


def check_delay():
    n = 40000
    p, _ = delay(n, 1)
    lo, hi = delay(n, -1)
    for j in range(2*n, 9*n):
        v = max(-lo[j],hi[j])
        if j >= 7*n:
            assert 100*v < 6*S
        # (4/3)(C_+ - |C_-|) >= .520 u^(4/3) for 3 <= u <= 10.
        assert (4*(p[j]-v)*1000)**3 * n**4 > (3*520*S)**3*(j+1+n)**4
    print("tail of signed delay",max(hi[7*n:]+[-v for v in lo[7*n:]])/S)


def cube_floor(n):
    lo, hi = 0,S+1
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    return lo


def event(U,c,cap,M=4000):
    # U, c are upper bounds in millionths (scale one).
    u = ceildiv(M*U,10**6)
    t = ceildiv(3*M*c,10**6)
    z = [0]*t + [cube_floor(j*S**3//M) for j in range(t,M+1)]
    r1 = sum(4*z[j]//(3*(M-j)) for j in range(M-u))
    r2 = 0
    for i in range((u+2)//2,M-u-t-1):
        d = u-i
        high = M-i-t-1
        v = [0]*(high+1)
        T = [0]*(high+1)
        for j in range(d,high):
            b = (M*S if j<i else 0)+T[j-d]-T[max(0,j+1-i)]
            assert b >= 0
            v[j] = 4*b//(3*(j+1))
            T[j+1] = T[j]+v[j]
        r2 += 4*sum(v[j]*z[M-i-j-2] for j in range(u,high))//(3*(i+1)*M*S)
    assert 1000*(r1+r2) > (1002-cap)*S
    print(U,c,M,"rejections",r1/S,r2/S,"cap",1.002-r1/S-r2/S)


if __name__ == "__main__":
    check_delay()
    for U,c,cap in ((509600,3600,383),(511500,3615,391),(510100,251,376),
                    (510700,1003,380),(511700,2010,388),(513300,3627,400)):
        event(U,c,cap)
