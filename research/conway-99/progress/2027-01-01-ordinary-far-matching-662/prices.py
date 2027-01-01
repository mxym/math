"""Exact decomposition of the unused square and edge margins."""
from math import comb
def check():
    # Basis: 1, active edges, D, b4, Be, Bn, F, E, missed slots Q, unmarked edges R.
    for i in range(10):
        c,L,D,b4,Be,Bn,F,E,Q,R=[int(i==j)for j in range(10)]
        I=2*L-8*D+2*Q
        H=693*c-L-Q+R
        old=11139*(13*I-8*D+436*c)+5794*(2*I-6*D+730*c)
        assert old%31==0
        z=old//31+146*(4158*c+E+6*F+2*b4-56*D)
        new=2354099*c+9506*L+292*(b4+Be+Bn)-4*13133*D
        delta=9506*Q+584*R+292*(3*F-Bn)+146*(E-2*Be)
        assert 1049215*c+z+584*H==new+delta
    def v(f,d):
        h={26:13,25:28}.get(f,3*f//2)
        return 1976524-18600*f+292*(comb(f,2)-h+max(0,3*f-d//2))
    for d in range(142):
        for f in range(27):
            assert v(f,d)>661*2399
            if f<=25:assert v(f,d)>663*2399
            if f<=24:assert v(f,d)>667*2399
    assert 662*2399-v(26,141)==1774
    assert 664*2399-v(25,141)==528
    assert all(v(25,d)>664*2399 for d in range(138))
    assert v(25,141)+964>664*2399
    assert 1976524-8*18600+292*28+9506>61*30223
    print("PASS: T+13N >= 662; F <= 25 gives >= 664 with N=0, D >= 138 at equality.")
if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    check()

