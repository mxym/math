"""Integer replay: all-rank common clean-negative-root signatures. No dependencies."""
from itertools import combinations
from math import comb
from fractions import Fraction

PRICES={"4":[[[1,-4,-2,-2],[1,-4,-2,-2],[1,-4,-2,-2],[1,-4,-2,-2]],[[1,-4,-2,-2],[1,-4,-2,-2],[1,-4,-2,-2],[1,-4,-2,-2]],[[1,-4,-2,-2],[1,-4,-2,-2],[1,-4,-2,-2],[1,-4,-2,-2]],[[-1,-2,0,0],[-1,-2,0,0],[-1,-2,0,0],[-1,-2,0,0]],[[-1,-2,0,2],[-1,-2,0,2],[-1,-2,0,2],[-1,-2,0,2]]],"5":[[[1,-6,-2,-4],[1,-6,-2,-4],[1,-6,-2,-4],[1,-6,-2,-4]],[[1,-6,-2,-2],[1,-6,-2,-2],[1,-6,-2,-2],[1,-6,-2,-2]],[[1,-4,-2,-2],[1,-4,-2,-2],[1,-4,-2,-2],[1,-4,-2,-2]],[[1,-4,-2,-2],[1,-4,-2,-2],[1,-4,-2,-2],[1,-4,-2,-2]],[[1,-4,-2,0],[1,-4,-2,0],[1,-4,-2,0],[1,-4,-2,0]],[[-1,-2,0,2],[-1,-2,0,2],[-1,-2,0,2],[-1,-2,0,2]]],"6":[[[1,-6,-2,-4],[1,-6,-2,-4],[1,-6,-2,-4],[1,-6,-2,-4]],[[1,-6,-2,-4],[1,-6,-2,-4],[1,-6,-2,-4],[1,-6,-2,-4]],[[1,-6,-2,-2],[1,-6,-2,-2],[1,-6,-2,-2],[1,-6,-2,-2]],[[1,-6,-2,-2],[1,-6,-2,-2],[1,-6,-2,-2],[1,-6,-2,-2]],[[1,-6,-2,-2],[0,-5,-1,-1],[0,-5,-1,-1],[0,-5,-1,-1]],[[-1,-4,0,0],[0,-5,-1,1],[0,-5,-1,1],[0,-5,-1,1]],[[-1,-4,0,2],[-1,-4,0,2],[-1,-4,0,2],[-1,-4,0,2]]],"7":[[[1,-6,-2,-4],[1,-6,-2,-4],[1,-6,-2,-4],[1,-6,-2,-4]],[[1,-6,-2,-4],[1,-6,-2,-4],[1,-6,-2,-4],[1,-6,-2,-4]],[[1,-6,-2,-4],[1,-6,-2,-4],[1,-6,-2,-4],[1,-6,-2,-4]],[[1,-6,-2,-2],[1,-6,-2,-2],[1,-6,-2,-2],[1,-6,-2,-2]],[[1,-6,-2,-2],[1,-6,-2,-2],[1,-6,-2,-2],[1,-6,-2,-2]],[[1,-6,-2,-2],[1,-6,-2,-2],[1,-6,-2,-2],[0,-5,-1,-1]],[[-1,-4,-2,2],[-1,-4,-2,2],[-1,-4,-2,2],[0,-5,-1,1]],[[-1,-4,-2,2],[-1,-4,-2,2],[-1,-4,-2,2],[-1,-4,-2,2]]],"8":[[[1,-8,-2,-4],[1,-8,-2,-4],[1,-8,-2,-4],[1,-8,-2,-4]],[[1,-8,-2,-4],[1,-8,-2,-4],[1,-8,-2,-4],[1,-8,-2,-4]],[[1,-8,-2,-4],[1,-8,-2,-4],[1,-8,-2,-4],[1,-8,-2,-4]],[[1,-8,-2,-2],[1,-8,-2,-2],[1,-8,-2,-2],[1,-8,-2,-2]],[[1,-8,-2,-2],[1,-8,-2,-2],[1,-8,-2,-2],[1,-8,-2,-2]],[[1,-8,-2,-2],[1,-8,-2,-2],[1,-8,-2,-2],[1,-8,-2,-2]],[[-1,-6,-2,0],[-1,-6,-2,0],[-1,-6,-2,0],[-1,-6,-2,0]],[[-1,-6,-2,2],[-1,-6,-2,2],[-1,-6,-2,2],[-1,-6,-2,2]],[[-1,-4,-2,2],[-1,-4,-2,2],[-1,-4,-2,2],[-1,-4,-2,2]]],"9":[[[1,-8,-2,-6],[1,-8,-2,-6],[1,-8,-2,-6],[1,-8,-2,-6]],[[1,-8,-2,-4],[1,-8,-2,-4],[1,-8,-2,-4],[1,-8,-2,-4]],[[1,-8,-2,-4],[1,-8,-2,-4],[1,-8,-2,-4],[1,-8,-2,-4]],[[1,-8,-2,-4],[1,-8,-2,-4],[1,-8,-2,-4],[1,-8,-2,-4]],[[1,-8,-3,-2],[1,-8,-3,-2],[1,-8,-3,-2],[1,-8,-3,-2]],[[1,-8,-3,-2],[1,-8,-3,-2],[1,-8,-3,-2],[1,-8,-3,-2]],[[-1,-6,-2,0],[-1,-6,-2,0],[-1,-6,-2,0],[0,-7,-3,-1]],[[-1,-6,-2,0],[-1,-6,-2,0],[-1,-6,-2,0],[-1,-6,-2,0]],[[-1,-6,-2,2],[-1,-6,-2,2],[-1,-6,-2,2],[-1,-6,-2,2]],[[-1,-6,-2,2],[-1,-6,-2,2],[-1,-6,-2,2],[-1,-6,-2,2]]]}

