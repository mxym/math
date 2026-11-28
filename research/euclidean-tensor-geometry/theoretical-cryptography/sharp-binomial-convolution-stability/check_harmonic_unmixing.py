from fractions import Fraction as F
from math import comb
from random import Random

def add(z,w):
    return z[0]+w[0], z[1]+w[1]

def mul(z,w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]

def times(z,q):
    return z[0]*q,z[1]*q

def power(z,h):
    q=(1,0)
    for _ in range(h):
        q=mul(q,z)
    return q

def interpolate(xs,ys,h):
    ans=[(0,0) for j in xs]
    for t,x in enumerate(xs):
        p=[F(1)]
        for j,v in enumerate(xs):
            if j==t:
                continue
            out=[F(0)]*(len(p)+1)
            for s,a in enumerate(p):
                out[s]-=v*a/(x-v)
                out[s+1]+=a/(x-v)
            p=out
        for s,a in enumerate(p):
            ans[s]=add(ans[s],times(ys[t],a))
    assert not any(z!=(0,0) for z in ans[h+1:])
    return ans[:h+1]

rnd=Random(26651)
panels=values=overlaps=excluded=0
for panel in range(18):
    # (projected reference step, real part of reference zero, multiplicity).
    usual=[(F(1),F(2),2),(F(3),F(2),2),(F(15),F(2),1),
           (F(5,3),F(2),1),(F(3),F(-2),1),(F(2),F(2),1)]
    data=usual if panel==0 else usual[:4]+[(F(rnd.randint(1,12),rnd.randint(1,4)),
                    F(-x),rnd.randint(1,2)) for x in range(1,4)]
    polar=[]
    for i,(s,R,m) in enumerate(data):
        polar.append([(R+F(rnd.randint(-40,40),12323),
                       1/(s+F(rnd.randint(-40,40),15323))) for _ in range(m)])
    Q=1
    for s,R,_ in data:
        for t,T,_ in data:
            Q*=(s/t).denominator
    H=7
    ells=[1+2*Q*j for j in range(H+1)]
    found={}
    for i in sorted(range(len(data)),key=lambda i:-data[i][0]):
        s,R,_=data[i]
        sharing={j:t/s for j,(t,T,_) in enumerate(data)
                 if T==R and (t/s).denominator==1 and (t/s).numerator%2}
        overlaps+=len(sharing)-1
        for j,(t,T,_) in enumerate(data):
            if T==R and (t/s).numerator%2 and (t/s).denominator%2 and (t/s).denominator>1:
                # A fractional odd ratio can share another harmonic.
                assert (t/s*(t/s).denominator).denominator==1
                excluded+=1
        for h in range(H+1):
            Z=[]
            for ell in ells:
                acc=(0,0)
                for j,(t,T,_) in enumerate(data):
                    odd=ell*t/s
                    if odd.denominator!=1 or not odd.numerator%2 or T!=R:
                        continue
                    for Rnear,Inear in polar[j]:
                        acc=add(acc,power((Rnear,odd*Inear),h))
                Z.append(acc)
            coeff=interpolate(ells,Z,h)
            for q,z in enumerate(coeff):
                comp=power((0,1),q)
                real=z[0] if q%2==0 else z[1]
                assert (z[1] if q%2==0 else z[0])==0
                A=real/((comp[0] if q%2==0 else comp[1])*comb(h,q))
                for j,v in sharing.items():
                    if j!=i:
                        A-=v**q*found[j,h-q,q]
                assert A==sum(x**(h-q)*y**q for x,y in polar[i])
                found[i,h-q,q]=A
                values+=1
    panels+=1
assert overlaps and excluded
print("harmonic panels / mixed moment values / full overlaps / avoided fractional overlap:",panels,values,overlaps,excluded)
