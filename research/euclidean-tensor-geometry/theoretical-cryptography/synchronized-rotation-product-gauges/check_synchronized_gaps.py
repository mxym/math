#!/usr/bin/env python3
"""Exact rational orbit checks for the two synchronized gap envelopes."""
from bisect import bisect_right
from itertools import cycle, islice


def conv(digits):
    p0,p1=1,0
    q0,q1=0,1
    P,Q=[p1],[q1]
    for a in digits:
        p0,p1 = p1,a*p1+p0
        q0,q1 = q1,a*q1+q0
        P.append(p1); Q.append(q1)
    return P,Q


def gaps(N,z,q):
    pts=sorted(i*z%q for i in range(N))
    return pts,[(v,(pts[(j+1)%N]-v)%q) for j,v in enumerate(pts)]


def translate(arc,x,q):
    a,r=arc
    return ((a+x)%q,r)


def disjoint(arcs,q):
    ss=sorted(arcs)
    return all(w<=((ss[(i+1)%len(ss)][0]-a)%q)
               for i,(a,w) in enumerate(ss)) if len(ss)>1 else True


def inside(arc,pts,groups):
    a,l=arc
    q=pts[-1]+groups[-1][1]
    j=bisect_right(pts,a)-1
    return (a-pts[j])%q+l<=groups[j][1]


def main():
    patterns=[[1],[2],[3],[1,2],[2,3],[3,1,1],[4,1,2,1],[3,1,2,2,1]]
    maximum_panels=minimum_panels=period_rows=0
    arc_checks=0
    for pattern in patterns:
        period=len(pattern)
        digits=[2,1]+list(islice(cycle(pattern),26))
        P,Q=conv(digits)
        p,q=P[-1],Q[-1]
        E=[abs(b*p-a*q) for a,b in zip(P,Q)]
        for n in range(8,301):
            I,G=gaps(n,p,q)
            k=bisect_right(Q,n-1)-1
            assert min(w for _,w in G)==E[k]
            minimum_panels+=1
            r=next(k for k in range(2,len(Q)-1)
                    if Q[k]+Q[k-1]<=n<Q[k+1]+Q[k])
            j=(n-Q[r-1])//Q[r]-1
            assert 0<=j<digits[r]
            assert Q[r-1]+(j+1)*Q[r]<=n<Q[r-1]+(j+2)*Q[r]
            assert max(w for _,w in G)==E[r-1]-j*E[r]
            maximum_panels+=1

            if n%12==0:
                # Translate both sets exactly; choose a small v for the
                # long-arc check using the observed minimum start spacing.
                long=max(G,key=lambda x:x[1]); short=min(G,key=lambda x:x[1])
                v=max(1,n//24)
                l=[translate(long,-i*p,q) for i in range(v)]
                h=[translate(short,i*p,q) for i in range(v)]
                J,K=gaps(n-v,p,q)
                R,T=gaps(n+v,p,q)
                assert all(inside(A,J,K) for A in l)
                assert disjoint(h,q)
                Rs=set(R)
                assert all(a in Rs and (a+w)%q in Rs for a,w in h)
                if disjoint(l,q):
                    assert sum(w for _,w in l)==v*long[1]
                arc_checks+=2*v
        # The identical integral period matrix acts on denominators
        # and signed errors. Check the common order-two recurrence.
        a,b,c,d=1,0,0,1
        for x in pattern:
            a,b,c,d=x*a+c,x*b+d,a,b
        tr=a+d
        det=a*d-b*c
        signed=[b*p-a*q for a,b in zip(P,Q)]
        for B in (Q,signed):
            for k in range(2,len(B)-2*period):
                assert B[k+2*period]==tr*B[k+period]-det*B[k]
                period_rows+=1
    print(f"Exact long/short three-gap blocks / rational arc transports / period recurrences: {maximum_panels} / {minimum_panels} / {arc_checks} / {period_rows}")


if __name__=="__main__":
    main()
