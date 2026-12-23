"""Conway 99 physical 335 inverse cap 10: replay the four orbit representatives.
Pure Python 3.10+, all integer. See classify.js for complete orbit coverage."""
import itertools as it
from collections import Counter
A=[[520,96,[0,2,0,10,-10,10,10,0,-10,8,10,0,-10,3,10,0,-10,0,-3,10,-2,10,-5,-10,10,1,-5,-10,10,-2,10,0,-10,-3,0,-10,5,6,0,-10,5,0,5,-10,0,0,3,-10,3,-3,0,10,-5,3,10,8,9,-10,-8,-5,10,10,-10,-10,-10,-10,-8,-5,10,-5,10,0,-10,8,-5,-10,10,-5,-5,0,10,5,-8,-5,-6,-6,0,2,0,-10,-10,10,10,10,10,-10,10,-10,-10,10,-10,10,-10,10,-10,-10,-10,8,10,-10,-10,-10,10,-10,10,-10,-10,5,-8,-8]],[50,36,[-1,-1,0,1,-1,0,1,-1,0,-1,0,-1,1,0,0,-1,1,-1,1,1,-1,-1,0,0,-1,1,1,-1,0,1,1,-1,0,0,0,-1,0,1,1,1,-1,-1,0,0,0,1,1,-1,0,0,1,1,-1,0,-1,1,-1,0,1,-1,0,0,0,-1,-1,0,0,-1,-1,1,-1,1,0,1,-1,-1,0,1,0,-1,1,-1,-1,-1,0,-1,-1,1,-1,-1,-1,1,0,0,1,-1,1,-1,0,-1,-1,-1,-1,1,-1,0,-1,1,1,-1,0,0,-1,-1,-1,-1,-1,1,1,-1]],[516,98,[2,8,10,10,-10,10,-6,-10,10,0,10,-10,-6,-10,-6,-10,10,0,4,10,-10,0,4,10,-10,0,0,0,-1,10,10,-10,-6,-10,10,-10,-6,0,10,-10,-6,0,6,-10,-2,10,-3,-10,7,0,-3,-10,7,0,10,-2,-7,-4,4,-2,-7,10,5,10,10,-2,-10,-8,4,-10,-4,10,10,-6,-10,-5,-8,-10,10,10,-7,5,10,10,10,6,-10,-10,-4,-10,2,-10,-10,-10,-4,-8,-10,-10,1,4,-2,-2,0,9,-6,10,-4,10,-10,-6,-10,-6,-2,9,-6,9,-2,-10,-10,-10]]]
B=[[440,0,[3,10,-10,10,-10,-5,-10,10,-10,10,-10,10,-10,-5,-10,-5,-10,-5,-10,-5,-10,-5,-10,-5,-10,-5,-10,5,-5,-3,-7,10,-10,10,-10,-10,-10,10,-10,10,-10,10,-2,7,10,10,-10,-10,-7,-3,-10,5,-10,10,10,10,-10,-5,-10,-10,10,-10,10,5,-10,10,10,-10,10,-10,-10,5,10,-10,-10,-10,10,10,10,7,10,-10,-10,-7,-10,10,10,-10,10,10,10,10,-5]],[440,0,[3,10,-10,-5,-10,-5,-10,-5,-10,-5,-10,-5,-10,10,0,-5,-10,-5,-10,-5,-10,10,-10,10,0,10,-10,10,10,-10,10,10,-10,10,-10,-10,-10,10,-10,10,-10,10,7,-7,10,10,-10,-10,10,-10,-10,10,-10,10,10,10,-10,10,-10,-10,10,-10,10,10,-10,10,10,-10,10,-10,-10,10,10,-10,-10,-3,-10,-7,10,-2,5,-10,-10,7,-10,10,10,-10,10,5,-7,-5,-3]],[440,0,[3,10,-10,-5,-10,10,-10,-5,-10,-5,-10,-5,-10,-5,-10,10,-10,10,-10,10,-10,-5,-10,-5,-10,-5,-10,5,10,7,-2,10,-10,10,-10,-10,-10,10,-10,10,-10,10,-7,-3,-5,10,-10,-10,-2,7,-10,5,-10,10,10,10,-10,10,-10,-10,5,-10,10,10,-10,10,10,-10,5,-10,-10,10,10,-10,-10,10,10,-10,-5,-3,10,-10,-10,-7,-10,10,10,-10,10,10,-10,10,10]],[440,0,[3,10,-10,-5,-10,10,-10,-5,-10,-5,-10,-5,-10,-5,-10,10,-10,10,-10,10,-10,-5,-10,-5,-10,-5,-10,5,10,10,-5,10,-10,10,-10,-10,-10,10,-10,10,-10,10,-3,-7,-5,10,-10,-10,-10,10,-10,10,-10,10,10,10,-10,10,-10,-10,10,-10,10,10,-10,10,10,-10,5,-10,-10,10,10,-10,-10,7,10,-7,-5,-7,5,-10,-10,-3,-10,5,10,-10,10,10,-2,10,7]],[440,0,[3,10,-10,-5,-10,-5,-10,-5,-10,-5,-10,-5,-10,10,-10,-5,-10,-5,-10,-5,-10,10,0,10,-10,10,0,10,10,-7,7,10,-10,10,-10,-10,-10,10,-10,10,-10,5,10,-5,10,10,-10,-10,7,-7,-10,10,-10,10,10,10,-10,10,-10,-10,10,-10,10,10,-10,10,10,-10,10,-10,-10,10,10,-10,-10,-7,-5,-3,10,-10,10,-10,-10,10,-10,5,10,-10,10,10,-3,-10,-7]],[440,0,[3,10,-10,10,-10,-5,-10,10,-10,10,-10,10,-10,-5,-10,-5,-10,-5,-10,-5,-10,-5,-10,-5,-10,-5,-10,10,-5,-3,-7,5,-10,10,-10,-10,-10,10,-10,10,-10,10,-7,7,10,10,-10,-10,-7,-3,-10,10,-10,10,5,10,-10,-5,-10,-10,5,-10,10,10,-10,10,10,-10,5,-10,-10,10,10,-10,-10,-5,10,10,10,7,10,-10,-10,-2,-10,10,10,-10,10,10,10,10,-10]]]
CONTROL=dict([((0, 0, 1), 1), ((0, 0, 2), 1), ((0, 0, 16), 1), ((0, 0, 32), 1), ((0, 0, 256), 1), ((0, 0, 2048), 1), ((1, 1160, 0), 2), ((1, 580, 0), 2), ((2, 2776, 0), 1), ((2, 1253, 0), 1), ((2, 2842, 0), 1), ((2, 1319, 0), 1), ((3, 1856, 0), 4), ((3, 78, 0), 4), ((3, 83, 0), 3), ((3, 2400, 0), 3), ((3, 1666, 0), 4), ((3, 3081, 0), 3), ((3, 396, 0), 4), ((3, 401, 0), 3), ((3, 3092, 0), 4), ((3, 2210, 0), 3), ((3, 553, 0), 4), ((3, 564, 0), 3), ((4, 2371, 0), 1), ((4, 112, 8), 1), ((4, 112, 128), 1), ((4, 112, 1024), 1), ((4, 2177, 4), 1), ((4, 2177, 64), 1), ((4, 2177, 512), 1), ((4, 535, 0), 1), ((4, 1305, 0), 1), ((4, 2852, 0), 1), ((4, 3114, 0), 1), ((4, 434, 0), 1), ((5, 2757, 0), 1), ((5, 1272, 0), 1), ((5, 2842, 0), 2), ((5, 1319, 0), 2)])
G=[(6,0,2),(4,0,3),(4,1,6),(42,1,4),(12,1,5),(6,1,6)]
I=range(12);bc=int.bit_count
def popmask(seq):return sum(1<<i for i in seq)
def geo(S,m):
    label=m<<6
    dual={sum((bc(x&v)%2 ^ b)<<i for i,x in enumerate(S))for v in range(32)for b in (0,1)}
    I4=[popmask(a)for a in it.combinations(I,4) if not (S[a[0]]^S[a[1]]^S[a[2]]^S[a[3]])]
    K=[w for w in I4 if not (bc(w&label)%2)]
    H=[w for w in I4 if bc(w&label)%2]
    patterns=[]
    for g,(_,bit,d) in enumerate(G):
        for v in sorted(dual):
            z=v^(label if bit else 0);r=d-bc(z)
            if r<0 or r%2:continue
            for C in it.combinations((i for i in I if not ((z>>i)&1)),r//2):
                c=popmask(C)
                if any(bc(w&z)+2*bc(w&c)>2 for w in K):continue
                if any(bc(w&z)+2*bc(w&c)>2+bit for w in H):continue
                patterns.append((g,z,c))
    return K,H,patterns
def V(z,c):return tuple(((z>>i)&1)+2*((c>>i)&1)for i in I)
def col(p,mode):
    g,z,c=p;v=V(z,c)
    if mode=='total':
        yield from (g==i for i in range(6))
        for j in I:yield from (v[j],(c>>j)&1,(g<2)*v[j],(g==2)*v[j])
    else:
        yield from (g==i for i in (3,4,5))
        for j in I:yield from (v[j],(c>>j)&1)
    yield from (v[i]*v[j]for i,j in it.combinations(I,2))
def rhs(mode,fixed=()):
    if mode=='total':
        yield from (n for n,g,d in G)
        for j in I:yield from (26,1,2,2)
    else:
        yield from (42,12,6)
        for j in I:yield from (26-sum(v[j]for v in fixed),1-sum(v[j]==2 for v in fixed))
    for i,j in it.combinations(I,2):yield 8-sum(v[i]*v[j]for v in fixed)
def cert(pats,mode,price,fixed=()):
    goal,up,pr=price;r=list(rhs(mode,fixed))
    assert len(r)==len(pr)
    lhs=sum(a*b for a,b in zip(pr,r));upper=0
    for p in pats:
        co=list(col(p,mode));assert len(co)==len(pr)
        upper+=G[p[0]][0]*max(0,sum(a*b for a,b in zip(pr,co)))
    assert (lhs,upper)==(goal,up) and lhs>upper
    return lhs,upper
def near(pats):
    Q=(1<<12)-1
    odd=[m for g,m,c in pats if g==1];Zp=[(m,c)for g,m,c in pats if g==2]
    assert len(odd)==4 and all(bc(x)==3 for x in odd) and sum(odd)==Q
    assert all((not c) for g,m,c in pats if g==1)
    assert {(m,c)for g,m,c in pats if g==0}=={(0,1<<i)for i in I}
    keys=set();counts=[0,0,0]
    for u,v in it.combinations(odd,2):
        capN=[i for i in I if (Q^u^v)>>i&1]
        Nf=[(capN.index(i),)*2 if i in capN else (6,7) if u>>i&1 else (8,9) for i in I]
        for Z4 in it.combinations_with_replacement(Zp,4):
            if any(c>>i&1 for m,c in Z4 for i in capN):continue
            if any(sum(((m>>i)&1)+2*((c>>i)&1)for m,c in Z4)!=2 for i in I):continue
            counts[0]+=1
            for Zs in sorted(set(it.permutations(Z4))):
                counts[1]+=1; Zf=[tuple(j for j,(m,c) in enumerate(Zs) for _ in range(((m>>i)&1)+2*((c>>i)&1)))for i in I]
                def visit(i,used):
                    if i==12:
                        counts[2]+=1
                        role=[tuple(N.count(n)for N in Nf)for n in range(10)]+[V(m,c)for m,c in Zs]
                        keys.add(tuple(sorted(role)));return
                    n0,n1=Nf[i];z0,z1=Zf[i]
                    opts=[((n0,z0),(n1,z1))]
                    if z0!=z1 and n0!=n1:opts.append(((n0,z1),(n1,z0)))
                    for pair in opts:
                        if pair[0]==pair[1] or any(n==6+z for n,z in pair) or any(p in used for p in pair):continue
                        visit(i+1,used.union(pair))
                visit(0,set())
    assert counts==[102,2016,24] and len(keys)==6
    return sorted(keys)
base=[0,1,2,4,8,16]
tests=[(base+[3,5,6,9,18,24],25),(base+[3,5,6,9,18,24],26),(base+[3,5,9,18,20,26],11)]
for test,pr,cc in zip(tests,A,[103,91,104]):
    K,H,P=geo(*test);assert len(H)==11 and len(P)==cc
    print('11:',len(K),len(P),cert(P,'total',pr))
K,H,P=geo(base+[3,5,9,18,20,24],29)
assert len(P)==92 and len(H)==12
# Positive regression: the full edge moments are integer-feasible before fixing the physical near row deck.
assert set(CONTROL)<=set(P)
left=[sum(x*CONTROL.get(p,0)for p,x in zip(P,eq))for eq in zip(*(col(p,'total')for p in P))]
assert left==list(rhs('total'))
cells=near(P)
P=[p for p in P if p[0]>=3]
for i,(key,price)in enumerate(zip(cells,B)):
    print('12:',i,cert(P,'far',price,key))
print('PASS: 3 entire 11-orbits and 1 entire 12-orbit excluded')
