"""Exact arithmetic companions; graph implications are proved in README.md."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

def gram(k,t):
    # Basis b, D_T, d, j, D_R for any actual independent-shore difference.
    return [[37,14-k,k,-33,38],
            [14-k,2*k*k+21*k,-7*k,-11*k,8*k-14],
            [k,-7*k,2*k,0,0],
            [-33,-11*k,0,99,-44],
            [38,8*k-14,0,-44,116-14*t]]

def ip(M,a,b): return sum(ai*bj*M[i][j] for i,ai in enumerate(a) for j,bj in enumerate(b))
def norm(M,a): return ip(M,a,a)

j=[0,0,0,1,0]; d=[0,0,1,0,0]
v0=[1,-1,-4,0,0]; v=[1,-1,-4,-1,0]
a=[0,1,4,1,0]; g=[1,1,3,1,0]; y=[1,1,3,1,-1]
for k in [7,8,10]:
    for t in range(5):
        M=gram(k,t); assert M==list(map(list,zip(*M)))
        assert norm(M,v0)==9+2*k*k-9*k
        assert ip(M,v0,j)==11*(k-3) and ip(M,v0,d)==0
        assert norm(M,a)==99+2*k*k-25*k
        assert norm(M,v0)=={7:44,8:65,10:119}[k]
        assert norm(M,v)=={7:55,8:54,10:64}[k]
        if k==10:
            assert norm(M,g)==88 and ip(M,g,j)==-44
            assert norm(M,y)==84-14*t and ip(M,y,j)==ip(M,y,d)==0
            assert ip(M,g,[0,0,0,0,1])==60
assert 7*(3-2)*8==56
assert 27-(56-8)//2==3
print("PASS signed energy/orthogonality for three half-distances and five cross counts")

def height_pop(k,umax):
    n=99-2*k
    good=[]
    for ns in product(range(n+1),repeat=umax):
        n0=n-sum(ns)
        if n0<0: continue
        ii=[n0,*ns]
        if sum(h*x for h,x in enumerate(ii))==10*k and sum(comb(h,2)*x for h,x in enumerate(ii))==k*(k-7):
            good.append(tuple(ii))
    return good
assert height_pop(7,1)==[(15,70)]
assert height_pop(8,2)==[(11,64,8)]
allowedU=[]
for b0,b2 in product(range(12),range(9)):
    b1=29-b0-b2
    if 0<=b1<=64 and b1+2*b2==32:
        allowedU.append((b0,b2))
assert allowedU==[(t,t+3) for t in range(6)]
print("PASS 014 blind count; 016 double and positive-site populations")

# For a given root pair with h common opposite neighbors: index categories
# 0=neither, 1=first, 2=second, 3=both. The inverse must be a matching.
def root_choices(k,h):
    labels=[0]*(k-8+h)+[1]*(4-h)+[2]*(4-h)+[3]*h
    assert len(labels)==k
    tot=[0,0,0]
    for a,b in combinations(labels,2):
        if 3 not in (a,b) and not a&b: tot[int(a!=0)+int(b!=0)]+=1
    return tot
assert root_choices(7,2)==[0,4,4]
for k,lo,hi in [(8,20,24),(10,15,30)]:
    for H in range(lo,hi+1):
        n2=H; n1=6*k-2*H; n0=comb(k,2)-n1-n2
        r=[sum(n*root_choices(k,h)[i] for n,h in zip([n0,n1,n2],range(3))) for i in range(3)]
        assert r==([H,288-4*H,112+2*H] if k==8 else [165+H,840-4*H,300+2*H])
print("PASS numbers of matching root keys (not numbers of full swaps)")

def dotprod_mask(X,Z): return (X&Z).bit_count()
# At a positive of z=(R-R') on one shore there are at most two positives
# on the opposite shore. Enumerate all row choices in their signed support.
for npos,nneg in product(range(3),repeat=2):
    for N in range(1<<(npos+nneg)):
        plus=(1<<npos)-1
        s=dotprod_mask(N,plus)-dotprod_mask(N,((1<<(npos+nneg))-1)^plus)
        if s==2: assert npos==2 and N==plus
        if s==-2: assert nneg==2 and not (N&plus)
assert (10-4)//2==3
assert [k for k in range(7,23) if 6*k>35+k*(k-7)]==[7,8,9]
upper=[]
for ell in range(8):
    projected=F(14*(6492-665*ell),9*(1932-265*ell))
    den=projected+F(44,9)-12
    upper.append(int(10//den) if den>0 else None)
assert upper==[None]*5+[9,2,0]
print("PASS 020 inverse equality patterns; all-rank extreme intersection <=12; caps",upper)
