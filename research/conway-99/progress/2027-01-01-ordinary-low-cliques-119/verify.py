"""Full-partner degree accounting at a saturated 13-tip ordinary star."""
from itertools import combinations,product
from math import comb
if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def L(x):
    return comb(x,2)-max(0,x-6)

def rows(p,h,l):
    # p is 1 for a tip whose mate is active; h and l count incident loads 4 and 2.
    for a in range(1 if p else 11,24):
        for r in range(a+1):
            for c in range(max(2,h+l),13-p-r):
                loads=[4]*h+[2]*l+[3]*(c-h-l)
                if sum(loads)!=3*a-r or 3*a>L(c+r) or 3*a-2*r>L(c):continue
                needs=[max(0,2*n-c+1) for n in loads]
                if any(need>min(r,n) for need,n in zip(needs,loads)):continue
                if sum(needs)>2*r:continue
                yield a,r,c

def verify():
    assert 3*115-6*38==117
    assert [(i,(i-3)*(i-4)//2)for i in range(1,6)]==[(1,3),(2,1),(3,0),(4,0),(5,1)]
    assert [(a,b,c,d) for a,b,d in product(range(2),range(39),range(2))
            for c in [38-a-b-d] if c>=0 and 2*a+3*b+4*c+5*d==115 and a+d==1]==[(1,35,2,0)]

    eq={};less=[]
    for p,h,l in product(range(2),range(3),range(2)):
        base=24+9*(1-p)+2*(h-l)
        eq[p,h,l]=[]
        for a,r,c in rows(p,h,l):
            val=3*a+r-base
            if val<0:less.append((val,p,h,l,a,r,c))
            if not val:eq[p,h,l].append((a,r,c))
    assert less==[(-3,0,2,0,11,1,10)]
    assert 24*12+33+2*(4-2)==3*92+46+3
    assert eq[1,0,0]==[(6,6,4),(7,3,6),(8,0,8)]
    assert eq[1,1,0]==[(8,2,7)]
    assert eq[1,0,1]==[(6,4,5),(7,1,7)]
    assert eq[1,1,1]==[]

    # Every neighbour of a degree-four tip lies with every other in its K4.
    assert comb(4,2)==6
    # v has degree seven and four low neighbours: a low-v pair of load
    # three uses all six of v's other partners, excluding the low tip's mate.
    # Independently enumerate how the two low-load ends and the eight regular tips split.
    pops=[]
    for q in range(3):
        for w in range(9):
            for b in range(9-w):
                t=8-w-b
                if 11+16+6*(2-q)+7*q+6*t+7*b+8*w!=92:continue
                assert t==3+q+w and b==5-q-2*w and w<=2
                assert 4*t>3*(2+q)+4*w+t
                pops.append((q,w,t,b))
    assert len(pops)==8
    print('PASS: exceptional row',less[0],'; population splits',pops)
    neighborhoods()
    print('PASS: P=118 is impossible; P>=119.')
# Cross-check all high-neighbourhood multisets without using the final sharp high-incidence sum.
def neighborhoods():
    from itertools import combinations_with_replacement
    for q,w in product(range(3),range(3)):
        b=5-q-2*w
        if b<0:continue
        n=3+q+w
        caps=[10]+[8]*w+[7]*(2+q)
        count=0
        for slots in combinations_with_replacement(list(combinations(range(n),4)),n):
            count+=1
            for i,c in enumerate(caps):
                used=[s for s in slots if i in s]
                if not used:continue
                # Besides the low partners, each member of these cliques is full at i.
                partners=set().union(*used)-{i}
                if len(used)+len(partners)>c:break
                if c==7 and len(used)+len(partners)==7:
                    # Some mate pair inside this 7-set must avoid all its low tips.
                    # Two high tips in the same listed clique cannot be mates.
                    if not any(not any(u in s and v in s for s in used)
                               for u,v in combinations(partners,2)):break
            else:raise ValueError((n,q,w,slots))
        print('cross-check',q,w,n,count)
if __name__=='__main__':verify()

