#!/usr/bin/env python3
"""Exact finite replay for FactorQuaternionNearNormGaps.md."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run in ordinary mode, not with -O")

ONE=(F(1),F(0),F(0),F(0))
I=(F(0),F(1),F(0),F(0))
J=(F(0),F(0),F(1),F(0))
K=(F(0),F(0),F(0),F(1))


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(c,a):
    return tuple(c*x for x in a)


def con(a):
    return a[:1]+tuple(-x for x in a[1:])


def imag(a):
    return (F(0),)+a[1:]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def norm(a):
    return dot(a,a)


def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def comm(a,b):
    return add(mul(a,b),scale(-1,mul(b,a)))


def prod(xs):
    r=ONE
    for x in xs:
        r=mul(r,x)
    return r


def spin(pairs,axes,order,q0=ONE):
    return mul(q0,prod(add(scale(pairs[i][0],ONE),scale(pairs[i][1],axes[i]))
                       for i in order))


def circle(t):
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))


def alternate(p,j):
    return tuple((-b,a) if i==j else (a,b) for i,(a,b) in enumerate(p))


def formula(pairs,axes,order,eps,base,direction):
    factor=F(1)
    for a,b in pairs:
        factor*=a
    return add(spin(pairs,axes,order,base),scale(eps*factor,direction))


def data(pairs,axes,order,delta,q0,direction):
    def ff(p):
        return formula(p,axes,order,delta,q0,direction)
    a=ff(pairs)
    bs=[ff(alternate(pairs,j)) for j in range(len(pairs))]
    g=norm(a)
    vs=tuple(scale(1/g,imag(mul(con(a),b))) for b in bs)
    ds={}
    for i,j in combinations(range(len(pairs)),2):
        b=ff(alternate(alternate(pairs,i),j))
        gi,gj=2*dot(a,bs[i]),2*dot(a,bs[j])
        def deriv(target,diff,gdiff):
            w=imag(add(mul(con(bs[diff]),bs[target]),mul(con(a),b)))
            return scale(1/g,add(w,scale(-gdiff,vs[target])))
        ds[i,j]=(b,deriv(j,i,gi),deriv(i,j,gj))
    return a,bs,vs,ds


def test():
    rng=Random(28020261129)
    d=F(1,10**10)
    eps=3*d
    g=F(1,2)
    tau=70*d
    local=smooth=angles=words=0
    for n in range(2,9):
        for _ in range(12):
            slots=list(range(n))
            rng.shuffle(slots)
            cut=rng.randrange(1,n)
            la=set(slots[:cut])
            axes=tuple(scale(rng.choice((-1,1)),I if j in la else J)
                       for j in range(n))
            q0=add(scale(F(3,5),ONE),scale(F(4,5),K))
            direction=rng.choice((ONE,I,J,K))
            ref=(circle(F(0)),)*n
            zero,_,anchors,ds0=data(ref,axes,slots,d,q0,direction)
            priority={}
            for i,j in combinations(range(n),2):
                c=comm(anchors[i],anchors[j])
                s2=norm(c)/(4*norm(anchors[i])*norm(anchors[j]))
                weak=(i in la)==(j in la)
                assert (s2 < (g/2)**2)==weak
                if not weak:
                    z=imag(mul(con(zero),ds0[i,j][0]))
                    assert dot(z,c)!=0
                    first,second=(i,j) if dot(z,c)>0 else (j,i)
                    assert first in la and second not in la
                    priority[(first,second)]=True
            perm=tuple(sorted(la))+tuple(i for i in range(n) if i not in la)
            assert len(priority)==len(la)*(n-len(la))
            qpos={i:j for j,i in enumerate(perm)}

            for _ in range(5):
                pairs=tuple(circle(F(rng.randint(-7,7),rng.randint(1,8)))
                            for i in range(n))
                a,bs,vs,md=data(pairs,axes,slots,d,q0,direction)
                assert abs(norm(a)-1)<=eps
                assert all(abs(norm(b)-1)<=eps and abs(dot(a,b))<=eps for b in bs)
                for (i,j),(dd,di_vj,dj_vi) in md.items():
                    assert abs(dot(bs[i],dd)) <= eps
                    assert abs(dot(bs[j],dd)) <= eps
                    assert abs(dot(a,dd)+dot(bs[i],bs[j])) <= 2*eps
                    assert add(dj_vi,scale(-1,di_vj))==comm(vs[i],vs[j])
                    c=comm(vs[i],vs[j])
                    s2=norm(c)/(4*norm(vs[i])*norm(vs[j]))
                    weak=(i in la)==(j in la)
                    if weak:
                        assert s2<=tau**2
                        assert max(norm(di_vj),norm(dj_vi))<=(500*d)**2
                    else:
                        assert s2>=g*g
                        signed=dot(imag(mul(con(a),dd)),c)
                        assert (signed>0)==(qpos[i]<qpos[j])
                        assert norm(di_vj if qpos[i]<qpos[j] else dj_vi)<=(500*d)**2
                    local+=1
                    smooth+=1
                # The stored V_i(0) instead of its unit normalization and the
                # raw F0 rather than Q0 introduce only O(delta) on these examples.
                y=spin(pairs,anchors,perm,zero)
                assert norm(add(y,scale(-1,a)))<=(100*n*d)**2
                angles+=1
                words+=1
    print("PASS",local,"local slices;",smooth,"exact Maurer--Cartan identities;",
          angles,"uniform-model perturbed closures;",words,"exact word comparisons")


if __name__=='__main__':
    test()
