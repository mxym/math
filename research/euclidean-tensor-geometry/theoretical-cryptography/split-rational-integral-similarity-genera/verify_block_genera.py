#!/usr/bin/env python3
"""Exact block-lift and global sign checks; all examples are small synthetic matrices."""
from itertools import product
from math import gcd, prod
from random import Random

def mul(A,B,mod=None):
    D=[[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
    return D if mod is None else [[v%mod for v in row] for row in D]

def N(C,a,h):
    r=len(C)
    M=[[0]*(h*r) for _ in range(h*r)]
    for i in range(h-1):
        for k in range(r):
            M[i*r+k][(i+1)*r+k]=a if i>=h-3 else 1
    for i,j in product(range(r),repeat=2):
        M[(h-3)*r+i][(h-1)*r+j]=C[i][j]
    return M

def H(A,C,D,a,h):
    r=len(C)
    G=[[0]*(h*r) for _ in range(h*r)]
    for t,i,j in product(range(h),range(r),range(r)):
        G[t*r+i][t*r+j]=A[i][j]
    left,right=mul(A,C),mul(D,A)
    for i,j in product(range(r),repeat=2):
        q,rem=divmod(left[i][j]-right[i][j],a)
        assert rem==0
        G[(h-2)*r+i][(h-1)*r+j]=q
    return G

def J(r,b):
    return [[int(j==i+1 and j%b != 0) for j in range(r)] for i in range(r)]

def upper_checks():
    rng=Random(4228)
    lifts=0
    for p in (2,3,5,7):
        gl=[[[x,y],[z,t]] for x,y,z,t in product(range(p),repeat=4) if (x*t-y*z)%p]
        for _ in range(60):
            A=rng.choice(gl)
            x,y=A[0]; z,t=A[1]
            inv=[[v*pow(x*t-y*z,-1,p)%p for v in row] for row in [[t,-y],[-z,x]]]
            C=[[rng.randrange(-20,21) for _ in range(2)] for _ in range(2)]
            D=mul(mul(A,C,p),inv,p)
            for h in (3,4,6):
                G=H(A,C,D,p,h)
                assert mul(G,N(C,p,h))==mul(N(D,p,h),G)
                lifts+=1
    orbits=0
    for p in (3,5,7,11,13):
        C=J(2,2)
        family=[[[a,b],[c,d]] for a,b,c,d in product(range(p),repeat=4) if (a*d-b*c)%p]
        forms={}
        for A in family:
            a,b=A[0]; c,d=A[1]
            t=(a*d-b*c)%p
            inverse=[[x*pow(t,-1,p)%p for x in row] for row in [[d,-b],[-c,a]]]
            D=tuple(tuple(row) for row in mul(mul(A,C,p),inverse,p))
            forms.setdefault(D,set()).add(t)
        square={x*x%p for x in range(1,p)}
        assert all(S==square or S.isdisjoint(square) and len(S)==len(square) for S in forms.values())
        # Sign quotient glues local labels iff -1 is not already a square.
        count=len(set(frozenset(S|{p-x for x in S}) for S in forms.values()))
        assert count==(2 if p%4==1 else 1)
        orbits+=len(forms)
    print(f"block matrices: {lifts} exact integral intertwiner identities, {orbits} finite conjugates audited")

def CRT(values,moduli):
    q=prod(moduli)
    return sum(x*(q//p)*pow(q//p,-1,p) for x,p in zip(values,moduli))%q

def square_cases():
    total=0
    for m in range(2,161):
        q=m
        while q%3==0:
            q//=3
        a=3*q
        a_squares={x*x%a for x in range(a) if gcd(x,a)==1}
        m_squares={x*x%m for x in range(m) if gcd(x,m)==1}
        for u in range(1,m):
            if gcd(u,m)!=1:
                continue
            ok3=(q==m or u%3==1)
            v=CRT((u,1),(q,3)) if q>1 else 1
            assert (ok3 and (v in a_squares or -v%a in a_squares))==(u in m_squares)
            if q>1:
                assert -v%a not in a_squares
            total+=1
    # One exact 18x18 nilpotent genus with abstract group C2 x C3 x C6.
    primes=(5,7,13)
    orders=(2,3,6)
    r=6
    local=[J(r,b) for b in orders]
    a=prod(primes)
    C=[[CRT([L[i][j] for L in local],primes) for j in range(r)] for i in range(r)]
    reps=[]
    for p,b in zip(primes,orders):
        assert pow(p-1,(p-1)//b,p)==1
        d={}
        for u in range(1,p):
            d.setdefault(pow(u,(p-1)//b,p),u)
        assert len(d)==b
        reps.append(tuple(d.values()))
    labels=set()
    count=0
    for residues in product(*reps):
        u=CRT(residues,primes)
        A=[[int(i==j)*(u if i==0 else 1) for j in range(r)] for i in range(r)]
        D=[[v%a for v in row] for row in mul(mul(A,C),[[int(i==j)*(pow(u,-1,a) if i==0 else 1)
                       for j in range(r)] for i in range(r)])]
        G=H(A,C,D,a,3)
        assert mul(G,N(C,a,3))==mul(N(D,a,3),G)
        labels.add(tuple(pow(v,(p-1)//b,p) for v,p,b in zip(residues,primes,orders)))
        count+=1
    assert len(labels)==count==36
    print(f"homogeneous genus: {count} distinct C2 x C3 x C6 labels, {total} unit-square reduction cases")

def parity_tests():
    # Build small presentations by conjugating diagonal relations with invertible
    # integer row operations; compare modular power tests with enumeration.
    rng=Random(31571)
    tested=0
    for trial in range(40):
        all_groups=[]
        signs=[]
        for p in (5,7):
            units=range(1,p)
            d=p-1
            s=2
            ds=[rng.choice([i for i in range(1,d+1) if d%i==0]) for _ in range(s)]
            # U acts via left row shear; U^{-1} produces relation columns.
            c=rng.randrange(-5,6)
            U=[[1,c],[0,1]]
            Ui=[[1,-c],[0,1]]
            columns=[(Ui[0][j]*ds[j],Ui[1][j]*ds[j]) for j in range(s)]
            gens=[tuple(pow(x,e,p) for e in col) for col in columns for x in units]
            sphere={(1,1)}
            for g in gens:
                sphere={(a*pow(g[0],k,p)%p,b*pow(g[1],k,p)%p) for a,b in sphere for k in range(d)}
            def form(x,y):
                return (pow(x*pow(y,c,p)%p,d//ds[0],p),pow(y,d//ds[1],p))
            expected=[((x,y),form(x,y)) for x,y in product(units,repeat=2)]
            for xy,label in expected:
                assert (label==(1,1))==(xy in sphere)
            all_groups.append((p,expected,sphere))
            signs.append([form(p-1,1),form(1,p-1)])
        # Explicit global signs only, never one sign choice independently per prime.
        admiss_label={tuple(prod(signs[i][j][k] for j in range(2) if mask>>j&1)%p
                          for i,(p,_,_) in enumerate(all_groups) for k in range(2)) for mask in range(4)}
        for (u,ul),(v,vl) in product(all_groups[0][1],all_groups[1][1]):
            brut=any(all(tuple(x*(-1 if mask>>j&1 else 1)%p for j,x in enumerate(w)) in S
                         for w,(p,_,S) in zip((u,v),all_groups)) for mask in range(4))
            assert brut==((ul+vl) in admiss_label)
            tested+=1
    print(f"tame monomial coordinates and shared signs: {tested} explicit comparisons")

def eigen_tests():
    from math import comb
    rng=Random(95536)
    def star(sequence):
        f=[1]
        for root in sequence:
            f=[b-root*a for a,b in zip(f+[0],[0]+f)]
        return f
    def zeros(f):
        n=len(f)-1
        M=1+max(map(abs,f))
        def left(u):
            v=2*u+1
            g=[sum(f[j]*comb(j,k)*v**(j-k)*2**(n-j+k) for j in range(k,n+1)) for k in range(n+1)]
            active=[x>0 for x in g if x]
            return n-sum(a!=b for a,b in zip(active,active[1:]))
        ans=[]
        for k in range(1,n+1):
            lo,hi=-M,M
            while lo<hi:
                v=(lo+hi)//2
                if left(v)>=k:
                    hi=v
                else:
                    lo=v+1
            ans.append(lo)
        return ans if star(ans)==f else None
    total=0
    for n in range(1,11):
        for _ in range(32):
            roots=sorted(rng.choice([0,rng.randrange(-70,71),rng.randrange(-1,2)])
                         for _ in range(n))
            assert zeros(star(roots))==roots
            # Multiply by 1+X^2 to test rejection independent of the ranking oracle.
            f=star(roots)
            assert zeros([a+b for a,b in zip(f+[0,0],[0,0]+f)]) is None
            total+=1
    print(f"exact split-spectrum recognition: {total} split and {total} nonsplit characteristic polynomials")

if __name__=='__main__':
    upper_checks()
    square_cases()
    parity_tests()
    eigen_tests()
