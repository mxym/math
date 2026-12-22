#!/usr/bin/env python3
"""Two exact Lee-budget tests on four projective lines. Python standard library."""
from itertools import combinations,product

def directions(d):
    out=[]
    for a,b in [(1,i) for i in range(7)]+[(0,1)]:
        q=(a*a*d[0]+b*b*d[1])%7
        if not q: continue
        norm=1 if q in (1,2,4) else 5
        s=next(z for z in (1,2,3) if z*z*q%7==norm)
        out.append((a*s%7,b*s%7,norm))
    return out

def kernel(P):
    # Binary third symmetric tensor in a fixed common basis. Free coordinates size 1 or 2.
    M=[[x**(3-i)*y**i%7 for x,y,n in P] for i in range(4)]
    piv=[]
    for j in range(len(P)):
        i=len(piv)
        if i==4:break
        r=next((r for r in range(i,4) if M[r][j]),None)
        if r is None:continue
        M[i],M[r]=M[r],M[i]
        M[i]=[(a*pow(M[i][j],-1,7))%7 for a in M[i]]
        for h in range(4):
            if h!=i:
                c=M[h][j]
                M[h]=[(a-c*b)%7 for a,b in zip(M[h],M[i])]
        piv.append(j)
    assert len(piv)==4
    free=[j for j in range(len(P)) if j not in piv]
    for f in product(range(7),repeat=len(free)):
        co=[0]*len(P)
        for j,k in zip(free,f):co[j]=k
        for i,j in enumerate(piv):co[j]=-sum(M[i][k]*v for k,v in zip(free,f))%7
        if all(co):
            assert all(sum(w*x**(3-i)*y**i for w,(x,y,n) in zip(co,P))%7==0 for i in range(4))
            yield co

opt={}; invisible=[]
for a,b in product(range(-9,10),range(-48,49)):
    if (a+3*b)%7 or 5*abs(a)+abs(b)>48:continue
    k=(a+3*b)//7
    if k%7 and 5*abs(a)+abs(b)<=20:
        opt.setdefault(k%7,set()).add((abs(a),abs(b),0,(k+b)%7))
    if not k%7 and (a or b):invisible.append((5*abs(a)+abs(b),a,b))
assert min(z[0] for z in invisible)==16
assert {(abs(a),abs(b))for c,a,b in invisible if c==16}=={(3,1)}
assert all(b%7 for c,a,b in invisible)
survivors=set();least=99; tested=0
for d in [(1,1),(1,3),(1,0),(3,0)]:
    for n in (5,6):
        for P in combinations(directions(d),n):
            for co in kernel(P):
                tested+=1
                least=min(least,sum(min(k,7-k)for k in co))
                choices=[]
                for (x,y,m),k in zip(P,co):
                    if m==5:opts=opt.get(k,[])
                    else:opts=[(0,0,7*abs(l),0)for l in (-2,-1,1,2) if (k+l)%7==0]
                    choices.append(opts)
                for z in product(*choices):
                    A,B,C,ss=zip(*z)
                    if 5*sum(A)+sum(B)+sum(C)>48:continue
                    if not any(sum(v*p[i]for v,p in zip(ss,P))%7 for i in (0,1)):
                        survivors.add((sum(A),sum(B),sum(C)))
assert least==8,least
assert survivors=={(1,16,14),(2,10,28),(3,15,14),(4,28,0)},survivors
print('PASS:',tested,'five/six-support normalized pure-cubic kernel words, minimum Lee weight',least)
print('PASS: 5*delta+T+C<=48, nonempty quotient signatures',sorted(survivors))
print('Empty secondary support allows zero or exactly (9,3,0).')
