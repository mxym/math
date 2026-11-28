#!/usr/bin/env python3
"""Exact nonuniform mass transport on finite angular partitions."""

from fractions import Fraction as F


def cf(a):
    p, q, x, y = 0, 1, 1, 0
    for n in a:
        p, q, x, y = p*n+x, q*n+y, p, q
    return p, q


def cells(P, T, n):
    lo = -((n-1)//2)
    cuts = sorted(((j*P)%T,j) for j in range(lo,lo+n))
    pts = [x for x,_ in cuts]+[T]
    return list(zip(pts, pts[1:]))


def finish():
    volumes = bounds = after = 0
    for t in (9,10,11,12):
        a=[1]*t
        p,q = cf(a)
        _,Q = cf(a+[q])
        P,T = cf(a+[q]+[1]*9)
        err = q*P-p*T
        coarse = cells(P,T,q)
        initial = [F((b-a)*(11+j%4),T) for j,(a,b) in enumerate(coarse)]
        initial = [x/sum(initial) for x in initial]
        A = max(initial)
        # Take s=3/5; avoid every fractional-power approximation.
        B = 1
        while (F(B)/A)**5 < Q**3:
            B += 1
        n0 = 2*(B+1)*q
        assert n0<Q and A**5*n0**3 <= 1
        layers=[]
        for (a,b),w in zip(coarse,initial):
            e=abs(err)
            if err>0:
                layers.extend((a+k*e,a+(k+1)*e,w/B) for k in range(B))
            else:
                layers.extend((b-(k+1)*e,b-k*e,w/B) for k in range(B))
        layers.sort()
        assert sum(w for _,_,w in layers)==1
        assert all(w**5*Q**3<=1 for _,_,w in layers)
        assert all((w*T/F(b-a))**5<=32*Q**2 for a,b,w in layers)

        def distribution(x):
            return sum(w*F(max(0,min(x,b)-a),b-a) for a,b,w in layers)

        for (a,b),w in zip(coarse,initial):
            assert distribution(b)-distribution(a)==w
            volumes += 1
        # Direct check representative depths in early, stable and bridge bands.
        for n in [q,3*q//2,n0,Q//2,Q,3*Q//2,2*Q,3*Q]:
            res=cells(P,T,n)
            mass0=0
            j=0
            for a,b in res:
                while j<len(layers) and layers[j][1]<=a:
                    j+=1
                mass=0
                h=j
                while h<len(layers) and layers[h][0]<b:
                    u,v,w=layers[h]
                    mass += w*F(min(v,b)-max(u,a),v-u)
                    h+=1
                assert mass**5*n**3 <= (1 if n<=Q else 12**5)
                mass0+=mass
                if n<=Q:
                    bounds+=1
                else:
                    after+=1
            assert mass0==1
    print("reweighted parents / jump-depth bounds / bridge-depth bounds:", volumes,bounds,after)


if __name__ == "__main__":
    finish()
