"""Zhang, Yongxian. Physical charge-two invoice and station calibration checks."""
from fractions import Fraction as F
from itertools import combinations
import gzip, hashlib, json, sys

# number of actual negative doubles, number of positive doubles, positive mass
for c,t,expected in ((45,44,1),(47,46,3)):
    caps = []
    for b in range(2,14):
        for ell in range(14):
            for s in range(30):
                if s+b+ell>(t-22)//2 or s<8+(ell==0): continue
                assert s<12
                caps.append(b*(b-1)//2)
    assert max(caps)==expected
    # Symbolically instantiate near values and all six distinct labeled T.
    Q={0,2,4,6}
    signs=[-2 if i in Q else 0 for i in range(14)]
    recovered=set()
    for ii in combinations(sorted(Q),2):
        K=set(ii)
        v=[signs[i]+3*(i in K)-((i^1) in K) for i in range(14)]
        assert sorted(v)==[-2]*2+[-1]*2+[0]*8+[1]*2
        P={i for i,x in enumerate(v) if x==1}; Z={i for i,x in enumerate(v) if x==-2}
        assert P==K and P|Z==Q
        recovered.add(tuple(v))
    assert len(recovered)==6 and c+5+50-56==t
    assert t+23-2*(7*3+4)<21 and t+23+2*(-28+4)<33
    assert t+23+2*(-21+4)==t-11 and (9*t-44)%7 in (2,6)
    for k in range(-3,3):
        assert 4-k*k == 4*(k==0)+3*(abs(k)==1)-5*(k==-3)
    print("c=%s E_%s: 6 rooted images; per-E cap %s"%(c,t,expected))

def forms(A,t):
    N=A["native"]
    def w(a,m,k):
        return [F(i) for i in N["nonneg('W', (%d, %d, %d))"%(a,m,k)]]
    out=[F(344*99,396-t)*(4*x+3*y+3*z-5*d)
         for x,y,z,d in zip(w(-2,t,0),w(-2,t,-1),w(-2,t,1),w(-3,t-11,0))]
    assert len(out)==138
    return out
if len(sys.argv)>1:
    with gzip.open(sys.argv[1],"rb") as f: buf=f.read()
    assert hashlib.sha256(buf).hexdigest()=="a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459"
    A=json.loads(buf)
    for t in (44,46):
        sha=hashlib.sha256(",".join(map(str,forms(A,t))).encode()).hexdigest()
        assert sha == {44:"48a61c5ce42ace4138ca8aed455e80195be140b6ea25a213fb9656d629edf087",46:"65a5cc028a65e1c6c10c7e457f14a2efc78b0a89f6553e83e75d8e13875938d0"}[t]
        print("E_%d original 138-coefficient SHA256: %s"%(t,sha))
print("PASS")
