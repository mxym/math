#!/usr/bin/env python3
"""Independent small rank, multiplicative relation and torus-direction checks."""
from random import Random


def first(p,b,m,h):
    f=[1]+[0]*(h-1)
    for i in range(1,h):
        if i%b==0:
            f[i]=f[i//b]
        if i>=m and (i-m)%b==0:
            f[i]=(f[i]-f[(i-m)//b])%p
    return f


def mul(f,g,p,h):
    v=[0]*h
    for i,x in enumerate(f[:h]):
        if x:
            for j,y in enumerate(g[:h-i]):
                if y:
                    v[i+j]=(v[i+j]+x*y)%p
    return v


def powers(f,p,h,k):
    a=[[1]+[0]*(h-1)]
    for i in range(k):
        a.append(mul(a[-1],f,p,h))
    return a


def degree_after_shift(f,s,h):
    return ([0]*s+f)[:h]


def rank(vs,p):
    basis={}
    for r in vs:
        r=list(r)
        for k,c in enumerate(r):
            if c:
                if k not in basis:
                    a=pow(c,-1,p)
                    basis[k]=[(a*z)%p for z in r]
                    break
                r[k:]=[(x-c*y)%p for x,y in zip(r[k:],basis[k][k:])]
    return len(basis)


def test_groups():
    h=192
    profiles=[(2,2,3,True),(2,4,3,True),(3,3,2,True),(5,5,2,True),
              (2,3,5,False),(2,6,5,False),(3,6,5,False),(5,10,3,False),
              (7,6,5,False)]
    eval_cols=degree_cases=ratio_cases=tests=0
    rng=Random(299193)
    for p,b,m,pure in profiles:
        f1,f2,f3 = (first(p,b,a,h) for a in (1,b,m))
        assert mul(f2,[1,p-1],p,h)==f1
        ratio_cases+=1
        k=b-1 if pure else 3
        pp,qq = powers(f1,p,h,k),powers(f3,p,h,k)
        terms=[degree_after_shift(mul(pp[u],qq[v],p,h),j,h)
               for u in range(k) for v in range(k) for j in range(3)]
        assert rank(terms,p)==len(terms),(p,b,m,rank(terms,p),len(terms))
        eval_cols+=len(terms)
        if pure:
            assert mul(pp[k],[1,p-1],p,h)==[1]+[0]*(h-1)
            assert mul(qq[k],[1]+[0]*(m-1)+[p-1],p,h)==[1]+[0]*(h-1)
            degree_cases+=1
        if k==1:
            continue
        for i in range(48):
            sensors=[]
            for j in range(2):
                a=[rng.randrange(p) for _ in range(4)]
                x=mul(a,[1,p-1],p,5) if i%3==0 else [rng.randrange(p) for _ in range(5)]
                y=[0]*5 if i%7==0 else [rng.randrange(p) for _ in range(5)]
                sensors.append((a,x,y))
            direct=[sum((mul(row[j],f,p,h) for row in sensors),[])
                    for j,f in enumerate((f1,f2,f3))]
            # Same signature class {1,2}: clear common denominator
            # 1-z with f1 as representative. Class {3} is separate.
            folded=[
                sum((mul(row[0],[1,p-1],p,5)+[0]*5 for row in sensors),[]),
                sum((row[1]+[0]*5 for row in sensors),[]),
                sum(([0]*5+row[2] for row in sensors),[]),
            ]
            assert rank(direct,p)==rank(folded,p),(p,b,m,i)
            tests+=1
    return ratio_cases,degree_cases,eval_cols,tests


def prod_sparse(a,b,p,h):
    c={}
    for (i,j),x in a.items():
        for (k,l),y in b.items():
            q=(i+k,j+l)
            if sum(q)<h:
                c[q]=(c.get(q,0)+x*y)%p
    return {q:v for q,v in c.items() if v}


def series_sparse(p,b,v,h):
    ans={(0,0):1}
    u=v
    while sum(u)<h:
        ans=prod_sparse(ans,{(0,0):1,u:p-1},p,h)
        u=b*u[0],b*u[1]
    return ans


def test_torus_substitution():
    tests=0
    # Match f_A/f_phi(A)=1-t^v through direct simultaneous
    # coefficients and check that two primitive directions do not merge.
    for p,b in ((2,3),(3,6),(5,10),(7,4),(2,4)):
        for u in ((0,1),(1,0),(1,1),(1,2),(2,3),(3,4)):
            h=77
            x=series_sparse(p,b,u,h)
            y=series_sparse(p,b,(b*u[0],b*u[1]),h)
            assert x==prod_sparse(y,{(0,0):1,u:p-1},p,h)
            v=(1,0) if u[1] else (0,1)
            z=series_sparse(p,b,v,h)
            support=[(i,j) for i in range(h) for j in range(h-i)]
            assert rank([[w.get(t,0) for t in support] for w in (x,y,z)],p)==3
            tests+=1
    return tests


def main():
    print("Rational shifts / pure-Frobenius panels / tested independent columns / sensor ranks:",
          *test_groups())
    print("Simultaneous-variable ratio and independent-direction panels:",test_torus_substitution())


if __name__=="__main__":
    main()
