"""Verify the full signed support of the one-pair switch on 99 rooted labels."""
from collections import Counter
from itertools import combinations, product
from math import comb

def main():
    remote = list(ij for ij in combinations(range(14), 2) if (ij[0] ^ 1) != ij[1])
    J = {ij:u+15 for u,ij in enumerate(remote)}
    def pair(i,j): return J[tuple(sorted((i,j)))]
    def tip(i): return 1+i
    def field(s,t):
        v=[0]*99
        v[0]=-1
        A=[6+2*j+s[j] for j in range(3)]
        B=[a^1 for a in A]
        H=(12,13)
        for b in B+list(H): v[tip(b)]=1
        for a in A: v[tip(a)]=-1
        for i,j in combinations(A,2):v[pair(i,j)]=1
        for i,j in combinations(B,2):v[pair(i,j)]=-1
        for i,j in product(B,H):v[pair(i,j)]=-1
        for i in range(6):v[pair(i,12+int(i not in t))]=-1
        assert (v.count(1),v.count(-1))==(8,19)
        return v
    def d(i):
        v=[0]*99
        v[0]=v[tip(i^1)]=-1
        v[tip(i)]=3
        for uv,k in J.items():
            if i in uv:v[k]=-1
        return v
    W=list(combinations(range(6),3))
    signs=list(product((0,1),repeat=3))
    fields={(s,t):field(s,t) for s,t in product(signs,W)}
    dh=[a+b for a,b in zip(d(12),d(13))]
    for (s,t),v in fields.items():
        assert [a-b for a,b in zip(dh,v)]==fields[tuple(1-i for i in s),tuple(i for i in range(6)if i not in t)]
    cnt=Counter()
    for si,s in enumerate(signs):
        for q in signs[si+1:]:
            if sum(a!=b for a,b in zip(s,q))!=1:continue
            i=next(k for k in range(3)if s[k]!=q[k])
            b=6+2*i+s[i] # first field gives -1 here
            a=b^1
            da,db=d(a),d(b)
            As={k for uv,k in J.items()if a in uv or b in uv}
            Hs={k for uv,k in J.items()if 12 in uv or 13 in uv}
            assert len(As)==24 and len(As&Hs)==4
            for t,v in product(W,repeat=2):
                R=[2*(f-g)-x+y for f,g,x,y in zip(fields[s,t],fields[q,v],da,db)]
                Bs={pair(i,j)for i in set(t)^set(v) for j in (12,13)}
                assert {u for u,r in enumerate(R)if abs(r)==1}==As
                assert {u for u,r in enumerate(R)if abs(r)==2}==Bs
                assert not (As & Bs) and Bs<=Hs and max(map(abs,R))<=2
                cnt[len(Bs)] +=1
    assert sum(cnt.values())==12*comb(6,3)**2==4800
    print('PASS',len(fields),'templates;',sorted(cnt.items()),'one-switch comparisons')
if __name__=='__main__':main()
