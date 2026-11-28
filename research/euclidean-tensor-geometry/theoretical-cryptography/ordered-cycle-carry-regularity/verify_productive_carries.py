"""Exact finite-word, local obstruction and commuting Jordan fixtures."""
from fractions import Fraction as Q
from itertools import product
from random import Random

digits=(-1,0,1)
# A=1/2 phase, then bridge 1, then B=3. In the second phase every
# completed zero word has integer carry of absolute value < 1/2.
finite={0:{Q(-1),Q(0),Q(1)},1:{Q(0)}}
tests=taken=0
for n in range(1,9):
    for split in range(n):
        multipliers=(Q(1,2),)*split+(Q(1),)+(Q(3),)*(n-1-split)
        for word in product(digits,repeat=n):
            z=Q(0)
            z_f=Q(0)
            for j,(a,d) in enumerate(zip(multipliers,word)):
                z=a*z+d
                if z_f is not None:
                    z_f=a*z_f+d
                    if z_f not in finite[int(j>=split)]:z_f=None
            assert (z==0)==(z_f==0)
            tests+=1;taken+=z==0

def rational_run(a, ds, start=Q(0)):
    for d in ds:start=a*start+d
    return start

prefixes=[]
rational_steps=0
for m in range(1,97):
    original=Q(1,2**m); z=original; back=[]
    while z.denominator!=1:
        d=next(d for d in (-1,0,1) if (z.numerator-d*z.denominator)%3==0)
        w=Q(2,3)*(z-d)
        assert abs(w)<=2 and w.denominator==z.denominator//2
        z=w;back.append(d);rational_steps+=1
    assert abs(z)<=2
    p=[z]+back[::-1];s=[0]*m+[-2]
    assert rational_run(Q(3,2),p)==original
    assert rational_run(Q(2),s,original)==0
    prefixes.append((original,p,s))
right=0
for x,p,s in prefixes:
    for y,_,_ in prefixes:
        assert (rational_run(Q(2),s,y)==0)==(x==y)
        right+=1

def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def abs2(x):return x[0]*x[0]+x[1]*x[1]
A=(Q(3,5),Q(4,5));B=(Q(3,5),Q(-4,5))
D=list(product(range(-16,17),repeat=2))
def reduce_to_origin(z,a):
    back=[]
    while max(abs(z[0]),abs(z[1]))>16:
        for d in D:
            w=mul(sub(z,d),a)
            if w[0].denominator==w[1].denominator==1 and abs2(w)<abs2(z):
                back.append(d);z=w;break
        else:raise AssertionError(z)
    assert z[0].denominator==z[1].denominator==1
    return [z]+back[::-1]
def grun(a,ds,z=(0,0)):
    for d in ds:
        x=mul(z,a);z=x[0]+d[0],x[1]+d[1]
    return z
values=[(Q(30+3*m),Q((-1)**m*(3+m))) for m in range(24)]
gauss_steps=0
for z in values:
    start=reduce_to_origin(z,B);inverse_end=reduce_to_origin(z,A)
    end=[mul(A,(-d[0],-d[1])) for d in inverse_end[::-1]]
    assert grun(A,start)==z
    for zz in values:assert (grun(A,end,zz)==(0,0))==(zz==z)
    gauss_steps+=len(start)+len(end)

def jordan_multiply(x,y):
    return tuple(sum(x[i]*y[k-i] for i in range(k+1)) for k in range(3))
M=[(Q(1,2), Q(-3,10),Q(1,24)),(Q(3),Q(4,7),Q(3,11)),(Q(5,2),Q(2,9),Q(1,3))]
rng=Random(143879)
for _ in range(150):
    word=[rng.randrange(3) for _ in range(rng.randrange(1,24))]
    raw=(1,0,0);formula=(1,0,0)
    for j in word:raw=jordan_multiply(raw,M[j])
    for j,(a,b,c) in enumerate(M):
        n=word.count(j)
        formula=jordan_multiply(formula,(a**n,a**n*n*(b/a),a**n*(n*(c/a)+(n*(n-1)//2)*(b/a)**2)))
    assert raw==formula
print("exact word/box DFA comparisons:",tests,"; exact zeros:",taken)
print("finite-place carries:",len(prefixes),"; backwards steps:",rational_steps,"; right language comparisons:",right)
print("complex neutral selected carries:",len(values),"; updates:",gauss_steps,"; commuting Jordan panels:",150)
