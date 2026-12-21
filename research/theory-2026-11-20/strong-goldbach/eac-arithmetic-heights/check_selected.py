"""Outward bounds for the selected four-prime sum. Run python3 -B check_selected.py."""
from fractions import Fraction as Q

S = 10**17
T = 10**6
H = 20000
BASE = 555800
FIRST = 112500
STEP = 50
STOP = 198000
LEVELS = list(range(556000, 598001, 250))


def check(ok):
    if not ok:
        raise ArithmeticError('certificate inequality failed')


def ceildiv(a, b):
    return -(-a // b)


def loglo(p, q):
    # S log(p/q), rounded down by the atanh series.
    check(q <= p <= 3*q)
    h = (p-q)*S // (p+q)
    y = h*h // S
    z = h
    acc = 0
    for j in range(18):
        acc += z // (2*j+1)
        z = z*y // S
    return 2*acc


def loghi(p, q):
    check(q <= p <= 3*q)
    h = ceildiv((p-q)*S, p+q)
    y = ceildiv(h*h, S)
    z = h
    acc = 0
    for j in range(18):
        acc += ceildiv(z, 2*j+1)
        z = ceildiv(z*y, S)
    return 2*(acc+ceildiv(z*S, 37*(S-y)))


def base_bound():
    # Upper rectangles for log(v-2)/(v-1) on [3, BASE/FIRST].
    check(3*loghi(3, 1) < 4*S and 3*FIRST < BASE < 5*FIRST)
    count = 16384
    den = FIRST*count
    inc = BASE-3*FIRST
    area = 0
    for i in range(1, count+1):
        num = den+i*inc
        area += ceildiv(inc*loghi(num, den), num+den)
    return ceildiv(2*T*(S+area), BASE)


def removed(d):
    acc = 0
    for a in range(FIRST, STOP, STEP):
        b = a+STEP
        # The shift exponent here can tend to 1.
        e = min(d, (T+a)//2-10, 890625-3*b//2-10)
        if e <= 3*b:
            continue
        r = e-b
        check(BASE <= e <= 598000 and 2*b < r < 4*b)
        check(2*e-a < T and 2*e+3*b+218750 < 2*T)
        check(2*(e-2*a) < T)
        acc += (2*T*loglo(r-b, b)*loglo(b, a)) // (r*S)
    return acc


def main():
    base = base_bound()
    cap = {d:base-removed(d) for d in LEVELS}
    ref = cap[LEVELS[-1]]
    check(ref < 3441*S//1000)
    left = right = 0
    for j in range(H):
        l, r = Q(j,H), Q(j+1,H)
        r1 = max(1-r, 6*l/5, Q(6,11))
        r2 = max(1-r/2, 2*l/3, Q(4,7))
        c = -((-2*S)//min(r1, Q(249,448)))
        lim = T*min(r1,r2)
        k = min(len(LEVELS)-1, (ceildiv(lim, 1)-1-LEVELS[0])//250)
        if k >= 0:
            check(LEVELS[k] < lim)
            c = min(c, cap[LEVELS[k]])
        gap = max(c-ref, 0)
        if 2*j < H:
            left += gap
        else:
            right += gap*c
    result = ref*H*S+left*S+right
    check(1000*result < 3457*H*S*S)
    print('base and full upper (units 10^-17)', base, ref)
    print('two corrections and total (units 1/(20000*10^34))',
          left*S, right, result)


if __name__ == '__main__':
    main()