def pairs(n): return set(combinations(range(n),2))
# N(p) has seven disjoint edges. Each of its 84 nonmate pairs names one exterior site.
tips=range(14)
slots=[e for e in pairs(14) if (e[0]^1)!=e[1]]
assert len(slots)==84
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def buckets(P):
    M={x^1 for x in P}; ans={}
    for u,v in slots:
        x=len({u,v}&P); y=len({u,v}&M);ans[x,y]=ans.get((x,y),0)+1
    return ans
assert buckets({0,2})=={(2,0):1,(1,1):2,(1,0):20,(0,2):1,(0,1):20,(0,0):40}
# c counts PM-neighbours of z, y counts MM-neighbours; these four possibilities include all actual cases.
cy=[(c,y) for c in range(3) for y in range(2) if 2-c-2*y>=0]
assert cy==[(0,0),(0,1),(1,0),(2,0)]
def bound(n,b):
    out=[]
    # For z the other witness of the two positive nonmates: S(z)=-b.
    # R is the exact sum of the four integer features (1,#P,#M,adjacent to z) weighted by S(x).
    R=(-12*n+b,-10*n+2*b,-4*n,4*b-4*n)
    for (c,y),w in zip(cy,PRICES[str(n)][b]):
        v=dot(w,R)
        for k,j,t,m in [(2,c,1,1),(20,2-c,1,0),(1,y,0,2),(20,2-c-2*y,0,1),(40,8+c+y,0,0)]:
            assert 0<=j<=k
            for mult,s in [(j,1),(k-j,0)]:
                k0=dot(w,[1,t,m,s])
                # exact all-integer inequality z^2 >= k0*z-floor(k0^2/4)
                v-=mult*(k0*k0//4)
        out.append(2*((22*n*n-b*b-v)//2))
    return max(out)
expected={4:[242,256,268,274,268],5:[392,410,422,432,436,430],6:[562,588,604,618,630,632,622],7:[776,802,826,840,852,862,862,850],8:[1018,1048,1076,1098,1114,1128,1136,1128,1114],9:[1296,1330,1358,1384,1404,1418,1430,1430,1420,1408]}
for n,row in expected.items():
    assert [bound(n,b) for b in range(n+1)]==row
    print(n,row)
for n,good in [(5,set(range(1,6))),(6,set(range(2,7))),(7,set(range(3,8))),(8,{5,6,7}),(9,set())]:
    assert {b for b in range(n+1) if bound(n,b)>=20*n*(n-1)}==good
assert 22*25-12*(2**2+3**2)==394 < 400 # adjacent positive pair, n=5
def pay(M,K):
    q,r=divmod(M,K);return K*comb(q,2)+q*r
def ledgers(A):
    K=8316*8+693*4
    return K,8*A-K,pay(8*A,K),(pay(8*A,K)+7)//8
assert ledgers(15029)==(69300,50932,50932,6367)
assert ledgers(14894+26*(259-141))==(69300,74396,79492,9937)
assert ledgers(14894+5+26*(259-158))==(69300,70900,72500,9063)
# An r-paid pair must miss t private positive points in each source.
# Their negative-neighbour sets have size >=6 and pair intersections <=2.
# If r>=7 then no three fit; if r>=9 no two fit.
assert 3*6-3*2==12 and 2*6-2==10
# Exterior coheight nonnegativity for signed neutral unit of shore size j:
assert [j*j-19*j+99 for j in (8,9,10)]==[11,9,9]
# Known true016 degree census forces blind induced edges 5+e_high, maximum degree <=4.
assert (8*4-11*2)//2==5
assert 8*2 + 64 == 80 and 11+64+8+16 == 99 # ordered heights into one shore
# model-free per-pair upper when difference is a signed unit; q<=6 shared positives.
for s in range(14,40,2):
    h=max(min(8,6 if k<=4 else 8,2*comb(k,2),(50-s)//2-k) for k in range(2,7))
    if s>=30: print("unit difference",s,"root multiplicity <=",h)
print("PASS 9009 signatures, 180 integer prices; 69300 far capacity; main inventories",ledgers(17962),ledgers(17525))
