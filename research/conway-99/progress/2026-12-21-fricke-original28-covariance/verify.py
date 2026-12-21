from math import comb

N = 15

def mul(a, b):
    return [sum(a[j] * b[i-j] for j in range(i+1)) for i in range(N)]

def inv(a):
    assert a[0] == 1
    b = [1] + [0]*(N-1)
    for i in range(1, N):
        b[i] = -sum(a[j]*b[i-j] for j in range(1, i+1))
    return b

def binomial_term(m, r):
    if m < 0:
        return comb(-m+r-1, r)
    return (-1)**r * comb(m, r) if r <= m else 0

def product(a, b):
    out = [1] + [0]*(N-1)
    for n in range(1, N):
        r = a + (b if n % 7 == 0 else 0)
        out = mul(out, [binomial_term(r, k//n) if k % n == 0 else 0
                        for k in range(N)])
    return out

def sigma(n):
    return sum(d for d in range(1, n+1) if n % d == 0)

P = product(4, -4)
L = P.copy()
L[1] += 13
for i, v in enumerate(inv(P)[:N-2]):
    L[i+2] += 49*v
E = [1] + [4*sigma(n) - (28*sigma(n//7) if n % 7 == 0 else 0)
           for n in range(1, N)]
D = mul(mul(E, E), inv(L))
basis = [[0]*(7-j) + mul(D, product(18+4*j, 18-4*j))
         for j in range(7, -8, -1)]
assert [col[:4] for col in basis[:4]] == [
    [1,-47,1033,-14014], [0,1,-43,859], [0,0,1,-39], [0,0,0,1]]

def invert(k):
    a = [int(i == k) for i in range(N)]
    cs = []
    for i, col in enumerate(basis):
        cs.append(a[i])
        a = [x-cs[-1]*y for x,y in zip(a,col)]
    return cs

inputs = (0, 7, 8, 10, 11, 12, 13)
assert [[invert(k)[row] for k in inputs] for row in (11,12,13)] == [
    [218365,406,125,7,1,0,0], [1988,35,25,8,3,1,0],
    [-329,-7,2,-7,-2,-1,1]]

# affine basis: 1, N014, N016, N020, B, C
y2 = [-46424,35,25,8,3,1]
y3 = [206192,406,125,7,1,0]
n337x2 = [113176,7,-2,7,2,1]
A = [0,574*3234,252*3120,40*2460,14*1914,4*1224]
constant = [4346496*161,0,0,0,0,0]
assert (947856+39*11466) == 49*28470
assert [constant[i]+28470*y2[i]-11466*y3[i]-390*n337x2[i]-A[i]
        for i in range(6)] == [1932*z for z in (-1568448,-2856,-780,24,24,12)]

print('PASS: unweighted rows and weighted substitution')

assert [invert(k)[14] for k in (0,7,8,10,11,12,13,14)] == [
    14561,288,-35,27,7,4,-5,1]

y2_49=[-46424,35,25,8,3,1]
y3_plus=[206192,406,125,7,1,0]
a13=[113176,7,-2,7,2,1]
a14=[668968,-253,25,8,3,1]
e1=[0,14*52,16*48,20*28,22*16,24*12]
e2=[0,14*4018,16*1512,20*160,22*42,24*8]
assert [e1[i]+104*a13[i]+28*a14[i]+196*y2_49[i]
        for i in range(6)]==[308*v for v in (69488,4,20,10,4,2)]
assert [e2[i]+26*a13[i]+294*y3_plus[i]-218*y2_49[i]
        for i in range(6)]==[308*v for v in (239232,546,180,12,2,0)]
print('PASS: final unweighted row and vertex covariance coefficients')
