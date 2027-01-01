"""Integer check of the short-field separation, incidence debits and endpoint budgets."""
from itertools import product

# g is different from the Fano parents. Values are g.a,g.(-b).
fano=(-4,-2,-1,1,2,4)
ordinary=tuple(range(-4,5))  # mixed Fano/ordinary products
two=[(a,b)for a,b in product(fano,repeat=2) if a+b==4]
mixed=[(a,b)for a,b in product(fano,ordinary) if a+b==5]
assert two==[(2,2)]
assert set(mixed)=={(1,4),(2,3),(4,1)}
for a,b in mixed:
    if b<2:
        # g.D=-b and Z=g-V, V=f-D. Any double must be on D.
        assert 12-b-7==4
# On a weak terminal, include all signs for the two ordinary products.
for m in (1,2):
    for a,b in product(ordinary,repeat=2):
        if a+b==7-m:
            assert max(abs(a),abs(b))>=3

def base(f,h):
    return 1976524+292*(f*(f-1)//2-h+2*f)-18600*f

def endpoint(joint,fmax,n=None,no026=False):
    best=None;min4=None;feasible=set();num=0
    for f in range(fmax+1):
        hmax=0 if no026 else min(f*(f-1)//2,{26:13,25:28}.get(f,3*f//2))
        for h in range(hmax+1):
            if f==26 and 10<=h<=12:continue
            for N in ([n]if n is not None else range(1+joint//13)):
                t=joint-13*N
                if t<0 or (no026 and t):continue
                slack=2399*joint-base(f,h)-964*N
                if slack<0:continue
                assert slack<9506
                for bn in range(f+1):
                    w=slack//292-(f-bn)
                    if w<0:continue
                    for m3 in range(w+1):
                        for u in range(w-m3+1):
                            degree=1 if f==26 else 3
                            # take only selected strong degrees forced by the total
                            demand=max(0,(4*f-100)*bn+max(0,2*h-degree*(f-bn)))
                            m4=max(0,demand-m3)
                            # 4(3L20+L22) >= 28F+12h+4M4-6U
                            value=(28*f+12*h+4*m4-6*u+3)//4
                            if best is None or value<best:best=value
                            if min4 is None or m4<min4:min4=m4
                            feasible.add((f,N));num+=1
    print('front',joint,fmax,n,sorted(feasible),num,'M4 >=',min4,'bank >=',best)
    return feasible,min4,best

assert endpoint(667,26)==({(26,0)},115,336)
assert endpoint(670,25,0)==({(25,0)},38,285)
assert endpoint(670,25,1)==({(25,1)},50,305)
assert endpoint(673,24)==({(24,0)},0,273)
assert endpoint(13*61,8,61,True)==({(8,61)},0,41)
print('PASS disjoint neutral payments and all five budgets')
