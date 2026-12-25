from itertools import combinations
from math import comb

def T(k,n):
    q,r=divmod(n,k)
    return k*comb(q,2)+r*q

def cycles(n,m=3):
    if n==0:
        yield ()
    for s in range(m,n+1):
        for tail in cycles(n-s,s):
            yield (s,)+tail

def check():
    assert 3*23+2*(-5-5+2)==53
    assert 148+53-4*32==73
    assert 35+23+2*(-14+6)<44
    # 3 x four private positives in ten; test every triple up to permuting
    # the ten positions and fixing the first set.
    A=set(range(4)); choices=[set(b) for b in combinations(range(10),4) if len(A&set(b))<=1]
    ntr=0
    for B,C in combinations(choices,2):
        if len(B&C)>1: continue
        assert sum(map(len,(A&B,B&C,A&C)))>=2
        ntr+=1
    assert ntr>0
    assert 4*10-32>comb(4,2)
    assert all(14*s>4*comb(s,2) for s in range(1,8))
    # Independently construct every possible cycle partition of the 33 negatives.
    np=0
    for p in cycles(33):
        G=[set() for _ in range(33)]
        v=0
        for c in p:
            for i in range(c):
                a,b=v+i,v+(i+1)%c
                G[a].add(b); G[b].add(a)
            v+=c
        t,r=p.count(3),p.count(4)
        pairs=[(a,b) for a,b in combinations(range(33),2) if b not in G[a]]
        none=sum(not (G[a]&G[b]) for a,b in pairs)
        mate=sum(min(g) in G[max(g)] for g in G)
        assert len(pairs)==495 and none==462+3*t+2*r and mate==3*t
        computed=33*comb(12,2)-2*none-(33*5+mate)
        assert computed==1089-9*t-4*r
        np+=1
    assert 10*4*comb(5,2)+4*7*(2*(6-1))==680
    assert 8316+680+2*1089==11174 and T(11174,23635)==13748
    # Opposite sides are distinguished by physical hat signs; verify distinct
    # two-source labels and the number shared by the two possible six-corners.
    receipts=lambda left,right: set(combinations(sorted(left),2))|set(combinations(sorted(right),2))
    l,r=(0,1,2),(3,4,5)
    a=receipts(l,r); b=receipts((0,1,6),r)
    assert len(a)==len(b)==6 and len(a|b)==8
    print(f'PASS 333/335 physical costs, {np} 2-factor types, {ntr} long center triples, six/three inverse, T11174')
if __name__=='__main__': check()
