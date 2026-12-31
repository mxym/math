"""A hereditary 13-vertex obstruction in the red-pair model. Standard library."""
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys,hashlib,runpy

if not __debug__:
    raise RuntimeError('assertions required')
here=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'2026-12-31-neutral026-thirteen-splits'/'verify.py'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='db7f3340f944b4163237967a5116194942f65c34b6ba12d20bda0dc2227dc951'
d=runpy.run_path(str(src))
n=13
# Same functions, nearest bracketing values now odd.
def odd(size,total):
    assert abs(total)<=n*size and (total-size*n)%2==0
    x=(total+n*size)//(2*size)*2-n
    y=(total-size*x)//2
    return (size-y)*x*x+y*(x+2)**2
D=d['bound'].__wrapped__.__globals__
D['n']=13
D['vals']=tuple(range(-13,14,2))
D['min_single']=odd
D['floor_cost'].cache_clear()
D['bound'].cache_clear()
moment=D['moment']
def debit(e,u,v):
    costs=[]
    for J in range(10*n,20*n+1,2):
        lo=D['bound'](e,J,u,v)
        for K in range(2*n+1):
            if not any(moment(K,H)+moment(5*n-2*K,J-2*H)+moment(73-5*n+K,130-4*e-J+H)
                       <=78-9*e for H in range(K,4*K+1)):
                continue
            costs.append(3*lo-3*169*n-21*n*(n-1)-26*n+26+128*K)
            break
    assert costs
    return (min(costs)+31)//32

def disjoint():
    # Independent signs and every location of the possible single small product.
    count=[0,0];pairs=list(combinations(range(3),2))
    for small in range(-1,9):
        for y in product((-1,1),repeat=9):
            x=[[y[j]*(1 if j==small else 3) for j in range(i,i+3)]for i in (0,3,6)]
            if any(abs(x[i][a]+x[i][b]+x[j][a]+x[j][b]) not in (0,2,4,8)
                   for (i,j),(a,b) in product(pairs,repeat=2)):continue
            count[int(small!=-1)]+=1
            M=[[4*(i==j)-sum(x[k][i]*x[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
            assert d['det'](M)%7==3
    assert count==[0,72]
    print('admissible rectangles before determinant:',count)
def cycles(k,minimum=3):
    if not k:yield ()
    for v in range(minimum,k+1):
        if v!=4:
            for tail in cycles(k-v,v):yield (v,)+tail
def lower(c,r):
    inside=sum(0 if s==3 else 5 if s==5 else 9 if s==6 else 2*s for s in c)
    # If r=4, both the star and the path force three pairs.
    return inside+2*comb(c.count(3),2)+(8 if 5 in c else 0)+max(0,r-2)+max(0,r-3)

if __name__=='__main__':
    assert max(3*a*b+a+b for a,b in product(range(-11,14,4),repeat=2)if abs(a+b)==2)==5
    out=[debit(*case) for case in [(0,0,0),(1,10,10),(2,10,10),(2,10,11),(2,11,11)]]
    print('8b-Y lower bounds',out)
    assert out==[91,90,65,63,63]
    disjoint()
    L=[[2 if i==j else 0 if (i-j)%5 in (1,4) else -1 for j in range(5)]for i in range(5)]
    assert all(sum(row)==0 for row in L) and d['det']([r[:4]for r in L[:4]])==5
    assert all(sum(x)%7 for x in product((-3,3),repeat=5))
    ys=[min(lower(c,r) for r in ([0]if b==13 else range(1,14))for c in cycles(13-r))for b in (12,13)]
    print('Y minima at 12 and 13 red edges:',ys)
    assert all(8*b-y<90 for b,y in zip((12,13),ys))
    print('PASS: at most twelve splits when e=0 or 1')
