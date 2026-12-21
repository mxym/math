"""Rational check at coefficient 8/15. Python 3.10 or later."""
from math import isqrt

S = 1 << 36


def rejects(d,D,w,W,t,T):
    # d/S <= weight <= D/S, etc. Lower bounds for the two eigenvalues.
    L = 16*(S-D)//15
    M = 2*d
    # alpha and beta upper bounds, in units of 1/S.
    A = isqrt(S*S - d*(S*S-T*T)//S)+1
    B = isqrt(S*S - (S-D)*(S*S-W*W)//S)+1
    # U,V <= 1.
    if max(L+w*M//S, t*L//S+M)>S:
        return True
    a = (L*S*S+w*t*M)//(A*S)
    b = (M*S*S+w*t*L)//(B*S)
    if max(a,b)>S:
        return True
    # k*gain = C - 1. Upper bound for gain and lower bound for C.
    gain = (B+D)*S//(S+B)+1-d*S//(S+A)
    C = max(16*S//15+14*d//15, (S*L+t*M)//A, (S*M+w*L)//B)
    if gain<=0:
        return True
    k = (C-S)*S//gain
    if k*(S**4-w*w*t*t)>S*(S*S-w*w)*(S*S-t*t):
        return True
    # E and F multiply k. Here their lower bounds use denominators
    # enlarged after rationalizing beta-alpha*w and alpha-beta*t.
    E = d*d*(S**4-W*W*T*T)//(S*(S+A)*(W+B)*(S*B+A*W))
    F = (S-D)**2*(S**4-W*W*T*T)//(S*(S+B)*(T+A)*(S*A+B*T))
    return (max(a,L+w*M//S)*S+E*k>S*S or
            max(b,t*L//S+M)*S+F*k>S*S)


def run():
    stack = [(2*S//17,8*S//23+1,0,S,0,S)]
    nodes = leaves = depth = 0
    while stack:
        z = stack.pop()
        nodes += 1
        if rejects(*z):
            leaves += 1
            continue
        i = max((0,2,4),key=lambda j:z[j+1]-z[j])
        mid = (z[i]+z[i+1])//2
        if not z[i]<mid<z[i+1]:
            raise ArithmeticError(z)
        stack.extend((z[:i]+(mid,)+z[i+1:], z[:i+1]+(mid,)+z[i+2:]))
        depth = max(depth,len(stack))
    print("scale",S,"boxes",nodes,"excluded leaves",leaves,"max stack",depth)
    print("PASS")


if __name__ == "__main__":
    run()
