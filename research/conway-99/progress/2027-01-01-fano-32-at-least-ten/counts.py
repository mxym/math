"""Numerical part of the h=9 deduction; use with both finite verifiers."""
from itertools import combinations_with_replacement
from math import comb
if not __debug__:raise RuntimeError("enable assertions")

def beta(total,n):
    q,r=divmod(total,n)
    return n*comb(q,2)+r*q

def fee(d):return comb(10+d,2)-d

def step1():
    # Any induced seven-vertex auxiliary graph is K4-free.
    assert 7*7//3==16
    assert all(2*fee(d)<=90+23*d for d in range(7))
    assert 7*45+23*16==683
    assert beta(562,31)-683==4132>9*458

def degrees():
    for r in combinations_with_replacement(range(9),9):
        if sum(r)%2 or sum(r)>54:continue
        # Neighborhood of each vertex is triangle-free (Mantel).
        if any(sum(r[:d])>2*(d*d//4)+d*(9-d) for d in set(r)):continue
        # Top k vertices induce at most floor(k^2/3) edges (Turan).
        if any(sum(r[-k:])>2*(k*k//3)+sum(min(x,k) for x in r[:-k]) for k in range(1,10)):continue
        # A universal vertex leaves a triangle-free graph on eight.
        if r[-1]==8 and r[-2]+r[0]-2>8:continue
        yield r

def matching():
    # D=87 forces s>=4 on each of the eighteen matched endpoints.
    assert 14*(87-9)-1090==2 and -14+4*3 < -1
    assert 511+87-18*18==274
    out=[]
    for r in degrees():
        F=sum(fee(d)for d in r)
        G=sum(comb(9-d,2)for d in r)
        for D in (87,89,91): # 91 denotes all larger D as well
            for b in range(274 if D==87 else 252,351):
                if beta(b,32)>819+G:break
                other=max(306,511+D-b)
                if beta(b,14)+beta(other,18)>4383+F:continue
                out.append((r,D,b,F,G))
    print("residual rows",out)
    assert out==[((4,)*5+(7,)*4,89,252,951,54)]
    assert beta(252,14)+beta(348,18)==4383+951
    assert divmod(348,18)==(19,6)
    # For each isolate x, summing intersections over all y other than x.
    assert 18*17+5-31*9==32 > 2*15
    assert 5*(9-4)+4*(9-7)==33<14*3

step1()
matching()
print("PASS: the two extension obstructions and the K4 exclusion imply h is not nine.")

