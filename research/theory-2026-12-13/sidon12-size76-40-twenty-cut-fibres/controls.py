"""Three literal 20-cut controls and the fourth/cubic constants."""
from collections import Counter
from itertools import combinations
from functools import reduce
from operator import xor

def Walsh(S,t):
    return sum(1-2*((x&t).bit_count()%2)for x in S)
def planes(S):
    return [p for p in combinations(S,4)if reduce(xor,p)==0]
def sign(t):
    return (-1)**((t//4)%2)
def inverse(R,x):
    return sum(sign(R[t])*(1-2*((t&x).bit_count()%2))for t in range(256))

assert (20**4-64*20**2+768)//512==264
assert (20**3-16*20)//512==15
for m in (0,4,8,20):
    assert m**4==64*m*m-384*(1-sign(m)) + 512*264*(m==20)
    assert m**3==(40+24*sign(m))*m + 512*15*(m==20)

P=[195,204,240,1,2,4,8,16,32,64,128,0]
assert not planes(P) and not reduce(xor,P)
for name,I in [("accept",[0,15,84,121,162,185,222,231]),
               ("affine",[0,25,39,77,83,124,170,246]),
               ("reject",[0,234,53,223,75,231,146,62])]:
    assert not reduce(xor,I) and len(set(I))==8
    T=P+[256+x for x in I]
    assert max(Counter(x^y for x,y in combinations(T,2)).values())<=2
    assert len(planes(T))==(0 if name=="affine" else 2)
    R=[Walsh(T,t)for t in range(512)]
    assert all(not x%4 for x in R)
    assert all(sign(R[t])==sign(R[t+256])for t in range(256))
    J=[inverse(R,x)for x in range(256)]
    H={x for x,v in enumerate(J)if v}
    assert len(H)==64 and all(abs(v)==32 for v in J if v)
    print(name,"internal",len(planes(I)),"D",len(planes(T)),"256J(0)",J[0],"max",max(map(abs,R[1:])))
    if name=="reject":
        assert len(planes(I))==2 and max(abs(R[192]),abs(R[448]))==12
        print("offending extensions",R[192],R[448])
        continue
    assert not planes(I) and J[0]==(0 if name=="affine" else 32) and max(map(abs,R[1:]))==8
    h=min(H)
    H={x^h for x in H}
    assert {x^y for x in H for y in H}==H
    print("offset",h)
    for U in (I,P):
        occupied=Counter(min(x^h for h in H)for x in U)
        assert len(occupied)==4 and all(x%2 for x in occupied.values())
        assert all(sum((x^y^h)in H for y in U)%2==1 for x in U)
        for x in U:
            b=256 if U is I else 0
            d=sum((x+b)in F for F in planes(T))
            assert sum(J[x^y]for y in U)==32*(1+2*d)
        print("cell",len(U),"sizes",sorted(occupied.values()))
