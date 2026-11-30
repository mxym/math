"""Independent random CCZ matching and reversible carry-phase controls."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from random import Random
from time import monotonic
from verify_factor_signed_depth_profile import big_grid
from verify_factor_vectorized_six_layer_scaling import (
    choose_factors, pauli_cone, reference_float, vector_round, tensor_baseline
)
def independent_family(n,d,seed,t=None):
    if t is None:t=n//2
    r=Random(seed);U=[("H",i) for i in range(n)]
    groups=[]
    for j in range(d):
        Q=list(range(n));r.shuffle(Q)
        m=tuple(sorted(tuple(sorted(Q[i:i+3])) for i in range(0,n,3)))
        groups.append(m)
        U.extend(("T",*v) for v in m)
        if j+1<d:U.extend(("H",i) for i in range(n))
    U.append(("H",t))
    return t,U,len(set(groups))

def measure(n,d,seed,tn=False,wide=False):
    t,U,m=independent_family(n,d,seed)
    assert m==d
    T=monotonic();X,V,C,P,order,e=choose_factors(n,U,t);plan=monotonic()-T
    T=monotonic()
    G,msk=pauli_cone(U,t);u,v=reference_float(n,G,t);ref=monotonic()-T
    T=monotonic()
    status="cap";b=c=q=None;delta=None
    if X[6]<=23 and X[7]<=30000000:
        try:b,c,I=vector_round(V,C,P,order,e,F(1,20));status="float";q=(I[0],I[1].numerator.bit_length()-I[1].denominator.bit_length(),I[-1])
        except (ValueError,RuntimeError):
            b,c,I=big_grid(V,C,P,order,e,F(1,20));status="mp";q=(I[0],I[2],I[4])
        assert abs(b-u)<=c+v and c<=F(1,20)
        delta=abs(b-u)+v
    now=monotonic()-T
    print("nonlocal",n,d,seed,m,"Wsz",X[6:8],"estimate cert diff",str(b),float(c) if c else c,float(delta) if delta is not None else None,
       "resolution",status,q,"elapsed plan solve hard",tuple(round(s,4) for s in (plan,now,ref)),flush=True)
    assert (b is None)==(n==18 and d==8)
    if tn and n in (21,24):
        T=monotonic();a,K=tensor_baseline(n,G,t,*( (25,80000000) if wide else (24,20000000)));s=monotonic()-T
        if a is not None:
            assert abs(a-u)<=v and abs(a-b)<=c
        print("exact tensor control",n,seed,str(a),K,round(s,5),flush=True)


def carry_circuit(m):
    # |a,b,t> -> (-1)^carry(a+b+t) |a,b,t>, all work returns to |0>.
    t=0;a=[1+k for k in range(m)];b=[1+m+k for k in range(m)]
    carry=[t]+[1+2*m+k for k in range(m)]
    C=[("H",u) for u in [t]+a+b];M=[]
    for j in range(m):
        v=carry[j+1]
        for u,w in ((a[j],b[j]),(a[j],carry[j]),(b[j],carry[j])):
            M.extend((("H",v),("T",u,w,v),("H",v)))
    C+=M+[("P",carry[-1])]+M[::-1]+[("H",t)]
    return 3*m+1,t,C

def carry_test(m):
    n,t,U=carry_circuit(m)
    T=monotonic();X,V,C,P,order,e=choose_factors(n,U,t);pl=monotonic()-T
    u=F(1)-F(2,1<<m)
    if n<=22:
        G,_=pauli_cone(U,t)
        A,B=reference_float(n,G,t)
        assert abs(A-u)<=B
    T=monotonic()
    if X[6]>23 or X[7]>30000000:
        print("carry cap",m,n,len(U),X,round(pl,4),flush=True);return 
    try:y,d,S=vector_round(V,C,P,order,e,F(1,20));lab="fp"
    except (RuntimeError,ValueError):y,d,S=big_grid(V,C,P,order,e,F(1,20));lab="mp"
    assert abs(y-u)<=d<=F(1,20)
    print("carry checked",m,n,len(U),X,lab,"value cert",y,float(d),"measured true difference",float(abs(y-u)),
       "grid stats",S,"plan+solve",round(pl,4),round(monotonic()-T,4),flush=True)


if __name__=="__main__":
    from sys import argv
    assert all(x in ("--tensor","--quick","--wide-tensor") for x in argv[1:])
    wide="--wide-tensor" in argv
    D=((9,6),(9,8),(12,6),(12,8),(15,6),(15,8),(18,6),(18,8),(21,6),(24,6))
    for n,d in (D[-2:] if wide else D[:2] if "--quick" in argv else D):
        for j in range(2):
            measure(n,d,202611301361+2*n+j,wide or "--tensor" in argv,wide)
    for m in (() if wide else (2,3) if "--quick" in argv else (2,3,4,5,6,7,10)):
        carry_test(m)
    print("nonlocal matching and carry controls: PASS",flush=True)
