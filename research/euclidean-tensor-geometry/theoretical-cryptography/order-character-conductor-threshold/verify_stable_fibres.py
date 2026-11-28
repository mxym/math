#!/usr/bin/env python3
"""Direct congruence counts and principal-product Smith checks."""
from itertools import product
from math import prod
from random import Random

def v(x,p,k=1000):
    if x==0:
        return k
    t=0
    while x%p==0:
        x//=p; t+=1
    return min(t,k)

def monogenic():
    checks=values=0
    for p,roots in [(2,(0,2)),(2,(1,9)),(2,(0,1,2)),(2,(0,2,4)),
                    (2,(-1,1,2,4)),(3,(0,3)),(3,(-3,0,3)),(5,(0,5)),
                    (7,(-2,-1,2)),(7,(0,1,8))]:
        der=[prod(a-b for b in roots if a!=b) for a in roots]
        c=max(v(a,p) for a in der)
        for k in range(max(1,2*c),max(1,2*c)+3):
            q=p**k
            got=sum(prod((u-a)%q for a in roots)%q==0 for u in range(q))
            representatives={a%(p**(k-c)):t for a,t in zip(roots,der)}
            expect=sum(p**min(c,v(t,p)) for t in representatives.values())
            assert got==expect
            checks+=1
            values+=q
    return checks,values

def fans():
    checks=tuples=0
    for p,d,e in [(2,1,1),(2,1,2),(2,2,3),(2,0,3),(3,1,2),(5,1,1)]:
        c=max(d,e)
        for k in range(2*c,2*c+3):
            q=p**k
            A=[x for x in range(q) if (x*x-p**d*x)%q==0]
            B=[y for y in range(q) if (y*y-p**e*y)%q==0]
            native=[(x,y) for x,y in product(A,B) if x*y%q==0]
            classes={}
            for a,b in [(0,0),(p**d,0),(0,p**e)]:
                base=(a%(p**(k-c)),b%(p**(k-c)))
                H=p**c
                # With basis 1,p^d e_1,p^e e_2, direct derivation eq.
                ker=sum((2*a-p**d)*u%H==0 and (2*b-p**e)*z%H==0 and (b*u+a*z)%H==0
                        for u,z in product(range(H),repeat=2))
                if base in classes:
                    assert classes[base]==ker
                classes[base]=ker
            assert len(native)==sum(classes.values())
            assert set((a%(p**(k-c)),b%(p**(k-c))) for a,b in native)==set(classes)
            checks+=1
            tuples+=len(A)*len(B)
    return checks,tuples

def ramified():
    total=0
    for p,c in product((2,3,5),range(4)):
        for k in (2*c+1,2*c+2):
            q=p**k
            b=p**(2*c+1)
            sol=sum((x*x-b)%q==0 for x in range(q))
            assert sol==(p**c if k==2*c+1 else 0)
            total+=q
    return total

def simultaneous():
    rng=Random(58814)
    trials=0
    for p,c in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,1)]:
        q=p**c
        for _ in range(80):
            r=4
            n=3
            A=[[[rng.randrange(q)*p**rng.randrange(c+1)%q for _ in range(r)]
                   for _ in range(n)] for _ in range(3)]
            count=[None]*r
            def descend(B,I,base):
                if not B or not B[0]:
                    for x in I:
                        count[x]=p**base
                    return
                xset={}
                for s in I:
                    b,i,j=min((v(z[s],p,c),i,j) for i,row in enumerate(B) for j,z in enumerate(row))
                    xset.setdefault((b,i,j),[]).append(s)
                for (b,i,j),J in xset.items():
                    if b==c:
                        for s in J:
                            count[s]=p**(base+c*len(B[0]))
                    else:
                        z=p**b
                        u=[pow(B[i][j][s]//z,-1,q) if s in J else 0 for s in range(r)]
                        N=[]
                        for a,row in enumerate(B):
                            if a==i:
                                continue
                            out=[]
                            for t,x in enumerate(row):
                                if t==j:
                                    continue
                                out.append([(x[s]-(B[a][j][s]//z)*u[s]*B[i][t][s])%q if s in J else 0
                                            for s in range(r)])
                            N.append(out)
                        descend(N,J,base+b)
            descend(A,list(range(r)),0)
            for s in range(r):
                brute=sum(all(sum(y[s]*x for y,x in zip(row,xs))%q==0 for row in A)
                          for xs in product(range(q),repeat=n))
                assert brute==count[s]
                trials+=1
    return trials

def main():
    a,b=monogenic()
    d,e=fans()
    print(f"split boundary and stable fibres: {a+d} exact congruence counts, {b+e} evaluated candidates")
    print(f"nonsplit sharp boundary: {ramified()} quadratic residues tested")
    print(f"simultaneous principal-ring Smith: {simultaneous()} coordinate kernel counts")

if __name__=="__main__":
    main()
