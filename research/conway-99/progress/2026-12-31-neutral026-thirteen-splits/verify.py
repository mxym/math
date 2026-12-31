"""Arithmetic for the unrestricted 026 split bound. Python 3.9+, standard library."""
from functools import lru_cache
from itertools import product, permutations
from math import comb, prod
if not __debug__: raise RuntimeError("assertions required")

def det(a):
    n=len(a)
    return sum((-1)**sum(i>j for r,i in enumerate(p) for j in p[r+1:])
               *prod(a[i][j] for i,j in enumerate(p))
               for p in permutations(range(n)))

def local():
    alphabet=(-7,-3,-1,1,3,7)
    dots=(0,1,2,4,16)  # retain a potential coincidence up to sign
    assert [x for x in alphabet if abs(9+x)//2 in dots]==[-7,-1]
    assert not any(abs(14-x-y)//2 in dots for x,y in product((-7,-1),repeat=2))
    assert [x for x in alphabet if abs(-9-x)//2 in dots]==[-7,-1]
    star=[[2 if i==j else -1 for i in range(4)]for j in range(4)]
    fork=[[23,7,7,7,-1],[7,23,-1,-1,7],[7,-1,23,-1,-1],
          [7,-1,-1,23,-1],[-1,7,-1,-1,23]]
    assert det(star)%7==1 and det(fork)%7==4
    sq={i*i%7 for i in range(7)}
    assert 52*23*det(star)%7 not in sq and 52*det(fork)%7 not in sq
    print('PASS star and fork determinants, including the owner, modulo 7:',
          52*23*det(star)%7,52*det(fork)%7)
    assert {30+46+4-14*a-56 for a in (0,1)}=={24,10}
    for r in (-1,0,1,2):
        sums=(2,6) if r==-1 else (14-4*r,)
        rows=[3*z*w+z+w for z,w in product(range(-11,14,4),repeat=2)
              if abs(z+w) in sums]
        assert max(rows)==21+(0 if r==-1 else 128-64*r)
    print('PASS pair scores: 21, 149, 85, 21')

def moment(size,total):
    if not 0<=total<=7*size:return 10000
    if size==0:return 0
    q,r=divmod(total,size)
    return size*comb(q,2)+r*q

n=14
vals=tuple(range(-n,n+1,2))
@lru_cache(None)
def floor_cost(size,weight):
    return min(size*x*x-weight*x for x in vals)

def min_single(size,total):
    assert size and abs(total)<=n*size and total%2==0
    a=2*(total//(2*size))
    b=(total-a*size)//2
    return (size-b)*a*a+b*(a+2)**2

@lru_cache(None)
def bound(e,J,u,v):
    edges=52+2*e
    S=(52-2*e)*n-2*J
    best=min_single(edges,S)+min_single(169-edges,-n-S)
    if e==0:return best
    for a in range(2*S//edges-3,2*S//edges+5):
        for b in range(2*(-n-S)//(169-edges)-3,2*(-n-S)//(169-edges)+5):
            ca,cb=floor_cost(1,a),floor_cost(1,b)
            base=a*S+b*(-n-S)+edges*ca+(169-edges)*cb
            pairs=(floor_cost(2,0)-2*cb,
                   floor_cost(2,a-b)-ca-cb,
                   floor_cost(2,0)-2*ca)
            def extra(t):
                # Eleven strips, in all possible edge-count classes.
                return min((11-t+i)*pairs[0]+(t-2*i)*pairs[1]+i*pairs[2]
                           for i in range(max(0,t-11),t//2+1))
            # s edges in the central square; 0,1,2 are the only options.
            loss=min(extra(u-s)+extra(v-s)+floor_cost(4,s*(a-b))
                     -s*ca-(4-s)*cb for s in (0,1,2))
            best=max(best,base+loss)
    return best

def check(e,u,v):
    gaps=[]
    for J in range(10*n,20*n+1,2):
        ks=[]
        for K in range(2*n+1):
            # An exterior station is counted twice, once or not at all.
            for H in range(K,4*K+1):
                need=(moment(K,H)+moment(5*n-2*K,J-2*H)
                      +moment(73-5*n+K,130-4*e-J+H))
                if need<=78-9*e:
                    ks.append(K)
                    break
            if ks:break  # the upper bound decreases with K
        if not ks:continue
        top=169*n+7*n*(n-1)+(26*n+256*n-128*ks[0])//3
        gaps.append(bound(e,J,u,v)-top)
    assert gaps and min(gaps)>0
    return min(gaps)

if __name__=='__main__':
    local()
    gaps=[check(*t) for t in [(0,0,0),(1,10,10),(2,10,10),(2,10,11),(2,11,11)]]
    print('minimum integer gaps:', gaps)
    assert gaps==[363,320,27,19,11]
    assert [2*(21-5*e) for e in (3,4)]==[12,2]
    print('PASS: split caps 13,13,13,12,2 and at most one red pair per split on average')
