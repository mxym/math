"""Two single-cell chart controls; no joint positive-sheet or lift conditions."""
from itertools import combinations
from collections import Counter
from functools import reduce
from operator import xor

def dot(x,t):return (x&t).bit_count()%2
def moment(Y,t):return reduce(xor,(x for x in Y if dot(x,t)),0)
def M(t):return ((t&5)<<1)^((t&10)>>1)
def g(t,e):
    T=dot(t,1)
    return (dot(t,4)&dot(t,8))^((T^1^e)&(1^dot(t,2)))
def p(t,e):
    z,h=(2,16) if e else (16,2)
    return 1^(dot(t,1)&dot(t,z))^(dot(t,4)&dot(t,8))^(dot(t,h)&dot(t,32))
def v(Y,t,f):
    return sum(1-2*(dot(x,t)^(f>>i&1)) for i,x in enumerate(Y))
def check(e,Y,f):
    w=[v(Y,t,f) for t in range(64)]
    if any(a%8!=4*g(t,e) for t,a in enumerate(w)):return None
    H=[t for t,a in enumerate(w) if abs(a)==8]
    if not all(p(t,e) for t in H):return None
    return H

planes=sorted({tuple(sorted((0,u,v,u^v))) for u,v in combinations(range(1,16),2)})
splits=[(P,Q) for P,Q in combinations(planes,2) if len(set(P+Q))==7 and all(moment(P+Q,t)==M(t) for t in range(16))]
assert len(splits)==10 and sum(1 not in P+Q for P,Q in splits)==6
caps=[c for c in combinations(range(16),6) if reduce(xor,c,0)==0 and all(moment(c,t)==M(t) for t in range(16))]
assert len(caps)==16 and {tuple(sorted(x^a for x in caps[0])) for a in range(16)}==set(caps)
print('fixed-M splits, avoid T, six-caps',len(splits),6,len(caps),'S',caps[0])
for e in (1,0):
    z,h=(2,16) if e else (16,2)
    c=1^e
    assert sum(p(t,e) for t in range(64))==36
    assert sum(p(t,e) for t in range(64) if c^dot(t,1))==(16 if e else 20)
    assert sum(g(t,e) for t in range(64))==24
    assert all(g(t,e)^g(t^z,e)==e*(c^dot(t,1)) for t in range(64))
    assert all((g(t,e)^p(t,e))==dot(t,h)*(dot(t,32)^c) if c^dot(t,1) else g(t,e)==dot(t,4)*dot(t,8) for t in range(64))
    accepted=Counter()
    for P,Q in splits:
        for a in (16,32,48):
            Y=P+tuple(x^a for x in Q)
            r,=[t for t in (16,32,48) if not dot(t,a)]
            keep=[]
            for mask in range(128):
                if mask.bit_count()%2:continue
                H=check(e,Y,mask)
                if H is not None:
                    assert len(H)==2 and H[0]^H[1]==r
                    assert all(c^dot(t,1)==(r==z)==(1 in P+Q) for t in H)
                    keep.append((mask,H))
            if keep:
                criterion='S1' if r==z else 'S0'
                if not accepted[criterion]: print('e',e,criterion,'P,Q,a,r,mark/H',P,Q,a,r,keep)
                accepted[criterion]+=1
    for a in range(64):
        Y=caps[0]+(a,a)
        kept=0
        for mask in range(128):
            if mask.bit_count()%2:continue
            H=check(e,Y,mask)
            if H is None:continue
            m=sum(1-2*((mask>>i^mask>>j)&1) for i,j in combinations(range(8),2) if Y[i]==Y[j])
            assert m==-1 and not H
            kept+=1
        assert kept
        accepted['repeated']+=1
    print('e',e,'models admitted',sorted(accepted.items()))
print('OK')
# Rank two control with the same p,z,T as the second chart.
N=(0,4,8,12)
T=1
L0=tuple(sorted(N+tuple(x^T for x in N)))
Ds=sorted(set(tuple(sorted(L0+tuple(x^y for x in L0))) for y in range(64) if y not in L0))
assert len(Ds)==7
def shift(X,u):return tuple(sorted(x^u for x in X))
def code(X,D):return min(shift(X,x) for x in D)
def q(t):return 1^dot(t,1)^(dot(t,4)&dot(t,8))
assert all(q(t)^p(t,0)==dot(t,2)*dot(t,32) for t in range(64) if not dot(t,1))
shapes=Counter()
for D in Ds:
    for d in N[1:]:
        verts=[x for x in D if x<(x^d)]
        orb=set()
        for starts in combinations(verts,4):
            a=reduce(xor,starts,0)
            if a not in N or a in (0,d): continue
            orb.add(code(tuple(starts)+tuple(x^d for x in starts),D))
        assert len(orb)==1
        shapes[orb.pop()]=0
    for other in D:
        if other in L0: continue
        shapes[code(N+(1,1,other,other),D)]=1
assert Counter(shapes.values())=={0:21,1:56}
ok=Counter()
for Y,kind in sorted(shapes.items()):
    assert all(moment(Y,t)==M(t)&12 for t in range(64))
    for mask in range(128):
        if mask.bit_count()%2: continue
        if any(v(Y,t,mask)%8!=4*q(t) for t in range(64)):continue
        assert max(abs(v(Y,t,mask)) for t in range(64))==4
        ell=sum(1-2*((mask>>i^mask>>j)&1) for i,j in combinations(range(8),2) if Y[i]^Y[j]==1)
        assert ell==2
        if not ok[kind]: print('rank two shape',kind,'Y,mask',Y,mask)
        ok[kind]+=1
        break
print('rank two shapes',sorted(ok.items()))
assert ok=={0:21,1:56}
print('ALL OK')
